"""Exact symbolic constructions and calibrated ``.euclid-graphic`` SVGs for *Mysterium Cosmographicum*.

Generates canonical 5-layer ``.euclid-graphic`` vectorizations in
``resources/mysterium_cosmographicum/folios/`` constructed strictly from exact
``SymPy`` algebraic coordinates and Kepler's / Copernicus's / Mästlin's expressed
astronomical proportions, calibrated cleanly to the 1596 Tübingen woodcuts.
"""

from __future__ import annotations

import math
from html import escape
from pathlib import Path

import sympy as sp

REPO_ROOT = Path(__file__).resolve().parents[3]
MYSTERIUM_FOLIOS = REPO_ROOT / "resources" / "mysterium_cosmographicum" / "folios"

_STYLE_BLOCK = """  <style>
    .geometor-svg {
      --geom-fg: #18181b;
      --geom-bg: #ffffff;
      --geom-accent: #c88a1e;
      --geom-assert: #16a34a;
      --geom-secondary: #64748b;
      --geom-point-stroke: #ffffff;
      font-family: "Fira Sans Condensed", "Fira Sans", sans-serif;
      background-color: var(--geom-bg);
    }
    .geom-line, .geom-circle, .geom-arc {
      stroke: var(--geom-fg);
      stroke-linecap: round;
      stroke-linejoin: round;
      fill: none;
    }
    .geom-dashed {
      stroke: var(--geom-secondary);
      stroke-linecap: round;
      fill: none;
    }
    .geom-polygon, .wedge {
      fill: none;
      stroke: none;
    }
    .geom-point {
      fill: var(--geom-fg);
      stroke: var(--geom-point-stroke);
      stroke-width: 1.0;
    }
    .geom-label {
      fill: var(--geom-fg);
      stroke: none;
      font-family: "Fira Sans Condensed", "Fira Sans", sans-serif;
      font-weight: 700;
      font-style: normal;
    }
    .geom-glyph {
      fill: var(--geom-fg);
      stroke: none;
      font-family: "DejaVu Sans", "Noto Sans Symbols", sans-serif;
      font-weight: 400;
      font-style: normal;
    }
  </style>"""

_DEFS_BLOCK = """  <defs>
    <marker id="geom-tick-1" viewBox="-6 -6 12 12" refX="0" refY="0" markerWidth="12" markerHeight="12" orient="auto" markerUnits="userSpaceOnUse">
      <line x1="0" y1="-4.5" x2="0" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.6" stroke-linecap="round"/>
    </marker>
    <marker id="geom-tick-2" viewBox="-6 -6 12 12" refX="0" refY="0" markerWidth="12" markerHeight="12" orient="auto" markerUnits="userSpaceOnUse">
      <line x1="-1.8" y1="-4.5" x2="-1.8" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.5" stroke-linecap="round"/>
      <line x1="1.8" y1="-4.5" x2="1.8" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.5" stroke-linecap="round"/>
    </marker>
    <marker id="geom-tick-3" viewBox="-6 -6 12 12" refX="0" refY="0" markerWidth="12" markerHeight="12" orient="auto" markerUnits="userSpaceOnUse">
      <line x1="-3.4" y1="-4.5" x2="-3.4" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.4" stroke-linecap="round"/>
      <line x1="0" y1="-4.5" x2="0" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.4" stroke-linecap="round"/>
      <line x1="3.4" y1="-4.5" x2="3.4" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.4" stroke-linecap="round"/>
    </marker>
  </defs>"""


class PixelStageBuilder:
    """5-layer ``.euclid-graphic`` SVG emitter in calibrated scan pixel coordinates."""

    def __init__(
        self,
        folio: str,
        graphic: str,
        aria_label: str,
        width: int,
        height: int,
    ) -> None:
        self.folio = folio
        self.graphic = graphic
        self.aria_label = aria_label
        self.width = width
        self.height = height
        self.graphics: list[str] = []
        self.highlights: list[str] = []
        self.elements: list[str] = []
        self.points: list[str] = []
        self.labels: list[str] = []

    def add_segment(
        self,
        p1: tuple[float, float],
        p2: tuple[float, float],
        *,
        data_ref: str = "",
        aliases: list[str] | None = None,
        cls: str = "geom-line",
        stroke: str | None = None,
        stroke_width: float = 2.0,
        dashed: bool = False,
        opacity: float | None = None,
        layer: str = "elements",
    ) -> None:
        x1, y1 = p1
        x2, y2 = p2
        mx, my = 0.5 * (x1 + x2), 0.5 * (y1 + y2)
        attrs = [
            f'class="{cls}"',
            f'd="M {x1:.2f} {y1:.2f} L {mx:.2f} {my:.2f} L {x2:.2f} {y2:.2f}"',
            'fill="none"',
        ]
        if data_ref:
            attrs.append(f'data-ref="{escape(data_ref)}"')
        if aliases:
            attrs.append(f'data-aliases="{escape(" ".join(aliases))}"')
        if stroke:
            attrs.append(f'stroke="{stroke}"')
        attrs.append(f'stroke-width="{stroke_width:.2f}"')
        if dashed:
            attrs.append('stroke-dasharray="6 4"')
        if opacity is not None:
            attrs.append(f'opacity="{opacity:.2f}"')
        line = "    <path " + " ".join(attrs) + "/>"
        if layer == "graphics":
            self.graphics.append(line)
        else:
            self.elements.append(line)

    def add_circle(
        self,
        cx: float,
        cy: float,
        r: float,
        *,
        data_ref: str = "",
        aliases: list[str] | None = None,
        cls: str = "geom-circle",
        stroke: str | None = None,
        stroke_width: float = 2.0,
        dashed: bool = False,
        opacity: float | None = None,
    ) -> None:
        attrs = [
            f'class="{cls}"',
            f'cx="{cx:.2f}"',
            f'cy="{cy:.2f}"',
            f'r="{r:.2f}"',
            'fill="none"',
        ]
        if data_ref:
            attrs.append(f'data-ref="{escape(data_ref)}"')
        if aliases:
            attrs.append(f'data-aliases="{escape(" ".join(aliases))}"')
        if stroke:
            attrs.append(f'stroke="{stroke}"')
        attrs.append(f'stroke-width="{stroke_width:.2f}"')
        if dashed:
            attrs.append('stroke-dasharray="6 4"')
        if opacity is not None:
            attrs.append(f'opacity="{opacity:.2f}"')
        self.elements.append("    <circle " + " ".join(attrs) + "/>")

    def add_arc_ccw(
        self,
        cx: float,
        cy: float,
        r: float,
        start_deg: float,
        end_deg: float,
        *,
        data_ref: str = "",
        aliases: list[str] | None = None,
        cls: str = "geom-arc",
        stroke: str | None = None,
        stroke_width: float = 2.0,
        dashed: bool = False,
        highlight_overlay: bool = False,
    ) -> None:
        """Emit a 2-segment open circular arc (math CCW degrees)."""
        mid_deg = 0.5 * (start_deg + end_deg)
        p1 = (cx + r * math.cos(math.radians(start_deg)), cy - r * math.sin(math.radians(start_deg)))
        pm = (cx + r * math.cos(math.radians(mid_deg)), cy - r * math.sin(math.radians(mid_deg)))
        p2 = (cx + r * math.cos(math.radians(end_deg)), cy - r * math.sin(math.radians(end_deg)))
        sweep = 0 if end_deg >= start_deg else 1
        d_str = (
            f"M {p1[0]:.2f} {p1[1]:.2f} A {r:.2f} {r:.2f} 0 0 {sweep} {pm[0]:.2f} {pm[1]:.2f} "
            f"A {r:.2f} {r:.2f} 0 0 {sweep} {p2[0]:.2f} {p2[1]:.2f}"
        )
        attrs = [f'class="{cls}"', f'd="{d_str}"', 'fill="none"']
        if data_ref:
            attrs.append(f'data-ref="{escape(data_ref)}"')
        if aliases:
            attrs.append(f'data-aliases="{escape(" ".join(aliases))}"')
        if stroke:
            attrs.append(f'stroke="{stroke}"')
        attrs.append(f'stroke-width="{stroke_width:.2f}"')
        if dashed:
            attrs.append('stroke-dasharray="6 4"')
        self.elements.append("    <path " + " ".join(attrs) + "/>")
        if highlight_overlay and data_ref:
            self.highlights.append(
                f'    <path class="geom-ang-arc geom-overlay" d="{d_str}" fill="none" data-ref="{escape(data_ref)}"/>'
            )

    def add_wedge(
        self,
        pts: list[tuple[float, float]],
        *,
        data_ref: str,
        cls: str = "wedge",
    ) -> None:
        pts_str = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        self.highlights.append(
            f'    <polygon class="{cls}" points="{pts_str}" data-ref="{escape(data_ref)}"/>'
        )

    def add_point(
        self,
        x: float,
        y: float,
        *,
        data_ref: str,
        r: float = 3.2,
        fill: str | None = None,
    ) -> None:
        fill_attr = f' fill="{fill}"' if fill else ""
        self.points.append(
            f'    <circle class="geom-point" cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" data-ref="{escape(data_ref)}"{fill_attr}/>'
        )

    def add_label(
        self,
        x: float,
        y: float,
        text: str,
        *,
        data_ref: str = "",
        font_size: float = 14.0,
        anchor: str = "middle",
        fill: str | None = None,
        is_glyph: bool = False,
    ) -> None:
        ref_attr = f' data-ref="{escape(data_ref)}"' if data_ref else ""
        fill_attr = f' fill="{fill}"' if fill else ""
        cls = "geom-label geom-glyph" if is_glyph else "geom-label"
        style_font = (
            "font-family: 'DejaVu Sans', 'Noto Sans Symbols', sans-serif; font-weight: 400;"
            if is_glyph
            else "font-family: 'Fira Sans Condensed', 'Fira Sans', sans-serif; font-weight: 700;"
        )
        self.labels.append(
            f'    <text class="{cls}" x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}"'
            f' dominant-baseline="central" style="font-size: {font_size:.1f}px; font-style: normal; {style_font}"'
            f'{ref_attr}{fill_attr}>{escape(text)}</text>'
        )

    def render(self) -> str:
        gid = f"{self.folio}.{self.graphic}"
        return "\n".join(
            [
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}"'
                f' width="{self.width}" height="{self.height}" class="geometor-svg euclid-graphic"'
                f' data-coord-space="pixel" data-graphic-id="{gid}" data-folio="{self.folio}"'
                f' data-graphic="{self.graphic}" role="img" aria-label="{escape(self.aria_label)}">',
                _STYLE_BLOCK,
                _DEFS_BLOCK,
                '  <g data-layer="graphics" id="graphics">',
                *self.graphics,
                "  </g>",
                '  <g data-layer="highlights" id="highlights" style="pointer-events: none;">',
                *self.highlights,
                "  </g>",
                '  <g data-layer="elements" id="elements">',
                *self.elements,
                "  </g>",
                '  <g data-layer="points" id="points">',
                *self.points,
                "  </g>",
                '  <g data-layer="labels" id="labels">',
                *self.labels,
                "  </g>",
                "</svg>",
                "",
            ]
        )


