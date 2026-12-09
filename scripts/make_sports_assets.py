from __future__ import annotations

from math import cos, pi, sin, sqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "generated"
WIDTH = 560
HEIGHT = 390
WORLD_WIDTH = 360
WORLD_HEIGHT = 215
ISO_COS = sqrt(3) / 2
ISO_SIN = 0.5
INK = "#14251f"
GREEN = "#147a50"
GRASS = "#88be73"
LIGHT_GRASS = "#b9d99d"
PALE_GRASS = "#e3f0d7"
BLUE = "#2563eb"
AMBER = "#e5a33b"
CORAL = "#e86e5b"


def points(values: list[tuple[int, int]]) -> str:
    return " ".join(f"{x},{y}" for x, y in values)


def projected(x: float, y: float, z: float = 38) -> tuple[int, int]:
    px = 280 + (x - y) * ISO_COS - 62
    py = 67 + (x + y) * ISO_SIN - z
    return round(px), round(py)


def polygon(
    values: list[tuple[float, float]],
    fill: str,
    stroke: str = INK,
    width: int = 2,
    z: float = 38,
    extra: str = "",
) -> str:
    return (
        f'<polygon points="{points([projected(x, y, z) for x, y in values])}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
        f'stroke-linejoin="round" {extra}/>'
    )


def line(
    values: list[tuple[float, float]],
    stroke: str = "#ffffff",
    width: int = 2,
    z: float = 38,
    extra: str = "",
) -> str:
    return (
        f'<polyline points="{points([projected(x, y, z) for x, y in values])}" '
        f'fill="none" stroke="{stroke}" stroke-width="{width}" '
        f'stroke-linecap="round" stroke-linejoin="round" {extra}/>'
    )


def ellipse(
    cx: float,
    cy: float,
    rx: float,
    ry: float,
    fill: str,
    stroke: str = "#ffffff",
    width: int = 2,
    z: float = 38,
) -> str:
    x, y = projected(cx, cy, z)
    screen_rx = round(sqrt((rx * ISO_COS) ** 2 + (ry * ISO_COS) ** 2))
    screen_ry = round(sqrt((rx * ISO_SIN) ** 2 + (ry * ISO_SIN) ** 2))
    return (
        f'<ellipse cx="{x}" cy="{y}" rx="{screen_rx}" ry="{screen_ry}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'
    )


def circle_on_field(x: float, y: float, fill: str, radius: int = 5) -> str:
    px, py = projected(x, y)
    return (
        f'<circle cx="{px}" cy="{py}" r="{radius}" fill="{fill}" '
        f'stroke="#ffffff" stroke-width="2"/>'
    )


def perimeter() -> list[str]:
    outer = [(0, 0), (WORLD_WIDTH, 0), (WORLD_WIDTH, WORLD_HEIGHT), (0, WORLD_HEIGHT)]
    lower_z = 0
    top_z = 38
    right_face = [
        projected(WORLD_WIDTH, 0, top_z),
        projected(WORLD_WIDTH, WORLD_HEIGHT, top_z),
        projected(WORLD_WIDTH, WORLD_HEIGHT, lower_z),
        projected(WORLD_WIDTH, 0, lower_z),
    ]
    front_face = [
        projected(WORLD_WIDTH, WORLD_HEIGHT, top_z),
        projected(0, WORLD_HEIGHT, top_z),
        projected(0, WORLD_HEIGHT, lower_z),
        projected(WORLD_WIDTH, WORLD_HEIGHT, lower_z),
    ]
    return [
        f'<polygon points="{points(right_face)}" fill="#5e9561" stroke="{INK}" stroke-width="2"/>',
        f'<polygon points="{points(front_face)}" fill="#78a96b" stroke="{INK}" stroke-width="2"/>',
        polygon(outer, PALE_GRASS, INK, z=top_z),
    ]


