from pathlib import Path
from xml.sax.saxutils import escape
from PIL import Image
from io import BytesIO
import base64

ASSETS = Path("assets")
OUTPUT = ASSETS / "cards"

OUTPUT.mkdir(parents=True, exist_ok=True)

# Visual configuration

SIZE = 84
ICON_SIZE = 38

BACKGROUND = "#18191F"
BORDER = "#34313E"
TEXT = "#E6EDF3"

ACCENT_PINK = "#C94BA8"
ACCENT_PURPLE = "#6942B5"

# Technology configuration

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


def prepare_icon(path):

    image = Image.open(path).convert("RGBA")

    # Remove unnecessary transparent margins
    bounds = image.getbbox()

    if bounds:
        image = image.crop(bounds)

    # Preserve the original aspect ratio
    image.thumbnail(
        (ICON_SIZE * 3, ICON_SIZE * 3),
        Image.Resampling.LANCZOS
    )

    buffer = BytesIO()
    image.save(buffer, format="PNG")

    return base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")


def generate_card(filename, label, icon):

    icon_path = ASSETS / icon

    if not icon_path.exists():
        print(f"[SKIPPED] Missing icon: {icon}")
        return

    encoded_icon = prepare_icon(icon_path)

    # Split long technology names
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

  <defs>

    <linearGradient id="accent"
                    x1="0%" y1="0%"
                    x2="100%" y2="100%">

      <stop offset="0%"
            stop-color="{ACCENT_PINK}"/>

      <stop offset="100%"
            stop-color="{ACCENT_PURPLE}"/>

    </linearGradient>

    <linearGradient id="carbon"
                    x1="0%" y1="0%"
                    x2="100%" y2="100%">

      <stop offset="0%" stop-color="#202128"/>
      <stop offset="100%" stop-color="{BACKGROUND}"/>

    </linearGradient>

  </defs>

  <!-- Carbon background -->

  <rect x="2" y="2"
        width="80" height="80"
        rx="9"
        fill="url(#carbon)"
        stroke="{BORDER}"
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
        fill="{TEXT}"
        font-family="Segoe UI, Arial, sans-serif"
        font-size="{font_size}"
        font-weight="500"
        text-anchor="middle">

    {text_content}

  </text>

</svg>
"""

    destination = OUTPUT / f"{filename}.svg"

    destination.write_text(svg.strip(), encoding="utf-8")

    print(f"[CREATED] {destination}")


for technology in TECHNOLOGIES:
    generate_card(*technology)

print("Card generation completed.")