def _sym_ngon_px(
    cx: float,
    cy: float,
    r: float,
    n: int,
    *,
    start_deg: float = 90.0,
) -> list[tuple[float, float]]:
    """Compute vertices of a regular n-gon from exact SymPy trig."""
    pts: list[tuple[float, float]] = []
    for k in range(n):
        ang = sp.rad(sp.nsimplify(start_deg) + sp.Rational(360 * k, n))
        vx = cx + r * float(sp.N(sp.cos(ang)))
        vy = cy - r * float(sp.N(sp.sin(ang)))
        pts.append((vx, vy))
    return pts


def build_0052_g1() -> str:
    """Cap. XII (p. 42) — Six vertical circle-inscribed polygons and star polygons (297x1175)."""
    svg = PixelStageBuilder(
        "0052",
        "g1",
        "Mysterium Cosmographicum Cap. XII (p. 42): Six harmonic circle divisions",
        297,
        1175,
    )

    # 1. Square (4-gon)
    cx, cy, r = 193.5, 96.0, 75.0
    svg.add_circle(cx, cy, r, data_ref="poly4_c", stroke_width=2.6)
    sq = _sym_ngon_px(cx, cy, r, 4, start_deg=45.0)
    for i in range(4):
        svg.add_segment(sq[i], sq[(i + 1) % 4], data_ref="poly4", stroke_width=2.2)

    # 2. Diameter (2-gon)
    cx, cy, r = 202.5, 232.0, 48.5
    svg.add_circle(cx, cy, r, data_ref="poly2_c", stroke_width=2.4)
    svg.add_segment((cx, cy - r), (cx, cy + r), data_ref="poly2", stroke_width=2.4)

    # 3. Pentagon (5-gon)
    cx, cy, r = 188.5, 384.5, 86.5
    svg.add_circle(cx, cy, r, data_ref="poly5_c", stroke_width=2.6)
    p5 = _sym_ngon_px(cx, cy, r, 5, start_deg=90.0)
    for i in range(5):
        svg.add_segment(
            p5[i], p5[(i + 1) % 5], data_ref="poly5",
            stroke="var(--geom-accent, #c88a1e)", stroke_width=2.3,
        )

    # 4. Hexagon (6-gon)
    cx, cy, r = 187.5, 563.5, 84.5
    svg.add_circle(cx, cy, r, data_ref="poly6_c", stroke_width=2.6)
    p6 = _sym_ngon_px(cx, cy, r, 6, start_deg=90.0)
    for i in range(6):
        svg.add_segment(p6[i], p6[(i + 1) % 6], data_ref="poly6", stroke_width=2.2)

    # 5. Pentagram {5/2} (†)
    cx, cy, r = 152.0, 786.0, 121.0
    svg.add_circle(cx, cy, r, data_ref="star52_c", stroke_width=2.8)
    s5 = _sym_ngon_px(cx, cy, r, 5, start_deg=90.0)
    for i in range(5):
        svg.add_segment(
            s5[i], s5[(i + 2) % 5], data_ref="star52",
            stroke="var(--geom-accent, #c88a1e)", stroke_width=2.4,
        )
    svg.add_label(10.0, cy, "†", data_ref="star52", font_size=22.0)

    # 6. Octagram {8/3} (*)
    cx, cy, r = 154.0, 1030.0, 121.0
    svg.add_circle(cx, cy, r, data_ref="star83_c", stroke_width=2.8)
    s8 = _sym_ngon_px(cx, cy, r, 8, start_deg=90.0)
    for i in range(8):
        svg.add_segment(
            s8[i], s8[(i + 3) % 8], data_ref="star83",
            stroke="var(--geom-assert, #16a34a)", stroke_width=2.2,
        )
    svg.add_label(11.0, cy, "*", data_ref="star83", font_size=24.0)

    return svg.render()


