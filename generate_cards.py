from pathlib import Path
from xml.sax.saxutils import escape
from PIL import Image
from io import BytesIO
import base64
import textwrap


# ==================================================
# DIRECTORY
# ==================================================

ASSETS = Path("assets")
CARDS = ASSETS / "cards"

CARDS.mkdir(parents=True, exist_ok=True)


# ==================================================
# COZY RETRO DARK PALETTE
# ==================================================

PALETTE = {
    "carbon_black": "#0D1117",
    "soft_carbon": "#18191F",
    "warm_carbon": "#211B24",

    "deep_burgundy": "#54263B",
    "burgundy": "#873B55",

    "dusty_rose": "#D98BAF",
    "neon_pink": "#F062C0",

    "warm_white": "#F1E8ED",
    "muted_rose": "#A994A2",

    # Original technology cards
    "card_border": "#34313E",
    "card_gradient": "#202128",
    "legacy_pink": "#C94BA8",
    "legacy_purple": "#6942B5",
    "legacy_text": "#E6EDF3",
}


# ==================================================
# TECHNOLOGY CONFIGURATION
# ==================================================

SIZE = 84
ICON_SIZE = 38

TECHNOLOGIES = [
    ("html5", "HTML5", "icon-html5.png"),
    ("css3", "CSS3", "icon-css3.png"),
    ("bootstrap", "Bootstrap", "icon-bootstrap.png"),
    ("jetpackcompose", "Jetpack Compose", "icon-jetpackcompose.png"),

    ("kotlin", "Kotlin", "icon-kotlin.png"),
    ("java", "Java", "icon-java.png"),
    ("c", "C", "icon-c.png"),
    ("javascript", "JavaScript", "icon-javascript.png"),
    ("typescript", "TypeScript", "icon-typescript.png"),
    ("dotnet", ".NET Framework", "icon-net.png"),
    ("nodejs", "Node.js", "icon-nodejs.png"),
    ("nestjs", "NestJS", "icon-nestjs.png"),
    ("bun", "Bun", "icon-bun.png"),

    ("mysql", "MySQL", "icon-mysql.png"),
    ("firebase", "Firebase", "icon-firebasedb.png"),
    ("typeorm", "TypeORM", "icon-typeorm.png"),
    ("redis", "Redis", "icon-redis.png"),
    ("supabase", "Supabase", "icon-supabase.png"),

    ("n8n", "n8n", "icon-n8n.png"),
    ("ai", "Artificial Intelligence", "icon-ai.png"),

    ("docker", "Docker", "icon-docker.png"),
    ("git", "Git", "icon-git.png"),
    ("github", "GitHub", "icon-github.png"),
]


# ==================================================
# SECTION HEADINGS
# ==================================================

SECTION_HEADINGS = [
    ("get-to-know-me", "Get to know me ~"),
    ("core-expertise", "Core Expertise ~"),
    ("my-stack", "My Stack ~"),
    ("featured-projects", "Featured Projects ~"),
    ("beyond-the-code", "Beyond the Code ~"),
    ("github-stats", "GitHub Stats"),
    ("connect-with-me", "Connect with me ~"),
]


# ==================================================
# TECHNOLOGY SUBHEADINGS
# ==================================================

SUBHEADINGS = [
    ("frontend-mobile", "Front-end & Mobile"),
    ("backend", "Programming Languages & Back-end"),
    ("databases", "Databases & ORM"),
    ("automation-ai", "Automation & Artificial Intelligence"),
    ("tools-infrastructure", "Tools & Infrastructure"),
]


# ==================================================
# CORE EXPERTISE CONTENT
# ==================================================

EXPERTISE_CONTENT = [
    (
        "software-engineering",
        "Software Engineering",
        "Desenvolvimento back-end, arquitetura de software, APIs, "
        "modelagem de dados e segurança de aplicações."
    ),
    (
        "systems-analysis",
        "Systems Analysis",
        "Análise de negócios, engenharia de requisitos, integrações "
        "entre sistemas e automação de processos."
    ),
    (
        "applied-ai",
        "Applied AI",
        "Agentes inteligentes, automações com IA e integração "
        "de soluções baseadas em inteligência artificial."
    ),
    (
        "data-infrastructure",
        "Data & Infrastructure",
        "Bancos de dados relacionais, persistência, containers "
        "e infraestrutura de aplicações."
    ),
]


# ==================================================
# SAVE SVG
# ==================================================

def save_svg(filename, svg):

    destination = CARDS / f"{filename}.svg"

    destination.write_text(
        svg.strip(),
        encoding="utf-8"
    )

    print(f"[CREATED] {destination}")


# ==================================================
# IMAGE PREPARATION
# ==================================================