def floodlights() -> list[str]:
    result: list[str] = []
    for x, y in [(30, 25), (330, 25), (30, 188), (330, 188)]:
        base_x, base_y = projected(x, y, 39)
        top_x, top_y = projected(x, y, 107)
        result.append(
            f'<path d="M{base_x} {base_y}V{top_y}m-9 0h18m-15-6h12" '
            f'fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
        )
        for dx in (-6, 0, 6):
            result.append(
                f'<circle cx="{top_x + dx}" cy="{top_y - 4}" r="2" '
                f'fill="{AMBER}" stroke="{INK}" stroke-width="2"/>'
            )
    return result


def cricket_scene() -> str:
    field = [(22, 18), (338, 18), (338, 197), (22, 197)]
    result = perimeter()
    result.extend(
        [
            polygon(field, GRASS, "#ffffff"),
            polygon([(42, 34), (318, 34), (318, 181), (42, 181)], "#7fb86c"),
            line([(22, 108), (338, 108)]),
            polygon([(153, 77), (207, 77), (207, 137), (153, 137)], "#cbb58a"),
            line([(148, 79), (212, 79)]),
            line([(148, 135), (212, 135)]),
            line([(159, 78), (159, 88)]),
            line([(168, 78), (168, 88)]),
            line([(177, 78), (177, 88)]),
            line([(159, 127), (159, 137)]),
            line([(168, 127), (168, 137)]),
            line([(177, 127), (177, 137)]),
            ellipse(180, 107, 6, 6, "none", "#ffffff"),
            circle_on_field(80, 68, BLUE),
            circle_on_field(108, 146, AMBER),
            circle_on_field(249, 62, BLUE),
            circle_on_field(278, 145, AMBER),
            circle_on_field(220, 99, CORAL, 4),
        ]
    )
    result.extend(floodlights())
    return "\n".join(result)


def sampled_ellipse(cx: float, cy: float, rx: float, ry: float, count: int = 32):
    return [
        (
            round(cx + rx * cos(2 * pi * index / count)),
            round(cy + ry * sin(2 * pi * index / count)),
        )
        for index in range(count + 1)
    ]


def football_scene() -> str:
    field = [(20, 17), (340, 17), (340, 198), (20, 198)]
    result = perimeter()
    result.extend(
        [
            polygon(field, "#78b964", "#ffffff"),
            polygon([(38, 31), (322, 31), (322, 184), (38, 184)], "#85c875"),
            line([(180, 17), (180, 198)]),
            line([(20, 45), (85, 45), (85, 170), (20, 170)]),
            line([(340, 45), (275, 45), (275, 170), (340, 170)]),
            line([(20, 69), (52, 69), (52, 146), (20, 146)]),
            line([(340, 69), (308, 69), (308, 146), (340, 146)]),
            line(sampled_ellipse(180, 107, 27, 27)),
            ellipse(180, 107, 3, 3, "#ffffff", "#ffffff", 2),
            circle_on_field(87, 67, BLUE),
            circle_on_field(111, 148, AMBER),
            circle_on_field(248, 64, BLUE),
            circle_on_field(270, 147, AMBER),
            circle_on_field(218, 104, CORAL, 5),
        ]
    )
    for x, direction in [(20, -1), (340, 1)]:
        goal_depth = 13
        x_outer = x + direction * goal_depth
        result.append(
            polygon(
                [
                    (x, 96),
                    (x_outer, 96),
                    (x_outer, 118),
                    (x, 118),
                ],
                "#dcefe1",
                "#ffffff",
                z=38,
            )
        )
        result.append(line([(x_outer, 96), (x_outer, 118)], INK))
        for y in (100, 105, 110, 115):
            result.append(line([(x_outer, y), (x, y)], "#9dbba2"))
    result.extend(floodlights())
    return "\n".join(result)