def build_0016_g1() -> str:
    """Praefatio (p. 9) — Schema magnarum Coniunctionum 40-chord rosette (1500x1500)."""
    svg = PixelStageBuilder(
        "0016",
        "g1",
        "Mysterium Cosmographicum Praefatio (p. 9): Schema magnarum Coniunctionum Saturni et Iovis",
        1500,
        1500,
    )
    cx, cy = 757.0, 750.0
    r_out = 736.0
    r_mid = 694.0
    # Exact chord step: 243 deg = 8 signs + 3 deg -> minor central angle = 117 deg, half = 58.5 deg
    step_deg = 243.0
    r_caustic = r_mid * float(sp.N(sp.cos(sp.rad(sp.Rational(117, 2)))))  # ~362.6

    svg.add_circle(cx, cy, r_out, data_ref="cZOD_out", stroke_width=2.8)
    svg.add_circle(cx, cy, r_mid, data_ref="cZOD_mid", stroke_width=2.5)
    svg.add_circle(
        cx, cy, r_caustic, data_ref="cCAUSTIC",
        stroke="var(--geom-accent, #c88a1e)", stroke_width=2.8,
    )

    # 12 zodiac divisions (30 deg each, CCW from 0 deg = Aries/Pisces cusp, 90 deg = Gemini/Cancer cusp)
    zodiac_glyphs = [
        "♈\uFE0E", "♉\uFE0E", "♊\uFE0E", "♋\uFE0E", "♌\uFE0E", "♍\uFE0E",
        "♎\uFE0E", "♏\uFE0E", "♐\uFE0E", "♑\uFE0E", "♒\uFE0E", "♓\uFE0E",
    ]
    for m, glyph in enumerate(zodiac_glyphs):
        cusp_rad = math.radians(30.0 * m)
        p_in = (cx + r_mid * math.cos(cusp_rad), cy - r_mid * math.sin(cusp_rad))
        p_out = (cx + r_out * math.cos(cusp_rad), cy - r_out * math.sin(cusp_rad))
        svg.add_segment(p_in, p_out, data_ref=f"zod{m}", stroke_width=2.2)

        mid_rad = math.radians(30.0 * m + 15.0)
        gx = cx + 0.5 * (r_mid + r_out) * math.cos(mid_rad)
        gy = cy - 0.5 * (r_mid + r_out) * math.sin(mid_rad)
        svg.add_label(gx, gy, glyph, data_ref=f"zod{m}", font_size=26.0, is_glyph=True)

    # 40 sequential Great Conjunctions (k = 1..40, angle = (k - 1) * 243 deg mod 360)
    pts40: list[tuple[float, float]] = []
    for k in range(40):
        ang = math.radians((k * step_deg) % 360.0)
        pts40.append((cx + r_mid * math.cos(ang), cy - r_mid * math.sin(ang)))

    for k in range(40):
        p1 = pts40[k]
        p2 = pts40[(k + 1) % 40]
        svg.add_segment(p1, p2, data_ref=f"conj{k + 1}", stroke_width=1.7)

    for k, (px, py) in enumerate(pts40):
        idx = k + 1
        svg.add_point(px, py, data_ref=f"P{idx}", r=3.2)
        ang = math.radians((k * step_deg) % 360.0)
        # Number printed inside each outer diamond cell (~r_mid - 54 px)
        lx = cx + (r_mid - 54.0) * math.cos(ang)
        ly = cy - (r_mid - 54.0) * math.sin(ang)
        svg.add_label(lx, ly, str(idx), data_ref=f"P{idx}", font_size=18.0)

    return svg.render()


def _tangent_ray_to_circle(
    px: float,
    py: float,
    cx: float,
    cy: float,
    r: float,
) -> tuple[tuple[float, float], tuple[float, float]]:
    """Return exact left/right Euclidean tangent points (Elements III.17) from P to circle (C, r)."""
    dx = cx - px
    dy = cy - py
    d = math.hypot(dx, dy)
    if d <= r:
        return (cx - r, cy), (cx + r, cy)
    alpha = math.asin(r / d)
    base = math.atan2(dy, dx)
    t_len = math.sqrt(d * d - r * r)
    p_left = (px + t_len * math.cos(base + alpha), py + t_len * math.sin(base + alpha))
    p_right = (px + t_len * math.cos(base - alpha), py + t_len * math.sin(base - alpha))
    return p_left, p_right


def _ray_circle_exit(
    px: float,
    py: float,
    tx: float,
    ty: float,
    cx: float,
    cy: float,
    r_target: float,
    *,
    near: bool = False,
) -> tuple[float, float]:
    """Extend ray P -> T forward to its intersection with circle (cx, cy, r_target)."""
    vx, vy = tx - px, ty - py
    norm = math.hypot(vx, vy)
    ux, uy = vx / norm, vy / norm
    ox, oy = px - cx, py - cy
    b = ox * ux + oy * uy
    c = ox * ox + oy * oy - r_target * r_target
    disc = max(0.0, b * b - c)
    s1 = -b - math.sqrt(disc)
    s2 = -b + math.sqrt(disc)
    s = s1 if (near and s1 > 1.0) else s2
    return (px + s * ux, py + s * uy)