def prepare_icon(path):

    with Image.open(path) as source:
        image = source.convert("RGBA")

    # Remove transparent margins
    bounds = image.getchannel("A").getbbox()

    if bounds:
        image = image.crop(bounds)

    # Improve GitHub logo contrast
    # Only recolor icons with actual transparency
    if (
        path.name == "icon-github.png"
        and image.getchannel("A").getextrema()[0] < 255
    ):

        alpha = image.getchannel("A")

        image = Image.new(
            "RGBA",
            image.size,
            PALETTE["warm_white"]
        )

        image.putalpha(alpha)

    # Preserve original proportions
    image.thumbnail(
        (ICON_SIZE * 3, ICON_SIZE * 3),
        Image.Resampling.LANCZOS
    )

    buffer = BytesIO()

    image.save(buffer, format="PNG")

    return base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")


# ==================================================
# TECHNOLOGY CARDS
# ==================================================

def generate_card(filename, label, icon):

    icon_path = ASSETS / icon

    if not icon_path.exists():
        print(f"[SKIPPED] Missing icon: {icon}")
        return

    encoded_icon = prepare_icon(icon_path)

    if len(label) > 13 and " " in label:

        first, second = label.rsplit(" ", 1)

        text_content = f"""
          <tspan x="42" y="63">{escape(first)}</tspan>
          <tspan x="42" y="74">{escape(second)}</tspan>
        """

        font_size = 9

    else:

        text_content = escape(label)
        font_size = 10

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     xmlns:xlink="http://www.w3.org/1999/xlink"
     width="{SIZE}"
     height="{SIZE}"
     viewBox="0 0 84 84">

  <title>{escape(label)}</title>

  <defs>

    <linearGradient id="accent"
                    x1="0%" y1="0%"
                    x2="100%" y2="100%">

      <stop offset="0%"
            stop-color="{PALETTE['legacy_pink']}"/>

      <stop offset="100%"
            stop-color="{PALETTE['legacy_purple']}"/>

    </linearGradient>

    <linearGradient id="carbon"
                    x1="0%" y1="0%"
                    x2="100%" y2="100%">

      <stop offset="0%"
            stop-color="{PALETTE['card_gradient']}"/>

      <stop offset="100%"
            stop-color="{PALETTE['soft_carbon']}"/>

    </linearGradient>

  </defs>

  <!-- Carbon background -->

  <rect x="2" y="2"
        width="80" height="80"
        rx="9"
        fill="url(#carbon)"
        stroke="{PALETTE['card_border']}"
        stroke-width="1.2"/>

  <!-- Subtle neon border -->

  <rect x="2" y="2"
        width="80" height="80"
        rx="9"
        fill="none"
        stroke="url(#accent)"
        stroke-opacity="0.28"
        stroke-width="1"/>

  <!-- Technology icon -->

  <image x="23" y="12"
         width="38" height="38"
         preserveAspectRatio="xMidYMid meet"
         xlink:href="data:image/png;base64,{encoded_icon}"/>

  <!-- Technology name -->

  <text x="42" y="68"
        fill="{PALETTE['legacy_text']}"
        font-family="Segoe UI, Arial, sans-serif"
        font-size="{font_size}"
        font-weight="500"
        text-anchor="middle">

    {text_content}

  </text>

</svg>
"""

    save_svg(filename, svg)


# ==================================================
# MAIN SECTION HEADINGS
# ==================================================

def generate_heading(filename, title):

    has_tilde = title.endswith("~")

    main_title = title[:-1].rstrip() if has_tilde else title

    tilde = (
        f'<tspan fill="{PALETTE["neon_pink"]}"> ~</tspan>'
        if has_tilde else ""
    )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="1000"
     height="58"
     viewBox="0 0 1000 58">

  <title>{escape(title)}</title>

  <defs>

    <linearGradient id="marker"
                    x1="0%" y1="0%"
                    x2="0%" y2="100%">

      <stop offset="0%"
            stop-color="{PALETTE['neon_pink']}"/>

      <stop offset="100%"
            stop-color="{PALETTE['burgundy']}"/>

    </linearGradient>

    <linearGradient id="divider"
                    x1="0%" y1="0%"
                    x2="100%" y2="0%">

      <stop offset="0%"
            stop-color="{PALETTE['neon_pink']}"
            stop-opacity="0.9"/>

      <stop offset="28%"
            stop-color="{PALETTE['burgundy']}"
            stop-opacity="0.8"/>

      <stop offset="70%"
            stop-color="{PALETTE['deep_burgundy']}"
            stop-opacity="0.4"/>

      <stop offset="100%"
            stop-color="{PALETTE['deep_burgundy']}"
            stop-opacity="0"/>

    </linearGradient>

    <filter id="glow"
            x="-100%" y="-100%"
            width="300%" height="300%">

      <feGaussianBlur stdDeviation="3"/>

    </filter>

  </defs>

  <!-- Ambient neon glow -->

  <rect x="4" y="10"
        width="4" height="27"
        rx="2"
        fill="{PALETTE['neon_pink']}"
        opacity="0.35"
        filter="url(#glow)"/>

  <!-- Vertical accent -->

  <rect x="4" y="10"
        width="4" height="27"
        rx="2"
        fill="url(#marker)"/>

  <!-- Heading -->

  <text x="20" y="31"
        font-family="Segoe UI, Arial, sans-serif"
        font-size="24"
        font-weight="600"
        fill="{PALETTE['warm_white']}">{escape(main_title)}{tilde}</text>

  <!-- Gradient divider -->

  <rect x="4" y="47"
        width="992" height="1.5"
        rx="0.75"
        fill="url(#divider)"/>

</svg>
"""

    save_svg(f"heading-{filename}", svg)