def svg_document(title: str, description: str, scene: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title description">
  <title id="title">{title}</title>
  <desc id="description">{description}</desc>
  <defs>
    <linearGradient id="canvas" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#f2f8f3"/>
    </linearGradient>
    <filter id="soft-shadow" x="-20%" y="-20%" width="150%" height="165%">
      <feDropShadow dx="0" dy="12" stdDeviation="13" flood-color="#147a50" flood-opacity="0.16"/>
    </filter>
  </defs>
  <rect x="16" y="16" width="528" height="358" rx="20" fill="url(#canvas)"/>
  <ellipse cx="288" cy="214" rx="206" ry="118" fill="#b9d99d" opacity="0.14"/>
  <g filter="url(#soft-shadow)">
    {scene}
  </g>
</svg>
'''


def discovery_window() -> str:
    scene = football_scene()
    chips = [
        (42, "Cricket", 72),
        (126, "Football", 82),
        (220, "Badminton", 100),
    ]
    chip_markup = []
    for x, label, width in chips:
        fill = "#e8f4e9" if label == "Cricket" else "#ffffff"
        stroke = GREEN if label == "Cricket" else "#dce5df"
        chip_markup.append(
            f'<rect x="{x}" y="433" width="{width}" height="28" rx="14" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            f'<text x="{x + width // 2}" y="452" text-anchor="middle" '
            'font-family="Plus Jakarta Sans, sans-serif" font-size="12" '
            f'font-weight="700" fill="{INK}">{label}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%" viewBox="0 0 680 500" role="img" aria-labelledby="title description">
  <title id="title">Kridaz ground discovery window</title>
  <desc id="description">A framed sports-ground scene with cricket, football and badminton filters.</desc>
  <defs>
    <linearGradient id="window-fill" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#f2f8f3"/>
    </linearGradient>
    <filter id="window-shadow" x="-15%" y="-15%" width="140%" height="150%">
      <feDropShadow dx="0" dy="13" stdDeviation="15" flood-color="#147a50" flood-opacity="0.18"/>
    </filter>
  </defs>
  <rect x="18" y="18" width="644" height="464" rx="22" fill="url(#window-fill)" stroke="#dce5df" stroke-width="2" filter="url(#window-shadow)"/>
  <path d="M20 70h640" fill="none" stroke="#dce5df" stroke-width="2"/>
  <circle cx="45" cy="45" r="6" fill="{CORAL}"/>
  <circle cx="66" cy="45" r="6" fill="{AMBER}"/>
  <circle cx="87" cy="45" r="6" fill="{GREEN}"/>
  <rect x="190" y="33" width="300" height="24" rx="12" fill="#f2f6f3" stroke="#dce5df" stroke-width="2"/>
  <text x="340" y="50" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="12" font-weight="700" fill="{INK}">KRIDAZ · GROUND DISCOVERY</text>
  <g transform="translate(60 58) scale(0.9)">
    {scene}
  </g>
  <text x="42" y="417" font-family="Plus Jakarta Sans, sans-serif" font-size="12" font-weight="800" letter-spacing="1" fill="#52635d">SPORT FILTERS</text>
  {''.join(chip_markup)}
  <text x="600" y="451" text-anchor="end" font-family="Plus Jakarta Sans, sans-serif" font-size="12" font-weight="700" fill="{GREEN}">DISCOVER</text>
</svg>
'''


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    assets = {
        "cricket-ground-isometric.svg": svg_document(
            "Isometric cricket ground",
            "A stylized cricket turf with central pitch, wickets, boundary, players and floodlights.",
            cricket_scene(),
        ),
        "football-pitch-isometric.svg": svg_document(
            "Isometric football pitch",
            "A stylized football pitch with center circle, penalty boxes, goals, players and floodlights.",
            football_scene(),
        ),
        "ground-discovery-window.svg": discovery_window(),
    }
    for filename, artwork in assets.items():
        (OUTPUT / filename).write_text(artwork, encoding="utf-8")
        print(f"Wrote {OUTPUT / filename}")


if __name__ == "__main__":
    main()