def build_0026_g1() -> str:
    """Tabella I (post Cap. I, p. 18) — Copernican heliocentric orbs & annual parallaxes."""
    # Diagram crop bbox: [40, 145, 1226, 1318] inside 1284x1800
    w, h = 1226, 1318
    svg = PixelStageBuilder(
        "0026",
        "g1",
        "Tabella I (1596, p. 18): Copernican heliocentric orbs and annual parallaxes",
        w,
        h,
    )
    # Center Sol at (604, 658) in diagram_bbox -> keep outer Saturn circle strictly inside [0, 1226]
    cx, cy = 604.0, 658.0
    # True Copernican mean radii scaled to woodcut (R_ter = 67 px)
    r_sat = 600.0
    r_jup = 374.0
    r_mar = 128.0
    r_ter = 67.0
    r_ven = 44.0
    r_mer = 22.0
    r_luna = 12.0

    # Concentric planetary orbs
    svg.add_circle(cx, cy, r_sat, data_ref="cSAT", stroke_width=3.0)
    svg.add_circle(cx, cy, r_jup, data_ref="cJUP", stroke_width=2.6)
    svg.add_circle(
        cx, cy, r_mar, data_ref="cMAR",
        stroke="var(--geom-accent, #c88a1e)", stroke_width=2.4,
    )
    svg.add_circle(
        cx, cy, r_ter, data_ref="cTER",
        stroke="var(--geom-assert, #16a34a)", stroke_width=2.6,
    )
    svg.add_circle(cx, cy, r_ven, data_ref="cVEN", stroke_width=2.0)
    svg.add_circle(cx, cy, r_mer, data_ref="cMER", stroke_width=1.8)

    # Vertical diameter L-M (subtle guide)
    svg.add_segment(
        (cx, cy - r_sat), (cx, cy + r_sat),
        data_ref="/ L M /", cls="geom-dashed", dashed=True, opacity=0.35, layer="graphics",
    )

    # Axial points on vertical line
    pt_l = (cx, cy - r_sat)
    pt_m = (cx, cy + r_sat)
    pt_i = (cx, cy - r_jup)
    pt_k = (cx, cy + r_jup)
    pt_g = (cx, cy - r_mar)
    pt_h = (cx, cy + r_mar)
    pt_a = (cx, cy - r_ter)
    pt_b = (cx, cy + r_ter)
    pt_c = (cx - r_ven, cy)
    pt_d = (cx + r_ven, cy)
    pt_e = (cx, cy - r_mer)
    pt_f = (cx, cy + r_mer)

    # Lunar epicycle centered at A
    svg.add_circle(
        pt_a[0], pt_a[1], r_luna, data_ref="cLUNA",
        cls="geom-dashed", dashed=True, stroke_width=1.5,
    )

    # Exact Euclidean tangent rays from L, I, G to Earth's orb cTER, and from A to cVEN, cMER
    pt_p_l, pt_n_l = _tangent_ray_to_circle(pt_l[0], pt_l[1], cx, cy, r_ter)
    pt_r = _ray_circle_exit(pt_l[0], pt_l[1], pt_p_l[0], pt_p_l[1], cx, cy, r_jup, near=True)
    pt_s = _ray_circle_exit(pt_l[0], pt_l[1], pt_n_l[0], pt_n_l[1], cx, cy, r_jup, near=True)
    # R, S sit on Jupiter's upper limb; L-rays continue to cTER tangent points P, N
    svg.add_segment(pt_l, pt_p_l, data_ref="/ L P /", stroke_width=1.9)
    svg.add_segment(pt_l, pt_n_l, data_ref="/ L N /", stroke_width=1.9)
    svg.add_segment(pt_r, pt_s, data_ref="/ R S /", stroke_width=1.6)

    # I (Jupiter) tangent rays to cTER (P, N) stopping at lower tangent arc
    pt_p_i, pt_n_i = _tangent_ray_to_circle(pt_i[0], pt_i[1], cx, cy, r_ter)
    svg.add_segment(pt_i, pt_p_i, data_ref="/ I P /", stroke_width=1.9)
    svg.add_segment(pt_i, pt_n_i, data_ref="/ I N /", stroke_width=1.9)

    # G (Mars) tangent rays to cTER extended to T, V arc (r = 138 around Sol)
    r_tv = 138.0
    pt_t_tan, pt_v_tan = _tangent_ray_to_circle(pt_g[0], pt_g[1], cx, cy, r_ter)
    pt_t = _ray_circle_exit(pt_g[0], pt_g[1], pt_t_tan[0], pt_t_tan[1], cx, cy, r_tv)
    pt_v = _ray_circle_exit(pt_g[0], pt_g[1], pt_v_tan[0], pt_v_tan[1], cx, cy, r_tv)
    svg.add_segment(
        pt_g, pt_t, data_ref="/ G T /",
        stroke="var(--geom-accent, #c88a1e)", stroke_width=2.0,
    )
    svg.add_segment(
        pt_g, pt_v, data_ref="/ G V /",
        stroke="var(--geom-accent, #c88a1e)", stroke_width=2.0,
    )

    # A (Earth) tangent rays to cVEN extended to X, Y arc (r = 158)
    r_xy = 158.0
    pt_x_tan, pt_y_tan = _tangent_ray_to_circle(pt_a[0], pt_a[1], cx, cy, r_ven)
    pt_x = _ray_circle_exit(pt_a[0], pt_a[1], pt_x_tan[0], pt_x_tan[1], cx, cy, r_xy)
    pt_y = _ray_circle_exit(pt_a[0], pt_a[1], pt_y_tan[0], pt_y_tan[1], cx, cy, r_xy)
    svg.add_segment(
        pt_a, pt_x, data_ref="/ A X /",
        stroke="var(--geom-assert, #16a34a)", stroke_width=1.9,
    )
    svg.add_segment(
        pt_a, pt_y, data_ref="/ A Y /",
        stroke="var(--geom-assert, #16a34a)", stroke_width=1.9,
    )

    # A (Earth) tangent rays to cMER extended to Æ, Z arc (r = 182)
    r_az = 182.0
    pt_ae_tan, pt_z_tan = _tangent_ray_to_circle(pt_a[0], pt_a[1], cx, cy, r_mer)
    pt_ae = _ray_circle_exit(pt_a[0], pt_a[1], pt_ae_tan[0], pt_ae_tan[1], cx, cy, r_az)
    pt_z = _ray_circle_exit(pt_a[0], pt_a[1], pt_z_tan[0], pt_z_tan[1], cx, cy, r_az)
    svg.add_segment(pt_a, pt_ae, data_ref="/ A Ae /", stroke_width=1.8)
    svg.add_segment(pt_a, pt_z, data_ref="/ A Z /", stroke_width=1.8)

    # Three lower parallax arcs (T-V, X-Y, Æ-Z) centered at Sol
    def _deg_ccw(pt: tuple[float, float]) -> float:
        return math.degrees(math.atan2(-(pt[1] - cy), pt[0] - cx)) % 360.0

    svg.add_arc_ccw(cx, cy, r_tv, _deg_ccw(pt_t), _deg_ccw(pt_v), data_ref="< T G V )", stroke="var(--geom-accent, #c88a1e)", stroke_width=2.0, highlight_overlay=True)
    svg.add_arc_ccw(cx, cy, r_xy, _deg_ccw(pt_x), _deg_ccw(pt_y), data_ref="< X A Y )", stroke="var(--geom-assert, #16a34a)", stroke_width=2.0, highlight_overlay=True)
    svg.add_arc_ccw(cx, cy, r_az, _deg_ccw(pt_ae), _deg_ccw(pt_z), data_ref="< Z A Ae )", stroke_width=2.0, highlight_overlay=True)

    # Angle highlight wedges
    svg.add_wedge([pt_l, pt_r, pt_s], data_ref="< R L S )")
    svg.add_wedge([pt_i, pt_p_i, pt_n_i], data_ref="< P I N )")
    svg.add_wedge([pt_g, pt_t, pt_v], data_ref="< T G V )")
    svg.add_wedge([pt_a, pt_x, pt_y], data_ref="< X A Y )")
    svg.add_wedge([pt_a, pt_ae, pt_z], data_ref="< Z A Ae )")

    # Key points
    svg.add_point(cx, cy, data_ref="Sol", r=5.0, fill="var(--geom-accent, #c88a1e)")
    for ref, pt in (
        ("L", pt_l), ("M", pt_m), ("I", pt_i), ("K", pt_k),
        ("G", pt_g), ("H", pt_h), ("A", pt_a), ("B", pt_b),
        ("C", pt_c), ("D", pt_d), ("E", pt_e), ("F", pt_f),
        ("R", pt_r), ("S", pt_s), ("P", pt_p_i), ("N", pt_n_i),
        ("T", pt_t), ("V", pt_v), ("X", pt_x), ("Y", pt_y),
        ("Ae", pt_ae), ("Z", pt_z),
    ):
        svg.add_point(pt[0], pt[1], data_ref=ref, r=3.2)

    # Authentic 1596 diagram labels & planetary glyphs
    svg.add_label(pt_l[0] + 18, pt_l[1] + 18, "L", data_ref="L", font_size=18.0)
    svg.add_label(pt_l[0] - 88, pt_l[1] + 22, "♄", data_ref="cSAT", font_size=22.0, is_glyph=True)
    svg.add_label(pt_m[0], pt_m[1] + 24, "M", data_ref="M", font_size=18.0)
    svg.add_label(pt_i[0], pt_i[1] - 18, "I", data_ref="I", font_size=18.0)
    svg.add_label(pt_i[0] - 115, pt_i[1] + 28, "♃", data_ref="cJUP", font_size=22.0, is_glyph=True)
    svg.add_label(pt_k[0], pt_k[1] - 20, "K", data_ref="K", font_size=18.0)
    svg.add_label(pt_g[0], pt_g[1] - 16, "G", data_ref="G", font_size=17.0)
    svg.add_label(pt_g[0] - 135, pt_g[1] + 100, "♂", data_ref="cMAR", font_size=21.0, is_glyph=True)
    svg.add_label(pt_h[0], pt_h[1] - 14, "H", data_ref="H", font_size=16.0)
    svg.add_label(pt_a[0] + 16, pt_a[1] - 8, "A", data_ref="A", font_size=16.0)
    svg.add_label(pt_b[0], pt_b[1] - 14, "B", data_ref="B", font_size=16.0)
    svg.add_label(pt_c[0] + 12, pt_c[1] - 10, "C", data_ref="cVEN", font_size=15.0)
    svg.add_label(pt_d[0] - 12, pt_d[1] - 10, "D", data_ref="cVEN", font_size=15.0)
    svg.add_label(pt_e[0], pt_e[1] - 12, "E", data_ref="cMER", font_size=14.0)
    svg.add_label(pt_f[0], pt_f[1] + 12, "F", data_ref="cMER", font_size=14.0)
    svg.add_label(pt_r[0] - 18, pt_r[1], "R", data_ref="R", font_size=17.0)
    svg.add_label(pt_s[0] + 18, pt_s[1], "S", data_ref="S", font_size=17.0)
    svg.add_label(pt_p_i[0] - 16, pt_p_i[1] + 4, "P", data_ref="P", font_size=16.0)
    svg.add_label(pt_n_i[0] + 16, pt_n_i[1] + 4, "N", data_ref="N", font_size=16.0)
    svg.add_label(pt_t[0] - 16, pt_t[1] + 6, "T", data_ref="T", font_size=16.0)
    svg.add_label(pt_v[0] + 16, pt_v[1] + 6, "V", data_ref="V", font_size=16.0)
    svg.add_label(pt_x[0] - 16, pt_x[1] + 10, "X", data_ref="X", font_size=16.0)
    svg.add_label(pt_y[0] + 16, pt_y[1] + 10, "Y", data_ref="Y", font_size=16.0)
    svg.add_label(pt_ae[0] - 16, pt_ae[1] + 14, "Æ", data_ref="Ae", font_size=16.0)
    svg.add_label(pt_z[0] + 16, pt_z[1] + 14, "Z", data_ref="Z", font_size=16.0)

    return svg.render()