# ==================================================
# TECHNOLOGY SUBHEADINGS
# ==================================================

def generate_subheading(filename, title):

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="450"
     height="32"
     viewBox="0 0 450 32">

  <title>{escape(title)}</title>

  <!-- Burgundy marker -->

  <circle cx="6"
          cy="16"
          r="2.5"
          fill="{PALETTE['burgundy']}"/>

  <!-- Dusty rose title -->

  <text x="17"
        y="22"
        font-family="Segoe UI, Arial, sans-serif"
        font-size="18"
        font-weight="600"
        fill="{PALETTE['dusty_rose']}">{escape(title)}</text>

</svg>
"""

    save_svg(f"sub-{filename}", svg)


# ==================================================
# CORE EXPERTISE — FLOATING CARDS
# ==================================================

def generate_expertise(filename, title, description):

    lines = textwrap.wrap(
        description,
        width=46,
        break_long_words=False,
        break_on_hyphens=False
    )

    text_lines = ""

    for index, line in enumerate(lines):

        y = 63 + (index * 23)

        text_lines += f"""
        <text x="24"
              y="{y}"
              font-family="Segoe UI, Arial, sans-serif"
              font-size="16"
              font-weight="400"
              fill="{PALETTE['warm_white']}">{escape(line)}</text>
        """

    height = max(150, 63 + (len(lines) - 1) * 23 + 20)

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="460"
     height="{height}"
     viewBox="0 0 460 {height}">

  <title>{escape(title)}</title>
  <desc>{escape(description)}</desc>

  <defs>

    <linearGradient id="expertise-accent"
                    x1="0%" y1="0%"
                    x2="0%" y2="100%">

      <stop offset="0%"
            stop-color="{PALETTE['neon_pink']}"/>

      <stop offset="45%"
            stop-color="{PALETTE['burgundy']}"/>

      <stop offset="100%"
            stop-color="{PALETTE['deep_burgundy']}"
            stop-opacity="0"/>

    </linearGradient>

    <filter id="glow"
            x="-100%" y="-100%"
            width="300%" height="300%">

      <feGaussianBlur stdDeviation="3"/>

    </filter>

  </defs>

  <!-- Floating content: no background or enclosing borders -->

  <!-- Ambient glow -->

  <rect x="5"
        y="13"
        width="3"
        height="105"
        rx="1.5"
        fill="{PALETTE['neon_pink']}"
        opacity="0.15"
        filter="url(#glow)"/>

  <!-- Vertical gradient accent -->

  <rect x="5"
        y="13"
        width="3"
        height="105"
        rx="1.5"
        fill="url(#expertise-accent)"/>

  <!-- Expertise title -->

  <text x="24"
        y="32"
        font-family="Segoe UI, Arial, sans-serif"
        font-size="21"
        font-weight="600"
        fill="{PALETTE['dusty_rose']}">{escape(title)}</text>

  <!-- Expertise description -->

  {text_lines}

</svg>
"""

    save_svg(f"expertise-{filename}", svg)


# ==================================================
# EXECUTION
# ==================================================

if __name__ == "__main__":

    print("\nGenerating technology cards...\n")

    for technology in TECHNOLOGIES:
        generate_card(*technology)

    print("\nGenerating section headings...\n")

    for heading in SECTION_HEADINGS:
        generate_heading(*heading)

    print("\nGenerating technology subheadings...\n")

    for subheading in SUBHEADINGS:
        generate_subheading(*subheading)

    print("\nGenerating expertise cards...\n")

    for expertise in EXPERTISE_CONTENT:
        generate_expertise(*expertise)

    print("\nCozy Retro Dark generation completed.")