def build_0027_g1() -> str:
    """Tabella II (post Cap. I, p. 18) — Ptolemaic epicycles & prosthaphaeresis arcs."""
    # Diagram bbox: [0, 40, 825, 1725] inside 1137x1800
    w, h = 825, 1725
    svg = PixelStageBuilder(
        "0027",
        "g1",
        "Tabella II (1596, p. 18): Ptolemaic geocentric epicycles and prosthaphaeresis arcs",
        w,
        h,
    )
    # Terra immobile center at (434, 1578) inside diagram_bbox -> (434, 1618) in full crop
    cx, cy = 434.0, 1578.0

    # Inner geocentric circles around Terra (Moon, Mercury, Venus)
    svg.add_circle(cx, cy, 15.0, data_ref="cLUNA_pt", stroke_width=1.6)
    svg.add_circle(cx, cy, 90.0, data_ref="cMER_pt", stroke_width=1.8)
    svg.add_circle(cx, cy, 174.0, data_ref="cVEN_pt", stroke_width=2.2)

    # Mercury & Venus epicycles satisfying exact sin(alpha/2) tangency (21.5° and 46°)
    d_mer = 120.0
    r_mer_ep = d_mer * math.sin(math.radians(21.5))
    svg.add_circle(cx, cy - d_mer, r_mer_ep, data_ref="cMER_ep", stroke_width=1.9)

    d_ven = 208.0
    r_ven_ep = d_ven * math.sin(math.radians(46.0))
    svg.add_circle(
        cx, cy - d_ven, r_ven_ep, data_ref="cVEN_ep",
        stroke="var(--geom-assert, #16a34a)", stroke_width=2.1,
    )

    # Three superior deferents & epicycles satisfying exact sin(alpha/2) tangency
    d_sat = 1315.0
    r_sat_ep = d_sat * math.sin(math.radians(6.0))
    d_jup = 974.0
    r_jup_ep = d_jup * math.sin(math.radians(11.0))
    d_mar = 486.0
    r_mar_ep = d_mar * math.sin(math.radians(42.0))

    # Deferent arcs centered at Terra passing through l, i, g, and outer Fixae bands
    for r_def, ref in (
        (d_mar, "cMAR_def"),
        (d_jup, "cJUP_def"),
        (d_sat, "cSAT_def"),
        (1542.0, "cFIXAE"),
        (1564.0, "cFIXAE_out"),
    ):
        half_span = min(48.0, math.degrees(math.asin(min(0.95, 420.0 / r_def))))
        svg.add_arc_ccw(
            cx, cy, r_def, 90.0 - half_span, 90.0 + half_span,
            data_ref=ref, stroke_width=2.0,
        )

    # Superior epicycle circles centered at l, i, g
    svg.add_circle(cx, cy - d_sat, r_sat_ep, data_ref="cSAT_ep", stroke_width=2.4)
    svg.add_circle(cx, cy - d_jup, r_jup_ep, data_ref="cJUP_ep", stroke_width=2.4)
    svg.add_circle(
        cx, cy - d_mar, r_mar_ep, data_ref="cMAR_ep",
        stroke="var(--geom-accent, #c88a1e)", stroke_width=2.4,
    )

    # Five Prosthaphaeresis tangent rays & nested concentric arc band
    arcs = [
        ("arcSAT", 12.0, 686.5, d_sat, "#94a3b8", "Saturni 12°"),
        ("arcJUP", 22.0, 672.0, d_jup, "#60a5fa", "Iovis 22°"),
        ("arcMER", 43.0, 663.5, 686.5, "#38bdf8", "Mercurii 43°"),
        ("arcMAR", 84.0, 656.5, 686.5, "var(--geom-accent, #c88a1e)", "Martis 84°"),
        ("arcVEN", 92.0, 647.5, 686.5, "var(--geom-assert, #16a34a)", "Veneris 92°"),
    ]
    # Inner bounding arc of the Arcus prosthaphaereseon label band
    svg.add_arc_ccw(cx, cy, 632.5, 44.0, 136.0, stroke_width=1.8)
    svg.add_arc_ccw(cx, cy, 613.0, 44.0, 136.0, stroke_width=1.5)

    for ref, tot_deg, r_arc, ray_len, color, _label_txt in arcs:
        half = tot_deg / 2.0
        a_r = 90.0 - half
        a_l = 90.0 + half
        end_r = ray_len
        p_l = (cx + end_r * math.cos(math.radians(a_l)), cy - end_r * math.sin(math.radians(a_l)))
        p_r = (cx + end_r * math.cos(math.radians(a_r)), cy - end_r * math.sin(math.radians(a_r)))
        svg.add_segment((cx, cy), p_l, data_ref=f"{ref}_ray", stroke=color, stroke_width=1.5, opacity=0.88)
        svg.add_segment((cx, cy), p_r, data_ref=f"{ref}_ray", stroke=color, stroke_width=1.5, opacity=0.88)
        svg.add_arc_ccw(cx, cy, r_arc, a_r, a_l, data_ref=ref, stroke=color, stroke_width=2.3, highlight_overlay=True)
        # Sector wedge for hover highlight
        arc_l = (cx + r_arc * math.cos(math.radians(a_l)), cy - r_arc * math.sin(math.radians(a_l)))
        arc_m = (cx, cy - r_arc)
        arc_r = (cx + r_arc * math.cos(math.radians(a_r)), cy - r_arc * math.sin(math.radians(a_r)))
        svg.add_wedge([(cx, cy), arc_l, arc_m, arc_r], data_ref=ref)

    # Key points
    svg.add_point(cx, cy, data_ref="Terra", r=5.0, fill="var(--geom-assert, #16a34a)")
    svg.add_point(cx, cy - d_sat, data_ref="l", r=3.2)
    svg.add_point(cx - r_sat_ep, cy - d_sat, data_ref="n", r=3.0)
    svg.add_point(cx + r_sat_ep, cy - d_sat, data_ref="p", r=3.0)
    svg.add_point(cx, cy - d_sat - r_sat_ep, data_ref="b", r=3.0)
    svg.add_point(cx, cy - d_sat + r_sat_ep, data_ref="a", r=3.0)
    svg.add_point(cx, cy - d_jup, data_ref="i", r=3.2)
    svg.add_point(cx, cy - d_mar, data_ref="g", r=3.2)
    svg.add_point(cx, cy - d_mar - r_mar_ep, data_ref="gamma", r=3.0)
    svg.add_point(cx, cy - d_mar + r_mar_ep, data_ref="delta", r=3.0)

    # Authentic 1596 plate inscriptions & planetary glyphs
    svg.add_label(cx, cy - 1550.0, "FIXARUM STELLARUM SPHAERA", data_ref="cFIXAE", font_size=15.0)
    for deg_s in (68, 74, 80, 86, 92, 98, 104, 110, 116):
        sx = cx + 1550.0 * math.cos(math.radians(deg_s))
        sy = cy - 1550.0 * math.sin(math.radians(deg_s))
        svg.add_label(sx, sy, "★", font_size=13.0, is_glyph=True)

    svg.add_label(cx, cy - d_sat - r_sat_ep + 18, "b", data_ref="b", font_size=16.0)
    svg.add_label(cx - r_sat_ep - 16, cy - d_sat, "n", data_ref="n", font_size=16.0)
    svg.add_label(cx + r_sat_ep + 16, cy - d_sat, "p", data_ref="p", font_size=16.0)
    svg.add_label(cx, cy - d_sat - 16, "l", data_ref="l", font_size=16.0)
    svg.add_label(cx, cy - d_sat + 20, "SATURNUS", data_ref="cSAT_ep", font_size=14.0)
    svg.add_label(cx, cy - d_sat + r_sat_ep - 18, "a", data_ref="a", font_size=16.0)

    svg.add_label(cx, cy - d_jup - 16, "i", data_ref="i", font_size=16.0)
    svg.add_label(cx, cy - d_jup + 20, "IUPITER", data_ref="cJUP_ep", font_size=14.0)

    svg.add_label(cx, cy - d_mar - r_mar_ep + 20, "γ", data_ref="gamma", font_size=16.0)
    svg.add_label(cx, cy - d_mar - 16, "g", data_ref="g", font_size=16.0)
    svg.add_label(cx, cy - d_mar + 20, "MARS", data_ref="cMAR_ep", font_size=14.0)
    svg.add_label(cx, cy - d_mar + r_mar_ep - 20, "δ", data_ref="delta", font_size=16.0)

    svg.add_label(cx, cy - 622.0, "Arcus prosthaphaereseon", font_size=14.0)
    svg.add_label(cx, cy - 696.0, "Saturni 12.", data_ref="arcSAT", font_size=13.0)
    svg.add_label(cx + 90.0, cy - 682.0, "Iovis 22.", data_ref="arcJUP", font_size=13.0)
    svg.add_label(cx + 195.0, cy - 645.0, "Mercurii 43.", data_ref="arcMER", font_size=13.0)
    svg.add_label(cx + 310.0, cy - 585.0, "Martis 84.", data_ref="arcMAR", font_size=13.0)
    svg.add_label(cx + 355.0, cy - 525.0, "Veneris 92.", data_ref="arcVEN", font_size=13.0)

    svg.add_label(cx, cy + 16.0, "TERRA", data_ref="Terra", font_size=13.0)
    svg.add_label(cx, cy + 52.0, "MERCURIUS", data_ref="cMER_ep", font_size=13.0)
    svg.add_label(cx, cy + 128.0, "VENUS", data_ref="cVEN_ep", font_size=13.0)
    svg.add_label(cx - 140.0, cy + 145.0, "SOL ☉", data_ref="cSOL_pt", font_size=14.0, is_glyph=True)

    return svg.render()


def build_0059_g1() -> str:
    """Tabella IIII (Cap. XIV, p. 49) — True widths of the 6 Copernican shells & Platonic gaps."""
    # Diagram bbox: [18, 155, 1241, 1272] inside 1259x1800
    w, h = 1241, 1272
    svg = PixelStageBuilder(
        "0059",
        "g1",
        "Tabella IIII (1596, p. 49): True amplitudes of the Copernican planetary shells and polyhedral gaps",
        w,
        h,
    )
    # Sol center G at (620, 643) -> (638, 798) in full crop
    cx, cy = 620.0, 643.0

    # Outer Zodiac ring (12 divisions centered at 90 deg = Gemini, ticks at 15, 45, 75...)
    r_zod_out = 617.0
    r_zod_in = 594.0
    svg.add_circle(cx, cy, r_zod_out, data_ref="cZOD_out", stroke_width=2.8)
    svg.add_circle(cx, cy, r_zod_in, data_ref="cZOD_in", stroke_width=2.4)

    zodiac_ccw = [
        "♓\uFE0E", "♈\uFE0E", "♉\uFE0E", "♊\uFE0E", "♋\uFE0E", "♌\uFE0E",
        "♍\uFE0E", "♎\uFE0E", "♏\uFE0E", "♐\uFE0E", "♑\uFE0E", "♒\uFE0E",
    ]
    for m, glyph in enumerate(zodiac_ccw):
        tick_deg = 15.0 + 30.0 * m
        t_rad = math.radians(tick_deg)
        svg.add_segment(
            (cx + r_zod_in * math.cos(t_rad), cy - r_zod_in * math.sin(t_rad)),
            (cx + r_zod_out * math.cos(t_rad), cy - r_zod_out * math.sin(t_rad)),
            stroke_width=2.0,
        )
        g_rad = math.radians(30.0 * m)
        svg.add_label(
            cx + 0.5 * (r_zod_in + r_zod_out) * math.cos(g_rad),
            cy - 0.5 * (r_zod_in + r_zod_out) * math.sin(g_rad),
            glyph,
            font_size=22.0,
            is_glyph=True,
        )

    # Vertical reference axis through Saturn's apogee/perigee (P top, O bottom)
    svg.add_segment(
        (cx, cy - r_zod_in), (cx, cy + r_zod_in),
        cls="geom-dashed", dashed=True, opacity=0.35, layer="graphics",
    )

    # Saturn System (A): K (outer dashed), H (outer solid), I (inner solid), L (inner dashed)
    r_sat_k = 564.0
    r_sat_h = 532.0
    r_sat_i = 499.0
    r_sat_l = 467.0
    svg.add_circle(cx, cy, r_sat_k, data_ref="cSAT_K", cls="geom-dashed", dashed=True, stroke_width=1.8)
    svg.add_circle(cx, cy, r_sat_h, data_ref="A", stroke_width=2.6)
    svg.add_circle(cx, cy, r_sat_i, data_ref="A", stroke_width=2.6)
    svg.add_circle(cx, cy, r_sat_l, data_ref="cSAT_L", cls="geom-dashed", dashed=True, stroke_width=1.8)

    # Saturn eccentrepicycle arcs around P (top) & O (bottom) + eccentric path Q & equant M
    svg.add_circle(cx, cy - 548.0, 16.5, data_ref="P", stroke_width=1.7)
    svg.add_circle(cx, cy + 560.0, 17.5, data_ref="O", stroke_width=1.7)
    # Saturn's eccentric path through Q and equant through M
    svg.add_circle(cx - 4.0, cy + 12.0, 515.5, data_ref="Q", stroke_width=1.7)
    svg.add_circle(cx + 4.0, cy + 28.0, 515.5, data_ref="M", cls="geom-dashed", dashed=True, stroke_width=1.6)

    # Jupiter System (B): outer, eccentric, inner
    svg.add_circle(cx - 4.0, cy, 311.0, data_ref="B", stroke_width=2.4)
    svg.add_circle(cx + 8.0, cy + 8.0, 296.0, data_ref="B", stroke_width=1.7)
    svg.add_circle(cx - 4.0, cy, 281.0, data_ref="B", stroke_width=2.4)

    # Mars System (C): outer, eccentric, inner
    svg.add_circle(cx, cy, 125.0, data_ref="C", stroke="var(--geom-accent, #c88a1e)", stroke_width=2.2)
    svg.add_circle(cx - 8.0, cy + 6.0, 105.0, data_ref="C", stroke_width=1.5)
    svg.add_circle(cx, cy, 83.0, data_ref="C", stroke="var(--geom-accent, #c88a1e)", stroke_width=2.2)

    # Earth System (D): mean orb + dashed lunar thickness + 2 lunar epicycles (top & right)
    r_ter = 60.0
    svg.add_circle(cx, cy, r_ter + 6.0, data_ref="D", cls="geom-dashed", dashed=True, stroke_width=1.3)
    svg.add_circle(cx, cy, r_ter, data_ref="D", stroke="var(--geom-assert, #16a34a)", stroke_width=2.2)
    svg.add_circle(cx, cy, r_ter - 6.0, data_ref="D", cls="geom-dashed", dashed=True, stroke_width=1.3)
    svg.add_circle(cx, cy - r_ter, 6.0, data_ref="D", stroke_width=1.3)
    svg.add_circle(cx + r_ter, cy, 6.0, data_ref="D", stroke_width=1.3)

    # Venus System (E): twin concentric circles
    svg.add_circle(cx, cy, 40.0, data_ref="E", stroke_width=1.8)
    svg.add_circle(cx, cy, 35.0, data_ref="E", stroke_width=1.8)

    # Mercury System (F): twin concentric circles
    svg.add_circle(cx, cy, 23.0, data_ref="F", stroke_width=1.6)
    svg.add_circle(cx, cy, 14.0, data_ref="F", stroke_width=1.6)

    # Center Sol (G)
    svg.add_point(cx, cy, data_ref="G", r=4.5, fill="var(--geom-accent, #c88a1e)")

    # Authentic planetary shell & interstitial solid labels (A-Z)
    svg.add_label(cx - 170.0, cy + 485.0, "A", data_ref="A", font_size=22.0)
    svg.add_label(cx + 120.0, cy + 505.0, "♄", data_ref="A", font_size=24.0, is_glyph=True)
    svg.add_label(cx - 265.0, cy + 165.0, "B", data_ref="B", font_size=20.0)
    svg.add_label(cx - 190.0, cy + 250.0, "♃", data_ref="B", font_size=22.0, is_glyph=True)
    svg.add_label(cx - 62.0, cy - 68.0, "C", data_ref="C", font_size=18.0)
    svg.add_label(cx - 88.0, cy - 12.0, "♂", data_ref="C", font_size=18.0, is_glyph=True)
    svg.add_label(cx + 15.0, cy - 62.0, "D", data_ref="D", font_size=15.0)
    svg.add_label(cx - 32.0, cy + 32.0, "E", data_ref="E", font_size=14.0)
    svg.add_label(cx - 18.0, cy + 18.0, "F", data_ref="F", font_size=13.0)
    svg.add_label(cx + 12.0, cy + 10.0, "G", data_ref="G", font_size=14.0)

    # Saturn apogee/perigee & equant markers (P, O, Q, H, I, K, L, M)
    svg.add_label(cx, cy - r_sat_h + 16.0, "P", data_ref="P", font_size=16.0)
    svg.add_label(cx, cy + r_sat_h - 16.0, "O", data_ref="O", font_size=16.0)
    svg.add_label(cx - 10.0, cy + 465.0 - 16.0, "L", data_ref="L", font_size=16.0)
    svg.add_label(cx - 10.0, cy + 497.0 - 14.0, "I", data_ref="I", font_size=16.0)
    svg.add_label(cx - 10.0, cy + 529.0 - 14.0, "H", data_ref="H", font_size=16.0)
    svg.add_label(cx + 16.0, cy + 575.0, "K", data_ref="K", font_size=16.0)
    svg.add_label(cx - 385.0, cy + 315.0, "Q", data_ref="Q", font_size=17.0)
    svg.add_label(cx - 340.0, cy + 365.0, "M", data_ref="M", font_size=16.0)

    # Interstitial solid gaps R (Cube), S (Tetrahedron), T (Dodecahedron), V (Icosahedron), X (Octahedron), Z (Infinite)
    svg.add_label(cx + 395.0, cy, "R", data_ref="R", font_size=22.0)
    svg.add_label(cx + 205.0, cy, "S", data_ref="S", font_size=22.0)
    svg.add_label(cx + 70.0, cy, "T", data_ref="T", font_size=17.0)
    svg.add_label(cx + 48.0, cy + 16.0, "V", data_ref="V", font_size=15.0)
    svg.add_label(cx + 28.0, cy - 12.0, "X", data_ref="X", font_size=14.0)
    svg.add_label(cx + 580.0, cy, "Z", data_ref="Z", font_size=18.0)

    return svg.render()


def build_0062_g1() -> str:
    """Tabella V (Cap. XV, p. 51) — Mästlin's twin eccentric centers (AD 140 vs. AD 1525)."""
    # Diagram bbox: [0, 220, 1591, 1095] inside 1591x1800
    w, h = 1591, 1095
    svg = PixelStageBuilder(
        "0062",
        "g1",
        "Tabella V (1596, p. 51): Mästlin's eccentric planetary centers in AD 140 and AD 1525",
        w,
        h,
    )

    def dms(sign_idx: int, deg: float, arcmin: float = 0.0) -> float:
        return sign_idx * 30.0 + deg + arcmin / 60.0

    def pol(r: float, deg: float) -> tuple[float, float]:
        rad = math.radians(deg)
        return (r * math.cos(rad), -r * math.sin(rad))

    # Uniform Euclidean scale per panel (k_pos == k_rad preserves exact 1:3 bisection geometry)
    epochs = [
        {
            "tag": "140",
            "k_pos": 0.0084,
            "k_rad": 0.0084,
            "A": (659.0, 230.0),
            "x_bounds": (18.0, 775.0),
            "y_bounds": (22.0, 1080.0),
            "AB_len": 4170.0,
            "BAL_deg": dms(3, 6, 8),      # 6°8' CAN
            "ABa_deg": dms(9, 6, 8),      # 6°8' CAP (opposite CAN)
            "BGY_deg": dms(7, 23, 0),     # 23° SCO
            "AGZ_deg": dms(7, 23, 40),    # 23°40' SCO
            "BFQ_deg": dms(5, 11, 0),     # 11° VIR
            "AFR_deg": dms(5, 17, 31),    # 17°31' VIR
            "BEO_deg": dms(3, 25, 30),    # 25°30' CAN
            "AEP_deg": dms(4, 4, 27),     # 4°27' LEO
            "BCK_deg": dms(1, 25, 0),     # 25° TAU
            "ACd_deg": dms(9, 4, 39),     # 4°39' CAP
            "BDV_deg": dms(6, 10, 0),     # 10° LIB
            "ADX_deg": dms(6, 29, 42),    # 29°42' LIB
        },
        {
            "tag": "1525",
            "k_pos": 0.0082,
            "k_rad": 0.0082,
            "A": (1390.0, 241.0),
            "x_bounds": (795.0, 1585.0),
            "y_bounds": (22.0, 1080.0),
            "AB_len": 3219.5,
            "BAL_deg": dms(3, 6, 40),     # 6°40' CAN
            "ABa_deg": dms(9, 6, 40),     # 6°40' CAP
            "BGY_deg": dms(8, 27, 42),    # 27°42' SAG
            "AGZ_deg": dms(8, 28, 3),     # 28°3' SAG
            "BFQ_deg": dms(6, 6, 21),     # 6°21' LIB
            "AFR_deg": dms(6, 11, 30),    # 11°30' LIB
            "BEO_deg": dms(4, 27, 0),     # 27° LEO
            "AEP_deg": dms(5, 4, 21),     # 4°21' VIR
            "BCK_deg": dms(2, 15, 44),    # 15°44' GEM
            "ACd_deg": dms(10, 19, 48),   # 19°48' AQU
            "BDV_deg": dms(7, 28, 30),    # 28°30' SCO
            "ADX_deg": dms(8, 13, 40),    # 13°40' SAG
        },
    ]

    def clip_ray(
        ox: float,
        oy: float,
        deg: float,
        xmin: float,
        xmax: float,
        ymin: float,
        ymax: float,
    ) -> tuple[float, float]:
        rad = math.radians(deg)
        dx, dy = math.cos(rad), -math.sin(rad)
        ts: list[float] = []
        if abs(dx) > 1e-6:
            ts.extend([(xmin - ox) / dx, (xmax - ox) / dx])
        if abs(dy) > 1e-6:
            ts.extend([(ymin - oy) / dy, (ymax - oy) / dy])
        pos_t = min(t for t in ts if t > 1.0)
        return (ox + pos_t * dx, oy + pos_t * dy)

    for ep in epochs:
        tag = ep["tag"]
        k_pos = float(ep["k_pos"])
        k_rad = float(ep["k_rad"])
        ax, ay = ep["A"]
        xmin, xmax = ep["x_bounds"]
        ymin, ymax = ep["y_bounds"]

        # B (Earth Orbis Magnus center) relative to A
        b_dx, b_dy = pol(ep["AB_len"] * k_pos, ep["ABa_deg"])
        bx, by = ax + b_dx, ay + b_dy

        # Reference crosshairs: Solar I-A-S / M-A-γ and Terrestrial H-B-T / N-B-β
        svg.add_segment((xmin, ay), (xmax, ay), data_ref=f"IAS_{tag}", stroke_width=1.6, opacity=0.8)
        svg.add_segment((ax, ymin), (ax, ymax), data_ref=f"MAg_{tag}", stroke_width=1.6, opacity=0.8)
        svg.add_segment((xmin, by), (xmax, by), data_ref=f"HBT_{tag}", stroke_width=1.6, opacity=0.8)
        svg.add_segment((bx, ymin), (bx, ymax), data_ref=f"NBb_{tag}", stroke_width=1.6, opacity=0.8)

        # Reference margin labels I, S, M, γ, H, T, N, β
        svg.add_label(xmax - 8.0, ay - 12.0, "I", font_size=14.0)
        svg.add_label(xmin + 8.0, ay - 12.0, "S", font_size=14.0)
        svg.add_label(ax - 12.0, ymin + 10.0, "M", font_size=14.0)
        svg.add_label(ax - 12.0, ymax - 10.0, "γ", font_size=14.0)
        svg.add_label(xmax - 8.0, by + 12.0, "H", font_size=14.0)
        svg.add_label(xmin + 8.0, by + 12.0, "T", font_size=14.0)
        svg.add_label(bx + 12.0, ymin + 10.0, "N", font_size=14.0)
        svg.add_label(bx + 12.0, ymax - 10.0, "β", font_size=14.0)

        # Small eccentricity circles: Earth (B), Venus (C), Mercury (D), Mars (E), Jupiter (F), Saturn (G)
        # B small circle between minimum (3219.5) and maximum (4170) eccentricity
        r_b = 0.5 * (4170.0 - 3219.5) * k_rad
        bc_dx, bc_dy = pol(0.5 * (4170.0 + 3219.5) * k_pos, ep["ABa_deg"])
        svg.add_circle(
            ax + bc_dx, ay + bc_dy, max(6.0, r_b), data_ref=f"B_{tag}",
            stroke="var(--geom-assert, #16a34a)", stroke_width=1.8,
        )

        # Planet vectors from B using Mästlin's expressed radial lengths & longitudes
        planets = [
            ("G", 78225.0, 26075.0, ep["BGY_deg"], ep["AGZ_deg"], "Y", "Z", "♄", "var(--geom-accent, #c88a1e)"),
            ("F", 36000.0, 12000.0, ep["BFQ_deg"], ep["AFR_deg"], "Q", "R", "♃", None),
            ("E", 22807.5, 7602.5,  ep["BEO_deg"], ep["AEP_deg"], "O", "P", "♂", "var(--geom-accent, #c88a1e)"),
            ("D", 7345.5,  2114.5,  ep["BDV_deg"], ep["ADX_deg"], "V", "X", "☿", None),
            ("C", 3120.0,  1040.0,  ep["BCK_deg"], ep["ACd_deg"], "K", "δ", "♀", None),
        ]

        # Earth apogee/aphelion rays B-A-L and A-B-α
        p_l = clip_ray(bx, by, ep["BAL_deg"], xmin, xmax, ymin, ymax)
        p_al = clip_ray(ax, ay, ep["ABa_deg"], xmin, xmax, ymin, ymax)
        svg.add_segment((bx, by), p_l, data_ref=f"/ B L /_{tag}", stroke_width=1.4)
        svg.add_segment((ax, ay), p_al, data_ref=f"/ A alpha /_{tag}", stroke_width=1.4)
        svg.add_label(p_l[0] - 10.0, p_l[1] + 12.0, "L", font_size=14.0)
        svg.add_label(p_al[0] - 10.0, p_al[1] - 12.0, "α", font_size=14.0)

        for p_let, b_dist, r_cir, deg_b, deg_a, end_b, end_a, glyph, stroke_c in planets:
            pdx, pdy = pol(b_dist * k_pos, deg_b)
            px, py = bx + pdx, by + pdy
            svg.add_circle(px, py, r_cir * k_rad, data_ref=f"{p_let}_{tag}", stroke=stroke_c, stroke_width=2.1)
            # Apogee ray from B through planet center to margin letter
            ray_b_end = clip_ray(bx, by, deg_b, xmin, xmax, ymin, ymax)
            svg.add_segment((bx, by), ray_b_end, data_ref=f"/ B {end_b} /_{tag}", stroke_width=1.35, opacity=0.85)
            svg.add_label(ray_b_end[0], ray_b_end[1], end_b, font_size=14.0)
            # Aphelion ray from A through planet center to margin letter
            ray_a_end = clip_ray(ax, ay, deg_a, xmin, xmax, ymin, ymax)
            svg.add_segment((ax, ay), ray_a_end, data_ref=f"/ A {end_a} /_{tag}", stroke_width=1.35, opacity=0.85)
            svg.add_label(ray_a_end[0], ray_a_end[1], end_a, font_size=14.0)
            svg.add_point(px, py, data_ref=f"{p_let}_{tag}", r=3.2)
            svg.add_label(px - 14.0, py - 12.0, p_let, data_ref=f"{p_let}_{tag}", font_size=15.0)
            svg.add_label(px + 14.0, py - 12.0, glyph, data_ref=f"{p_let}_{tag}", font_size=17.0, is_glyph=True)

        svg.add_point(ax, ay, data_ref=f"A_{tag}", r=4.2, fill="var(--geom-accent, #c88a1e)")
        svg.add_point(bx, by, data_ref=f"B_{tag}", r=3.5, fill="var(--geom-assert, #16a34a)")
        svg.add_label(ax - 12.0, ay - 12.0, "A", data_ref=f"A_{tag}", font_size=15.0)
        svg.add_label(bx - 12.0, by + 12.0, "B", data_ref=f"B_{tag}", font_size=15.0)

    return svg.render()


SVG_BUILDERS = {
    ("0016", "g1"): build_0016_g1,
    ("0026", "g1"): build_0026_g1,
    ("0027", "g1"): build_0027_g1,
    ("0052", "g1"): build_0052_g1,
    ("0059", "g1"): build_0059_g1,
    ("0062", "g1"): build_0062_g1,
}


def generate_mysterium_batch1() -> list[str]:
    """Write calibrated Batch 1 ``.euclid-graphic`` SVGs into ``resources/mysterium_cosmographicum/folios/``."""
    written: list[str] = []
    for (fid, gid), builder in sorted(SVG_BUILDERS.items()):
        out_path = MYSTERIUM_FOLIOS / f"{fid}.{gid}.svg"
        out_path.write_text(builder(), encoding="utf-8")
        written.append(out_path.name)
    return written


if __name__ == "__main__":
    files = generate_mysterium_batch1()
    print(f"Generated {len(files)} Mysterium Cosmographicum SVGs: {', '.join(files)}")

