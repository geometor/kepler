"""Exact symbolic constructions and calibrated ``.euclid-graphic`` SVGs for *Harmonices Mundi* Book I.

Generates archival 1619 woodcut crops (``<NNNN>.g<k>.png``), canonical folio manifests
(``<NNNN>.json``, ``publish_png: false``), and calibrated 5-layer ``.euclid-graphic``
SVG diagrams (``<NNNN>.g<k>.svg``) built strictly from exact ``SymPy`` algebraic
coordinates in ``resources/harmonices_mundi/folios/`` following GEOMETOR ``STANDARDS.md``.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from html import escape
from pathlib import Path
from typing import Any

import sympy as sp
from PIL import Image

SQRT2: sp.Expr = sp.sqrt(2)
SQRT3: sp.Expr = sp.sqrt(3)
SQRT5: sp.Expr = sp.sqrt(5)


@dataclass(frozen=True)
class FolioCropSpec:
    """Metadata and bounding box for a single 1619 archival diagram crop."""

    folio_id: str
    graphic_id: str
    section: str
    unit: str
    bbox: tuple[int, int, int, int]
    caption: str
    svg_file: str


FOLIO_CROPS: tuple[FolioCropSpec, ...] = (
    FolioCropSpec(
        "0024", "g1", "liber_i_def_01", "def_01", (1348, 2036, 384, 380),
        "Archival scan (Linz 1619, Lib. I, p. 6, fol. 0024): Regular square QPRO inscribed in circle.",
        "0024.g1.svg",
    ),
    FolioCropSpec(
        "0025", "g1", "liber_i_def_02", "def_02", (740, 280, 796, 420),
        "Archival scan (Linz 1619, Lib. I, p. 7, fol. 0025): Regular pentagon ABCDE and augmented pentagram FGHIK.",
        "0025.g1.svg",
    ),
    FolioCropSpec(
        "0025", "g2", "liber_i_def_03", "def_03", (872, 948, 668, 256),
        "Archival scan (Linz 1619, Lib. I, p. 7, fol. 0025): Semi-regular equilateral rhombi NMPO and GEKD.",
        "0025.g2.svg",
    ),
    FolioCropSpec(
        "0025", "g3", "liber_i_def_05", "def_05", (1132, 2368, 428, 408),
        "Archival scan (Linz 1619, Lib. I, p. 7, fol. 0025): Regular pentagon ABCDE resolved into elementary triangles DAE, DAC, CAB.",
        "0025.g3.svg",
    ),
    FolioCropSpec(
        "0026", "g1", "liber_i_def_06", "def_06", (348, 604, 380, 376),
        "Archival scan (Linz 1619, Lib. I, p. 8, fol. 0026): Inscription of pentagon DE from semidiameter LD.",
        "0026.g1.svg",
    ),
    FolioCropSpec(
        "0032", "g1", "liber_i_prop_24", "prop_24", (280, 804, 396, 404),
        "Archival scan (Linz 1619, Lib. I, p. 14, fol. 0032): Subdivided square of fifth-degree Binomial/Apotome lines.",
        "0032.g1.svg",
    ),
    FolioCropSpec(
        "0034", "g1", "liber_i_prop_27", "prop_27", (300, 2392, 588, 332),
        "Archival scan (Linz 1619, Lib. I, p. 16, fol. 0034): Ptolemy's semicircle construction for golden section of GA.",
        "0034.g1.svg",
    ),
    FolioCropSpec(
        "0040", "g1", "liber_i_prop_35", "prop_35", (316, 1568, 388, 380),
        "Archival scan (Linz 1619, Lib. I, p. 22, fol. 0040): Inscribed tetragon OQPR and semicircle OQP.",
        "0040.g1.svg",
    ),
    FolioCropSpec(
        "0041", "g1", "liber_i_prop_36", "prop_36", (1036, 564, 484, 476),
        "Archival scan (Linz 1619, Lib. I, p. 23, fol. 0041): Inscribed regular octagon VQTOXRSP and octagram star VOSQXPTRV.",
        "0041.g1.svg",
    ),
    FolioCropSpec(
        "0042", "g1", "liber_i_prop_37", "prop_37", (304, 1192, 492, 476),
        "Archival scan (Linz 1619, Lib. I, p. 24, fol. 0042): Octagon and bisection foundation for the regular 16-gon.",
        "0042.g1.svg",
    ),
    FolioCropSpec(
        "0043", "g1", "liber_i_prop_38", "prop_38", (1068, 376, 448, 484),
        "Archival scan (Linz 1619, Lib. I, p. 25, fol. 0043): Inscribed hexagon BHCGDF and equilateral triangle BCD.",
        "0043.g1.svg",
    ),
    FolioCropSpec(
        "0044", "g1", "liber_i_prop_39", "prop_39", (368, 596, 604, 620),
        "Archival scan (Linz 1619, Lib. I, p. 26, fol. 0044): Regular dodecagon BMHLCKGQDPFN and dodecagram star BKFLDMGNCPHQB.",
        "0044.g1.svg",
    ),
    FolioCropSpec(
        "0045", "g1", "liber_i_prop_40", "prop_40", (1000, 1400, 568, 568),
        "Archival scan (Linz 1619, Lib. I, p. 27, fol. 0045): Regular 24-gon and 24-pointed star {24/11}.",
        "0045.g1.svg",
    ),
    FolioCropSpec(
        "0046", "g1", "liber_i_prop_41", "prop_41", (320, 304, 568, 560),
        "Archival scan (Linz 1619, Lib. I, p. 28, fol. 0046): Regular decagon BCDEFGHIKL and decagram star BEHLDGKCFIB.",
        "0046.g1.svg",
    ),
    FolioCropSpec(
        "0046", "g2", "liber_i_prop_41", "prop_41", (316, 960, 596, 344),
        "Archival scan (Linz 1619, Lib. I, p. 28, fol. 0046): Semicircle golden-section diagram PGX.",
        "0046.g2.svg",
    ),
    FolioCropSpec(
        "0047", "g1", "liber_i_prop_42", "prop_42", (1084, 1712, 512, 528),
        "Archival scan (Linz 1619, Lib. I, p. 29, fol. 0047): Pentagon BDFHK, star BFKDHB, and decagonal chords.",
        "0047.g1.svg",
    ),
    FolioCropSpec(
        "0048", "g1", "liber_i_prop_43", "prop_43", (288, 2272, 568, 560),
        "Archival scan (Linz 1619, Lib. I, p. 30, fol. 0048): Decagon and decagram for polygonal area comparison.",
        "0048.g1.svg",
    ),
    FolioCropSpec(
        "0049", "g1", "liber_i_prop_44", "prop_44", (1044, 1812, 516, 508),
        "Archival scan (Linz 1619, Lib. I, p. 31, fol. 0049): Euclid IV.16 15-gon from equilateral triangle BCD and pentagon BIFHK.",
        "0049.g1.svg",
    ),
    FolioCropSpec(
        "0055", "g1", "liber_i_prop_45", "prop_45", (972, 332, 596, 344),
        "Archival scan (Linz 1619, Lib. I, p. 37, fol. 0055): Semicircle construction contrasted with Jost Bürgi's coss.",
        "0055.g1.svg",
    ),
    FolioCropSpec(
        "0057", "g1", "liber_i_prop_45", "prop_45", (1088, 916, 448, 452),
        "Archival scan (Linz 1619, Lib. I, p. 39, fol. 0057): Albrecht Dürer's approximate heptagon chord AC = AB.",
        "0057.g1.svg",
    ),
    FolioCropSpec(
        "0057", "g2", "liber_i_prop_45", "prop_45", (1084, 2276, 472, 500),
        "Archival scan (Linz 1619, Lib. I, p. 39, fol. 0057): Refuted mechanical hendecagon construction GH.",
        "0057.g2.svg",
    ),
    FolioCropSpec(
        "0063", "g1", "liber_i_prop_47", "prop_47", (1064, 528, 468, 512),
        "Archival scan (Linz 1619, Lib. I, p. 45, fol. 0063): Giordano Bruno's refuted nonagon from hexagon ABCDEF.",
        "0063.g1.svg",
    ),
)


_STYLE_BLOCK = """  <style>
    :root {
      --geom-fg: #1c1917;
      --geom-bg: transparent;
      --geom-secondary: #57534e;
      --geom-point-stroke: #ffffff;
      --geom-poly-fill: rgba(180, 120, 40, 0.07);
      --geom-accent: #9a6e1c;
      --geom-assert: #15803d;
    }
    @media (prefers-color-scheme: dark) {
      :root {
        --geom-fg: #e6e2da;
        --geom-bg: transparent;
        --geom-secondary: #a8a29e;
        --geom-point-stroke: #18181b;
        --geom-poly-fill: rgba(232, 184, 90, 0.10);
        --geom-accent: #e8b85a;
        --geom-assert: #5ec27e;
      }
    }
    .euclid-graphic {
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
    .geom-polygon {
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


def _exact_pt(x: sp.Expr | int, y: sp.Expr | int) -> tuple[sp.Expr, sp.Expr]:
    return (sp.sympify(x), sp.sympify(y))


def _regular_ngon_pts(
    n: int,
    *,
    cx: sp.Expr | int = 0,
    cy: sp.Expr | int = 0,
    radius: sp.Expr | int = 1,
    start_deg: sp.Rational | int = 90,
    step_deg_sign: int = 1,
) -> list[tuple[sp.Expr, sp.Expr]]:
    """Return exact symbolic vertices of an n-gon in Cartesian coordinates (y up)."""
    pts: list[tuple[sp.Expr, sp.Expr]] = []
    cx_e, cy_e, r_e = sp.sympify(cx), sp.sympify(cy), sp.sympify(radius)
    for k in range(n):
        ang = sp.rad(start_deg + step_deg_sign * sp.Rational(360 * k, n))
        pts.append((cx_e + r_e * sp.cos(ang), cy_e + r_e * sp.sin(ang)))
    return pts


def _intersect_lines_sym(
    p1: tuple[sp.Expr, sp.Expr],
    p2: tuple[sp.Expr, sp.Expr],
    p3: tuple[sp.Expr, sp.Expr],
    p4: tuple[sp.Expr, sp.Expr],
) -> tuple[sp.Expr, sp.Expr]:
    """Exact Cramer intersection of two symbolic 2D lines."""
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    x4, y4 = p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    c1 = x1 * y2 - y1 * x2
    c2 = x3 * y4 - y3 * x4
    ix = (c1 * (x3 - x4) - (x1 - x2) * c2) / den
    iy = (c1 * (y3 - y4) - (y1 - y2) * c2) / den
    return (ix, iy)


class _SvgBuilder:
    """5-layer ``.euclid-graphic`` SVG builder projecting exact SymPy coordinates."""

    def __init__(
        self,
        folio: str,
        graphic: str,
        aria_label: str,
        pts: dict[str, tuple[sp.Expr, sp.Expr]],
        *,
        width: int = 400,
        height: int = 380,
        pad: float = 42.0,
        display_labels: dict[str, str] | None = None,
        label_offsets: dict[str, tuple[float, float]] | None = None,
        hidden_labels: set[str] | None = None,
        hidden_points: set[str] | None = None,
    ) -> None:
        self.folio = folio
        self.graphic = graphic
        self.aria_label = aria_label
        self.pts_sym = pts
        self.display_labels = display_labels or {}
        self.label_offsets = label_offsets or {}
        self.hidden_labels = hidden_labels or set()
        self.hidden_points = hidden_points or set()

        # Numeric projection strictly for viewport mapping & SVG pixel emission
        num_pts = {k: (float(sp.N(x)), float(sp.N(y))) for k, (x, y) in pts.items()}
        xs = [xy[0] for xy in num_pts.values()] or [0.0, 1.0]
        ys = [xy[1] for xy in num_pts.values()] or [0.0, 1.0]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        span_x = max(max_x - min_x, 1e-6)
        span_y = max(max_y - min_y, 1e-6)
        scale = min((width - 2 * pad) / span_x, (height - 2 * pad) / span_y)
        cx_w = (min_x + max_x) / 2.0
        cy_w = (min_y + max_y) / 2.0

        self.scale = scale
        self.width = width
        self.height = height
        self.px: dict[str, tuple[float, float]] = {
            k: (
                width / 2.0 + (vx - cx_w) * scale,
                height / 2.0 - (vy - cy_w) * scale,
            )
            for k, (vx, vy) in num_pts.items()
        }
        self._centroid = (
            sum(p[0] for p in self.px.values()) / max(len(self.px), 1),
            sum(p[1] for p in self.px.values()) / max(len(self.px), 1),
        )

        self.graphics_layer: list[str] = []
        self.highlights_layer: list[str] = []
        self.elements_layer: list[str] = []

    def add_polygon(
        self,
        vertices: list[str],
        *,
        data_ref: str = "",
        fill: str = "none",
        stroke: str = "none",
    ) -> None:
        pts_str = " ".join(f"{self.px[v][0]:.2f},{self.px[v][1]:.2f}" for v in vertices)
        ref = data_ref or f"< {' '.join(vertices)} >"
        self.graphics_layer.append(
            f'    <polygon class="geom-polygon" points="{pts_str}" fill="{fill}" stroke="{stroke}" data-ref="{escape(ref)}"/>'
        )

    def add_segment(
        self,
        a: str,
        b: str,
        *,
        cls: str = "geom-line",
        data_ref: str = "",
        aliases: list[str] | None = None,
        stroke: str | None = None,
        stroke_width: float = 1.85,
        dashed: bool = False,
        opacity: float | None = None,
    ) -> None:
        x1, y1 = self.px[a]
        x2, y2 = self.px[b]
        mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
        ref = data_ref or f"/ {a} {b} /"
        alias_attr = f' data-aliases="{escape(" ".join(aliases))}"' if aliases else ""
        stroke_attr = f' stroke="{stroke}"' if stroke else ""
        dash_attr = ' stroke-dasharray="5 4"' if dashed else ""
        op_attr = f' opacity="{opacity:.2f}"' if opacity is not None else ""
        self.elements_layer.append(
            f'    <path class="{cls}" d="M {x1:.2f} {y1:.2f} L {mx:.2f} {my:.2f} L {x2:.2f} {y2:.2f}"'
            f' fill="none" data-ref="{escape(ref)}"{alias_attr}{stroke_attr} stroke-width="{stroke_width:.2f}"{dash_attr}{op_attr}/>'
        )

    def add_circle(
        self,
        center: str,
        radius_pt: str,
        *,
        data_ref: str = "",
        aliases: list[str] | None = None,
        cls: str = "geom-circle",
        stroke: str | None = None,
        stroke_width: float = 1.8,
        dashed: bool = False,
    ) -> None:
        cx, cy = self.px[center]
        rx, ry = self.px[radius_pt]
        r = math.hypot(rx - cx, ry - cy)
        ref = data_ref or f"( {center} {radius_pt} )"
        alias_attr = f' data-aliases="{escape(" ".join(aliases))}"' if aliases else ""
        stroke_attr = f' stroke="{stroke}"' if stroke else ""
        is_dashed = dashed or ("geom-dashed" in cls)
        dash_attr = ' stroke-dasharray="5 4"' if is_dashed else ""
        self.elements_layer.append(
            f'    <circle class="{cls}" cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"'
            f' fill="none" data-ref="{escape(ref)}"{alias_attr}{stroke_attr} stroke-width="{stroke_width:.2f}"{dash_attr}/>'
        )

    def add_semicircle(
        self,
        center: str,
        left_pt: str,
        right_pt: str,
        *,
        data_ref: str = "",
        aliases: list[str] | None = None,
        stroke_width: float = 1.85,
    ) -> None:
        cx, cy = self.px[center]
        x1, y1 = self.px[left_pt]
        x2, y2 = self.px[right_pt]
        r = math.hypot(x1 - cx, y1 - cy)
        ref = data_ref or f"( {center} {left_pt} )"
        alias_attr = f' data-aliases="{escape(" ".join(aliases))}"' if aliases else ""
        # Semicircle arching upward (`sweep=1` in SVG y-down going left -> right)
        mx, my = cx, cy - r
        self.elements_layer.append(
            f'    <path class="geom-circle geom-arc" d="M {x1:.2f} {y1:.2f} A {r:.2f} {r:.2f} 0 0 1 {mx:.2f} {my:.2f}'
            f' A {r:.2f} {r:.2f} 0 0 1 {x2:.2f} {y2:.2f}"'
            f' fill="none" data-ref="{escape(ref)}"{alias_attr} stroke-width="{stroke_width:.2f}"/>'
        )

    def add_arc_center(
        self,
        center: str,
        radius_sym: sp.Expr,
        start_deg: float,
        end_deg: float,
        *,
        cls: str = "geom-arc",
        data_ref: str = "",
        stroke: str | None = None,
        stroke_width: float = 1.6,
        dashed: bool = False,
    ) -> None:
        """Emit a 2-segment circular arc centered at ``center`` (math CCW degrees)."""
        cx, cy = self.px[center]
        r = float(sp.N(radius_sym)) * self.scale
        mid_deg = 0.5 * (start_deg + end_deg)
        p1 = (cx + r * math.cos(math.radians(start_deg)), cy - r * math.sin(math.radians(start_deg)))
        pm = (cx + r * math.cos(math.radians(mid_deg)), cy - r * math.sin(math.radians(mid_deg)))
        p2 = (cx + r * math.cos(math.radians(end_deg)), cy - r * math.sin(math.radians(end_deg)))
        sweep = 0 if end_deg >= start_deg else 1
        ref_attr = f' data-ref="{escape(data_ref)}"' if data_ref else ""
        stroke_attr = f' stroke="{stroke}"' if stroke else ""
        dash_attr = ' stroke-dasharray="5 4"' if dashed else ""
        self.elements_layer.append(
            f'    <path class="{cls}" d="M {p1[0]:.2f} {p1[1]:.2f} A {r:.2f} {r:.2f} 0 0 {sweep} {pm[0]:.2f} {pm[1]:.2f}'
            f' A {r:.2f} {r:.2f} 0 0 {sweep} {p2[0]:.2f} {p2[1]:.2f}"'
            f' fill="none"{ref_attr}{stroke_attr} stroke-width="{stroke_width:.2f}"{dash_attr}/>'
        )

    def render(self) -> str:
        pts_lines: list[str] = []
        lbl_lines: list[str] = []
        for pid, (x, y) in self.px.items():
            if pid not in self.hidden_points:
                pts_lines.append(f'    <circle class="geom-point" cx="{x:.2f}" cy="{y:.2f}" r="3.00" data-ref="{escape(pid)}"/>')
            if pid not in self.hidden_labels:
                if pid in self.label_offsets:
                    dx, dy = self.label_offsets[pid]
                else:
                    vx, vy = x - self._centroid[0], y - self._centroid[1]
                    norm = math.hypot(vx, vy)
                    if norm < 1e-3:
                        dx, dy = (10.0, -10.0)
                    else:
                        dx, dy = (16.0 * vx / norm, 16.0 * vy / norm)
                disp = self.display_labels.get(pid, pid)
                lbl_lines.append(
                    f'    <text class="geom-label" x="{x + dx:.2f}" y="{y + dy:.2f}"'
                    f' text-anchor="middle" dominant-baseline="central"'
                    f' style="font-size: 13.5px; font-style: normal; font-weight: 700;" data-ref="{escape(pid)}">{escape(disp)}</text>'
                )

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
                *self.graphics_layer,
                "  </g>",
                '  <g data-layer="highlights" id="highlights" style="pointer-events: none;">',
                *self.highlights_layer,
                "  </g>",
                '  <g data-layer="elements" id="elements">',
                *self.elements_layer,
                "  </g>",
                '  <g data-layer="points" id="points">',
                *pts_lines,
                "  </g>",
                '  <g data-layer="labels" id="labels">',
                *lbl_lines,
                "  </g>",
                "</svg>",
                "",
            ]
        )


def _build_square_qpro(folio: str, *, with_diagonal: bool) -> str:
    s = SQRT2 / 2
    pts = {
        "L": _exact_pt(0, 0),
        "Q": _exact_pt(-s, s),
        "P": _exact_pt(s, s),
        "R": _exact_pt(s, -s),
        "O": _exact_pt(-s, -s),
        "M": _exact_pt(-s, 0),
        "N": _exact_pt(s, 0),
        "N0": _exact_pt(0, 1),
        "S0": _exact_pt(0, -1),
        "W0": _exact_pt(-1, 0),
        "E0": _exact_pt(1, 0),
    }
    svg = _SvgBuilder(
        folio, "g1", f"Harmonices Mundi folio {folio}: Inscribed Tetragon OQPR", pts,
        width=384 if folio == "0024" else 388, height=380, pad=18.0,
        hidden_labels={"N0", "S0", "W0", "E0"},
        hidden_points={"N0", "S0", "W0", "E0"},
        label_offsets={"L": (0, -16), "M": (16, 0), "N": (-16, 0), "Q": (18, 18), "P": (-18, 18), "R": (-18, -18), "O": (18, -18)},
    )
    svg.add_polygon(["O", "Q", "P", "R"], data_ref="< O Q P R >")
    svg.add_circle("L", "Q", aliases=["( Q P R O )", "( O Q P )"])
    for a, b in (("Q", "P"), ("P", "R"), ("R", "O"), ("O", "Q")):
        svg.add_segment(a, b)
    if with_diagonal:
        svg.add_segment("O", "P", cls="geom-dashed", data_ref="/ O P /", stroke="var(--geom-accent, #d97706)", dashed=True)
    return svg.render()


def _build_ptolemy_semicircle(folio: str, graphic: str) -> str:
    # GA = 2, AM = 1 => MG = sqrt(5); M = (1, 0), P = (1 - sqrt(5), 0), X = (1 + sqrt(5), 0)
    h = SQRT5 - 1  # = 2 / phi
    pts = {
        "A": _exact_pt(0, 0),
        "G": _exact_pt(0, 2),
        "M": _exact_pt(1, 0),
        "P": _exact_pt(1 - SQRT5, 0),
        "X": _exact_pt(1 + SQRT5, 0),
        "O": _exact_pt(0, h),
        "Q": _exact_pt(1 - SQRT5, h),
        "T": _exact_pt(2, 2),
        "K": _exact_pt(2, h),
        "Y": _intersect_lines_sym(_exact_pt(0, 2), _exact_pt(1 - SQRT5, 0), _exact_pt(-3, h), _exact_pt(3, h)),
        "U": _intersect_lines_sym(_exact_pt(0, 2), _exact_pt(1 + SQRT5, 0), _exact_pt(-3, h), _exact_pt(3, h)),
    }
    svg = _SvgBuilder(
        folio, graphic, f"Harmonices Mundi folio {folio}: Ptolemy semicircle construction PGX", pts,
        width=588 if folio == "0034" else 596, height=332 if folio == "0034" else 344, pad=22.0,
        hidden_labels={"Q", "K"}, hidden_points={"Q", "K"},
        label_offsets={
            "P": (16, -12), "A": (12, -12), "M": (12, -12), "X": (-16, -12),
            "G": (0, -14), "T": (10, -13), "O": (12, 13), "Y": (-10, 12), "U": (10, 14),
        },
    )
    svg.add_polygon(["P", "A", "O", "Q"], data_ref="< P O >")
    svg.add_polygon(["O", "G", "T", "K"], data_ref="< O T >")
    svg.add_semicircle("M", "P", "X", aliases=["( P G X )"])
    svg.add_segment("P", "X", data_ref="/ P X /")
    svg.add_segment("P", "A", data_ref="/ P A /")
    svg.add_segment("A", "X", data_ref="/ A X /")
    svg.add_segment("A", "M", data_ref="/ A M /")
    svg.add_segment("M", "X", data_ref="/ M X /")
    svg.add_segment("M", "P", data_ref="/ M P /")
    svg.add_segment("G", "A", data_ref="/ G A /")
    svg.add_segment("O", "A", data_ref="/ O A /", stroke="var(--geom-accent, #d97706)", stroke_width=2.1)
    svg.add_segment("G", "O", data_ref="/ G O /")
    svg.add_segment("G", "M", cls="geom-dashed", data_ref="/ G M /", stroke="var(--geom-secondary, #57534e)", dashed=True)
    svg.add_segment("G", "P", data_ref="/ G P /", stroke_width=1.4)
    svg.add_segment("G", "X", data_ref="/ G X /", stroke_width=1.4)
    svg.add_segment("P", "Q", stroke_width=1.5)
    svg.add_segment("Q", "K", stroke_width=1.5)
    svg.add_segment("G", "T", data_ref="/ G T /", stroke_width=1.5)
    svg.add_segment("T", "K", stroke_width=1.5)
    return svg.render()


def _build_0025_g1() -> str:
    c1 = sp.Rational(-135, 100)
    c2 = sp.Rational(135, 100)
    pent = _regular_ngon_pts(5, cx=c1, cy=0, radius=1, start_deg=90, step_deg_sign=-1)
    star_outer = _regular_ngon_pts(5, cx=c2, cy=0, radius=1, start_deg=90, step_deg_sign=-1)
    # Outer labels F, G, H, I, K matching Prop Def II (`FGHIK`): K top, I right, H low-R, G low-L, F up-L
    # Compute exact inner intersection vertices of the pentagram:
    f, k, i, h, g = star_outer[4], star_outer[0], star_outer[1], star_outer[2], star_outer[3]
    in_a = _intersect_lines_sym(f, i, k, g)
    in_b = _intersect_lines_sym(f, i, k, h)
    in_c = _intersect_lines_sym(k, h, g, i)
    in_d = _intersect_lines_sym(g, i, f, h)
    in_e = _intersect_lines_sym(f, h, k, g)

    pts = {
        "L": _exact_pt(c1, 0),
        "A": pent[0], "B": pent[1], "C": pent[2], "D": pent[3], "E": pent[4],
        "K": k, "I": i, "H": h, "G": g, "F": f,
        "A1": in_a, "B1": in_b, "C1": in_c, "D1": in_d, "E1": in_e,
        "SC": _exact_pt(c2, 0),
    }
    svg = _SvgBuilder(
        "0025", "g1", "Harmonices Mundi Def. II (p. 7): Regular pentagon ABCDE and pentagram star FGHIK", pts,
        width=796, height=394, pad=22.0,
        display_labels={"A1": "A", "B1": "B", "C1": "C", "D1": "D", "E1": "E"},
        hidden_labels={"SC"}, hidden_points={"SC"},
        label_offsets={
            "L": (-10, 12),
            "A": (0, 15), "B": (-13, 3), "C": (-11, -11), "D": (11, -11), "E": (13, 3),
            "K": (0, -16), "I": (16, -2), "H": (12, 13), "G": (-12, 13), "F": (-16, -2),
            "A1": (-10, -10), "B1": (10, -10), "C1": (12, 5), "D1": (0, 13), "E1": (-12, 5),
        },
    )
    svg.add_polygon(["A", "B", "C", "D", "E"], data_ref="< A B C D E >")
    svg.add_polygon(["F", "I", "G", "K", "H"], data_ref="< F G H I K >")
    svg.add_circle("L", "A", aliases=["( A B C D E )"])
    for p1, p2 in (("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("E", "A")):
        svg.add_segment(p1, p2)
    svg.add_circle("SC", "K", data_ref="( F G H I K )")
    for p1, p2 in (("K", "H"), ("H", "F"), ("F", "I"), ("I", "G"), ("G", "K")):
        svg.add_segment(p1, p2)
    svg.add_segment("A1", "B1", data_ref="/ A B /", stroke="var(--geom-accent, #d97706)")
    svg.add_segment("D1", "C1", data_ref="/ D C /", stroke="var(--geom-accent, #d97706)")
    return svg.render()


def _build_0025_g2() -> str:
    c1, s1 = sp.Rational(1, 3), sp.sqrt(8) / 3
    c2, s2 = sp.Rational(1, 2), sp.sqrt(3) / 2
    xoff = sp.Rational(168, 100)
    pts = {
        "N": _exact_pt(0, 0),
        "O": _exact_pt(1, 0),
        "M": _exact_pt(c1, s1),
        "P": _exact_pt(1 + c1, s1),
        "G": _exact_pt(xoff, 0),
        "D": _exact_pt(xoff + 1, 0),
        "E": _exact_pt(xoff + c2, s2),
        "K": _exact_pt(xoff + 1 + c2, s2),
    }
    svg = _SvgBuilder(
        "0025", "g2", "Harmonices Mundi Def. III (p. 7): Semi-regular equilateral rhombi NMPO and GEKD", pts,
        width=668, height=256, pad=18.0,
        label_offsets={"N": (14, -12), "O": (-14, -12), "M": (14, 14), "P": (-14, 14), "G": (14, -12), "D": (-14, -12), "E": (14, 14), "K": (-14, 14)},
    )
    svg.add_polygon(["N", "M", "P", "O"], data_ref="< N M P O >")
    svg.add_polygon(["G", "E", "K", "D"], data_ref="< G E K D >")
    for p1, p2 in (("N", "M"), ("M", "P"), ("P", "O"), ("O", "N"), ("G", "E"), ("E", "K"), ("K", "D"), ("D", "G")):
        svg.add_segment(p1, p2)
    return svg.render()


def _build_0025_g3() -> str:
    pent = _regular_ngon_pts(5, radius=1, start_deg=90, step_deg_sign=-1)
    pts = {"A": pent[0], "B": pent[1], "C": pent[2], "D": pent[3], "E": pent[4]}
    svg = _SvgBuilder(
        "0025", "g3", "Harmonices Mundi Def. V (p. 7): Elementary triangulation of pentagon ABCDE", pts,
        width=360, height=340,
    )
    svg.add_polygon(["D", "A", "E"], data_ref="< D A E >")
    svg.add_polygon(["D", "A", "C"], data_ref="< D A C >")
    svg.add_polygon(["C", "A", "B"], data_ref="< C A B >")
    for p1, p2 in (("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("E", "A")):
        svg.add_segment(p1, p2)
    svg.add_segment("D", "A", cls="geom-dashed", dashed=True, stroke="var(--geom-accent, #d97706)")
    svg.add_segment("A", "C", cls="geom-dashed", dashed=True, stroke="var(--geom-accent, #d97706)")
    return svg.render()


def _build_0026_g1() -> str:
    pent = _regular_ngon_pts(5, radius=1, start_deg=90, step_deg_sign=-1)
    pts = {"L": _exact_pt(0, 0), "A": pent[0], "B": pent[1], "C": pent[2], "D": pent[3], "E": pent[4]}
    svg = _SvgBuilder(
        "0026", "g1", "Harmonices Mundi Def. VI (p. 8): Inscribing pentagon DE from semidiameter LD", pts,
        width=360, height=360,
        label_offsets={"L": (-10, -8), "A": (0, 14), "B": (-13, 3), "C": (-12, -10), "D": (8, -14), "E": (13, 4)},
    )
    svg.add_polygon(["A", "B", "C", "D", "E"], data_ref="< A B C D E >")
    svg.add_circle("L", "A", aliases=["( A B C D E )"])
    for p1, p2 in (("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("E", "A")):
        svg.add_segment(p1, p2)
    # Dashed diameter through D and L to opposite circle point
    opp = (-pent[3][0], -pent[3][1])
    svg.pts_sym["OP"] = opp
    svg.px["OP"] = (svg.width - svg.px["D"][0], svg.height - svg.px["D"][1])
    svg.add_segment("D", "L", cls="geom-dashed", stroke="var(--geom-accent, #d97706)", dashed=True)
    svg.add_segment("L", "OP", cls="geom-dashed", data_ref="/ D L /", stroke="var(--geom-secondary, #57534e)", dashed=True)
    svg.hidden_labels.add("OP")
    svg.hidden_points.add("OP")
    return svg.render()


def _build_0032_g1() -> str:
    # Composite line theta..mu split at lambda (major fraction lam = (3 - sqrt(5))/2 or 0.35) and midpoint pi
    lam = sp.Rational(7, 20)
    mid = sp.Rational(1, 2)
    sig = sp.Rational(13, 20)
    pts = {
        "T": _exact_pt(0, 1),
        "L": _exact_pt(lam, 1),
        "P": _exact_pt(mid, 1),
        "S": _exact_pt(sig, 1),
        "M": _exact_pt(1, 1),
        "K": _exact_pt(lam, 1 - lam),
        "K0": _exact_pt(0, 1 - lam),
        "K1": _exact_pt(1, 1 - lam),
        "X": _exact_pt(0, 0),
        "O": _exact_pt(1, 0),
        "B0": _exact_pt(lam, 0),
    }
    svg = _SvgBuilder(
        "0032", "g1", "Harmonices Mundi I.24 (p. 14): Binomial/Apotome square subdivision", pts,
        width=396, height=404, pad=16.0,
        display_labels={"T": "θ", "L": "λ", "P": "π", "S": "σ", "M": "μ", "K": "κ", "X": "ξ", "O": "ο"},
        hidden_labels={"K0", "K1", "B0"}, hidden_points={"K0", "K1", "B0"},
        label_offsets={"T": (16, 18), "L": (14, 16), "P": (0, 16), "S": (0, 16), "M": (-16, 18), "K": (14, 15), "X": (16, -16), "O": (-16, -16)},
    )
    svg.add_polygon(["T", "L", "K", "K0"], data_ref="< T K >")
    svg.add_polygon(["K", "K1", "O", "B0"], data_ref="< K O >")
    for p1, p2 in (("T", "M"), ("M", "O"), ("O", "X"), ("X", "T"), ("L", "B0"), ("K0", "K1")):
        svg.add_segment(p1, p2)
    return svg.render()


def _build_octagon_diagram(folio: str) -> str:
    oct_pts = _regular_ngon_pts(8, radius=1, start_deg=90, step_deg_sign=1)
    # Counter-clockwise V(90), Q(135), T(180), O(225), X(270), R(315), S(0), P(45)
    v, q, t, o, x, r, s, p = oct_pts
    m_pt = _exact_pt(-SQRT2 / 2, 0)
    n_pt = _exact_pt(SQRT2 / 2, 0)
    # Star chords V-O, Q-X, T-R, O-S, X-P, R-V, S-Q, P-T
    z_pt = _intersect_lines_sym(q, s, v, x)
    y_pt = _intersect_lines_sym(q, s, v, r)
    a_pt = _exact_pt(-SQRT2 / 2, sp.Rational(1, 5))
    pts = {
        "V": v, "Q": q, "T": t, "O": o, "X": x, "R": r, "S": s, "P": p,
        "L": _exact_pt(0, 0), "M": m_pt, "N": n_pt, "Z": z_pt, "Y": y_pt, "A": a_pt,
    }
    svg = _SvgBuilder(
        folio, "g1", f"Harmonices Mundi folio {folio}: Regular octagon VQTOXRSP and octagram star VOSQXPTRV", pts,
        width=484 if folio == "0041" else 492, height=476, pad=36.0,
        label_offsets={"L": (0, 12), "M": (-10, -10), "N": (11, -10), "A": (-11, -4), "Z": (-11, 4), "Y": (10, -10)},
    )
    svg.add_polygon(["V", "Q", "T", "O", "X", "R", "S", "P"], data_ref="< V Q T O X R S P >")
    svg.add_circle("L", "V", aliases=["( V Q T O X R S P )"])
    cyc = ["V", "Q", "T", "O", "X", "R", "S", "P"]
    for idx in range(8):
        svg.add_segment(cyc[idx], cyc[(idx + 1) % 8])
        svg.add_segment(cyc[idx], cyc[(idx + 3) % 8], stroke="var(--geom-accent, #d97706)", stroke_width=1.4)
    for sq1, sq2 in (("Q", "P"), ("P", "R"), ("R", "O"), ("O", "Q")):
        svg.add_segment(sq1, sq2, cls="geom-dashed", stroke="var(--geom-secondary, #57534e)", dashed=True)
    svg.add_segment("T", "S", cls="geom-dashed", dashed=True, stroke="var(--geom-secondary, #57534e)")
    svg.add_segment("V", "X", cls="geom-dashed", dashed=True, stroke="var(--geom-secondary, #57534e)")
    svg.add_segment("L", "Q", cls="geom-dashed", dashed=True, stroke="var(--geom-secondary, #57534e)")
    return svg.render()


def _build_0043_g1() -> str:
    hex_pts = _regular_ngon_pts(6, radius=1, start_deg=90, step_deg_sign=1)
    # B(90), H(150), C(210), G(270), D(330), F(30)
    pts = {
        "B": hex_pts[0], "H": hex_pts[1], "C": hex_pts[2],
        "G": hex_pts[3], "D": hex_pts[4], "F": hex_pts[5],
        "A": _exact_pt(0, 0),
        "E": _exact_pt(0, -sp.Rational(1, 2)),
    }
    svg = _SvgBuilder(
        "0043", "g1", "Harmonices Mundi I.38 (p. 25): Inscribed hexagon BHCGDF and equilateral triangle BCD", pts,
        width=448, height=484, pad=28.0,
        label_offsets={"A": (12, 0), "E": (11, 11)},
    )
    svg.add_polygon(["B", "H", "C", "G", "D", "F"], data_ref="< B H C G D F >")
    svg.add_polygon(["B", "C", "D"], data_ref="< B C D >")
    svg.add_circle("A", "B", aliases=["( B H C G D F )"])
    cyc = ["B", "H", "C", "G", "D", "F"]
    for idx in range(6):
        svg.add_segment(cyc[idx], cyc[(idx + 1) % 6])
    for t1, t2 in (("B", "C"), ("C", "D"), ("D", "B")):
        svg.add_segment(t1, t2, stroke="var(--geom-accent, #d97706)", stroke_width=2.0)
    for g1, g2 in (("B", "G"), ("A", "C"), ("A", "D")):
        svg.add_segment(g1, g2, cls="geom-dashed", dashed=True, stroke="var(--geom-secondary, #57534e)")
    return svg.render()


def _build_0044_g1() -> str:
    dodec = _regular_ngon_pts(12, radius=1, start_deg=90, step_deg_sign=1)
    names = ["B", "M", "H", "L", "C", "K", "G", "Q", "D", "P", "F", "N"]
    pts = {nm: dodec[i] for i, nm in enumerate(names)}
    pts["A"] = _exact_pt(0, 0)
    # O on HC midpoint, E on LP, I on BK, R/S internal labels
    pts["O"] = _intersect_lines_sym(pts["H"], pts["C"], pts["L"], pts["P"])
    pts["R"] = _intersect_lines_sym(pts["H"], pts["P"], pts["B"], pts["C"])
    pts["S"] = _intersect_lines_sym(pts["H"], pts["P"], pts["B"], pts["K"])
    pts["E"] = _intersect_lines_sym(pts["C"], pts["F"], pts["B"], pts["Q"])
    pts["I"] = _intersect_lines_sym(pts["K"], pts["F"], pts["C"], pts["P"])
    svg = _SvgBuilder(
        "0044", "g1", "Harmonices Mundi I.39 (p. 26): Dodecagon BMHLCKGQDPFN and dodecagram star", pts,
        width=604, height=620, pad=34.0,
        label_offsets={"A": (10, -10), "O": (13, 12), "R": (-12, -10), "S": (-12, 10), "E": (-15, 7), "I": (12, 10)},
    )
    svg.add_polygon(names, data_ref=f"< {' '.join(names)} >")
    svg.add_circle("A", "B", aliases=["( B M H L C K G Q D P F N )"])
    for idx in range(12):
        svg.add_segment(names[idx], names[(idx + 1) % 12])
        svg.add_segment(names[idx], names[(idx + 5) % 12], stroke="var(--geom-accent, #d97706)", stroke_width=1.2, opacity=0.82)
    for g1, g2 in (("L", "P"), ("B", "G"), ("H", "C"), ("H", "P")):
        svg.add_segment(g1, g2, cls="geom-dashed", dashed=True, stroke="var(--geom-secondary, #57534e)")
    return svg.render()


def _build_0045_g1() -> str:
    v24 = _regular_ngon_pts(24, radius=1, start_deg=90, step_deg_sign=1)
    names = [f"P{i + 1}" for i in range(24)]
    pts = {nm: v24[i] for i, nm in enumerate(names)}
    pts["A"] = _exact_pt(0, 0)
    svg = _SvgBuilder(
        "0045", "g1", "Harmonices Mundi I.40 (p. 27): Regular 24-gon and 24-pointed star {24/11}", pts,
        width=400, height=400,
        hidden_labels=set(names) | {"A"}, hidden_points=set(names),
    )
    svg.add_circle("A", "P1")
    for idx in range(24):
        svg.add_segment(names[idx], names[(idx + 1) % 24], stroke_width=1.35)
        svg.add_segment(names[idx], names[(idx + 11) % 24], stroke="var(--geom-accent, #d97706)", stroke_width=0.95, opacity=0.78)
    return svg.render()


def _build_decagon_diagram(folio: str) -> str:
    dec = _regular_ngon_pts(10, radius=1, start_deg=108, step_deg_sign=1)
    names = ["B", "C", "D", "E", "F", "G", "H", "I", "K", "L"]
    pts = {nm: dec[i] for i, nm in enumerate(names)}
    pts["A"] = _exact_pt(0, 0)
    pts["O"] = _intersect_lines_sym(pts["F"], pts["I"], pts["A"], pts["G"])
    pts["R"] = _intersect_lines_sym(pts["B"], pts["E"], pts["D"], pts["K"])
    pts["S"] = _intersect_lines_sym(pts["C"], pts["K"], pts["B"], pts["E"])
    pts["Q"] = _intersect_lines_sym(pts["E"], pts["H"], pts["D"], pts["G"])
    pts["N"] = _intersect_lines_sym(pts["F"], pts["I"], pts["G"], pts["K"])
    svg = _SvgBuilder(
        folio, "g1", f"Harmonices Mundi folio {folio}: Regular decagon BCDEFGHIKL and decagram star BEHLDGKCFIB", pts,
        width=568, height=560, pad=38.0,
        label_offsets={"A": (11, -9), "O": (-12, 12), "S": (0, -13), "R": (11, 0), "Q": (-13, 12), "N": (12, 10)},
    )
    svg.add_polygon(names, data_ref=f"< {' '.join(names)} >")
    svg.add_circle("A", "B", aliases=["( B C D E F G H I K L )", "( F G I )"])
    for idx in range(10):
        svg.add_segment(names[idx], names[(idx + 1) % 10])
        svg.add_segment(names[idx], names[(idx + 3) % 10], stroke="var(--geom-accent, #d97706)", stroke_width=1.25, opacity=0.85)
    for g1, g2 in (("A", "F"), ("A", "G"), ("F", "O"), ("D", "I")):
        svg.add_segment(g1, g2, cls="geom-dashed", dashed=True, stroke="var(--geom-secondary, #57534e)")
    return svg.render()


def _build_0047_g1() -> str:
    # Decagon circle with B=90, counter-clockwise D=162, F=234, G=270, H=306, I=342, K=18, L=54
    dec = _regular_ngon_pts(10, radius=1, start_deg=90, step_deg_sign=1)
    pts = {
        "B": dec[0], "P1": dec[1], "D": dec[2], "P3": dec[3], "F": dec[4],
        "G": dec[5], "H": dec[6], "I": dec[7], "K": dec[8], "L": dec[9],
        "A": _exact_pt(0, 0),
    }
    pts["S"] = _intersect_lines_sym(pts["B"], pts["G"], pts["D"], pts["L"])
    pts["R"] = _intersect_lines_sym(pts["B"], pts["G"], pts["D"], pts["K"])
    pts["O"] = _intersect_lines_sym(pts["D"], pts["H"], pts["A"], pts["G"])
    svg = _SvgBuilder(
        "0047", "g1", "Harmonices Mundi I.42 (p. 29): Pentagon BDFHK and star pentagram BFKDHB", pts,
        width=512, height=528, pad=38.0,
        hidden_labels={"P1", "P3"}, hidden_points={"P1", "P3"},
        label_offsets={"A": (12, 0), "S": (-12, -4), "R": (12, -4), "O": (-12, 4)},
    )
    svg.add_polygon(["B", "D", "F", "H", "K"], data_ref="< B D F H K >")
    svg.add_circle("A", "B", aliases=["( B D F H K )"])
    pent = ["B", "D", "F", "H", "K"]
    for idx in range(5):
        svg.add_segment(pent[idx], pent[(idx + 1) % 5])
        svg.add_segment(pent[idx], pent[(idx + 2) % 5], stroke="var(--geom-accent, #d97706)", stroke_width=1.6)
    for g1, g2 in (("B", "G"), ("D", "I"), ("D", "L"), ("D", "K"), ("K", "S")):
        svg.add_segment(g1, g2, cls="geom-dashed", dashed=True, stroke="var(--geom-secondary, #57534e)")
    return svg.render()


def _build_0049_g1() -> str:
    # 15-gon components: B=90, triangle BCD (210, 330), pentagon BIFHK (I=162, F=234, H=306, K=18), M=186
    b = _regular_ngon_pts(1, start_deg=90)[0]
    tri = _regular_ngon_pts(3, start_deg=90, step_deg_sign=1)
    pent = _regular_ngon_pts(5, start_deg=90, step_deg_sign=1)
    m_pt = _exact_pt(sp.cos(sp.rad(186)), sp.sin(sp.rad(186)))
    pts = {
        "B": b, "C": tri[1], "D": tri[2], "G": _exact_pt(0, -1),
        "I": pent[1], "F": pent[2], "H": pent[3], "K": pent[4],
        "M": m_pt, "A": _exact_pt(0, 0),
    }
    pts["E"] = _intersect_lines_sym(pts["B"], pts["G"], pts["C"], pts["D"])
    pts["N"] = _intersect_lines_sym(pts["B"], pts["G"], pts["F"], pts["H"])
    pts["L"] = _intersect_lines_sym(pts["F"], _exact_pt(pts["F"][0], sp.Integer(1)), pts["C"], pts["D"])
    svg = _SvgBuilder(
        "0049", "g1", "Harmonices Mundi I.44 (p. 31): Inscribed pentadecagon from triangle BCD and pentagon BIFHK", pts,
        width=516, height=508, pad=38.0,
        label_offsets={"A": (12, 0), "E": (12, -8), "N": (12, 8), "L": (-10, -12)},
    )
    svg.add_polygon(["B", "C", "D"], data_ref="< B C D >")
    svg.add_circle("A", "B", aliases=["( B C D )", "( B I F H K )"])
    for d1, d2 in (("B", "C"), ("C", "D"), ("D", "B")):
        svg.add_segment(d1, d2, cls="geom-dashed", dashed=True, stroke="var(--geom-secondary, #57534e)")
    for s1, s2 in (("B", "I"), ("B", "K"), ("B", "F"), ("B", "H"), ("F", "H"), ("C", "F"), ("F", "L")):
        svg.add_segment(
            s1, s2,
            stroke="var(--geom-accent, #d97706)" if (s1, s2) in (("C", "F"), ("F", "L")) else None,
            stroke_width=2.1 if (s1, s2) == ("C", "F") else 1.65,
        )
    svg.add_segment("B", "G", cls="geom-dashed", dashed=True, stroke="var(--geom-secondary, #57534e)")
    return svg.render()


def _build_0057_g1() -> str:
    # Albrecht Dürer's approximate heptagon: regular 7-gon + equilateral triangle + compass arc
    tri_pts = _regular_ngon_pts(3, start_deg=90, step_deg_sign=1)
    hep_pts = _regular_ngon_pts(7, start_deg=90, step_deg_sign=1)
    # Exact Dürer compass-arc intersection C on unit circle: chord AC = sqrt(3)/2 => y_C = 5/8
    c_durer = (-sp.sqrt(39) / 8, sp.Rational(5, 8))
    b_mid = ((tri_pts[0][0] + tri_pts[1][0]) / 2, (tri_pts[0][1] + tri_pts[1][1]) / 2)
    pts = {
        "A": hep_pts[0],
        "C": c_durer,
        "H2": hep_pts[2],
        "H3": hep_pts[3],
        "H4": hep_pts[4],
        "H5": hep_pts[5],
        "H6": hep_pts[6],
        "T1": tri_pts[1],
        "T2": tri_pts[2],
        "B": b_mid,
        "E": _exact_pt(0, 0),
        "S0": _exact_pt(0, -1),
        "W0": _exact_pt(-1, 0),
        "E0": _exact_pt(1, 0),
    }
    svg = _SvgBuilder(
        "0057", "g1", "Harmonices Mundi I.45 (p. 39): Albrecht Dürer's approximate heptagon chord AC = AB", pts,
        width=448, height=452, pad=29.0,
        hidden_labels={"H2", "H3", "H4", "H5", "H6", "T1", "T2", "B", "S0", "W0", "E0"},
        hidden_points={"H2", "H3", "H4", "H5", "H6", "T1", "T2", "B", "E", "S0", "W0", "E0"},
        label_offsets={"A": (0, 22), "C": (-26, -2), "E": (-72, -20)},
    )
    svg.add_polygon(["A", "T1", "T2"], data_ref="< A T1 T2 >")
    svg.add_circle("E", "A", stroke_width=2.2)
    # Inscribed equilateral triangle (exact over Q(sqrt(3)))
    svg.add_segment("A", "T1", stroke_width=1.8)
    svg.add_segment("T1", "T2", stroke_width=1.8)
    svg.add_segment("T2", "A", stroke_width=1.8)
    # Inscribed heptagon (7-gon) starting at A with Dürer's compass chord AC
    cyc = ["A", "C", "H2", "H3", "H4", "H5", "H6"]
    for idx in range(7):
        p_a, p_b = cyc[idx], cyc[(idx + 1) % 7]
        if idx == 0:
            svg.add_segment(p_a, p_b, data_ref="/ A C /", stroke="var(--geom-accent, #d97706)", stroke_width=2.1)
        else:
            svg.add_segment(p_a, p_b, stroke_width=1.6)
    # Half-side segment A-B & Dürer's compass-transfer arc centered at A with radius sqrt(3)/2
    svg.add_segment("A", "B", data_ref="/ A B /", stroke="var(--geom-accent, #d97706)", stroke_width=1.9)
    svg.add_arc_center(
        "A",
        SQRT3 / 2,
        176.0,
        270.0,
        cls="geom-dashed",
        data_ref="( A B )",
        stroke="var(--geom-accent, #d97706)",
        stroke_width=2.0,
        dashed=True,
    )
    return svg.render()


def _build_0057_g2() -> str:
    # Hendecagon approximation: A(135), C(45 square cw), B(75 hex cw), F(195 hex ccw), D(255 tri ccw), E(225 opp C)
    def _polar(deg: int) -> tuple[sp.Expr, sp.Expr]:
        ang = sp.rad(deg)
        return (sp.cos(ang), sp.sin(ang))

    pts = {
        "A": _polar(135),
        "B": _polar(75),
        "C": _polar(45),
        "D": _polar(255),
        "E": _polar(225),
        "F": _polar(195),
        "I": _exact_pt(0, 0),
    }
    pts["G"] = _intersect_lines_sym(pts["B"], pts["F"], pts["A"], pts["D"])
    pts["H"] = _intersect_lines_sym(pts["E"], pts["G"], pts["A"], pts["C"])
    svg = _SvgBuilder(
        "0057", "g2", "Harmonices Mundi I.45 (p. 39): Refuted mechanical hendecagon construction GH", pts,
        width=472, height=500, pad=32.0,
        label_offsets={"I": (12, 8), "G": (-12, 6), "H": (0, -13)},
    )
    svg.add_circle("I", "A")
    for p1, p2 in (("A", "C"), ("A", "D"), ("A", "B"), ("A", "F"), ("B", "F"), ("C", "E"), ("E", "H")):
        svg.add_segment(p1, p2)
    svg.add_segment("G", "H", stroke="var(--geom-accent, #d97706)", stroke_width=2.2)
    return svg.render()


def _build_0063_g1() -> str:
    # Giordano Bruno's nonagon: hexagon ABCDEF with flat vertical sides BC and FE continued to tangents GAH, IDK
    # Exact rectangle [-sqrt(3)/2, +sqrt(3)/2] x [-1, +1] gives LH^2 = LA^2 + AH^2 = 1 + 3/4 = 7/4 (7/16 of d^2)
    hx = SQRT3 / 2
    s7 = sp.sqrt(7)
    h_pt = _exact_pt(hx, 1)
    a_pt = _exact_pt(0, 1)
    # Orthogonal foot O of A onto diagonal I-H: proj_H(A) = ((A.H)/(H.H)) * H = (1 / (7/4)) * H = (4/7) * H
    o_pt = _exact_pt(sp.Rational(4, 7) * hx, sp.Rational(4, 7))
    # Exact intersection N of diagonal I-H with unit circle: ||t * H|| = 1 => t = 2 / sqrt(7)
    n_pt = _exact_pt(SQRT3 / s7, sp.Integer(2) / s7)
    m_pt = _exact_pt(-SQRT3 / s7, -sp.Integer(2) / s7)
    pts = {
        "G": _exact_pt(-hx, 1),
        "H": h_pt,
        "K": _exact_pt(hx, -1),
        "I": _exact_pt(-hx, -1),
        "A": a_pt,
        "F": _exact_pt(-hx, sp.Rational(1, 2)),
        "E": _exact_pt(-hx, -sp.Rational(1, 2)),
        "D": _exact_pt(0, -1),
        "C": _exact_pt(hx, -sp.Rational(1, 2)),
        "B": _exact_pt(hx, sp.Rational(1, 2)),
        "L": _exact_pt(0, 0),
        "N": n_pt,
        "M": m_pt,
        "O": o_pt,
        "W0": _exact_pt(-1, 0),
        "E0": _exact_pt(1, 0),
    }
    svg = _SvgBuilder(
        "0063", "g1", "Harmonices Mundi I.47 (p. 45): Giordano Bruno's nonagon diagram", pts,
        width=468, height=512, pad=26.0,
        hidden_labels={"W0", "E0"}, hidden_points={"W0", "E0"},
        label_offsets={
            "A": (0, -14), "D": (0, 15), "L": (-13, -8),
            "N": (-12, -12), "M": (12, 13), "O": (13, 12),
            "G": (-14, -14), "H": (14, -14), "I": (-14, 14), "K": (14, 14),
            "F": (-14, 0), "E": (-14, 0), "B": (14, 0), "C": (14, 0),
        },
    )
    svg.add_polygon(["A", "B", "C", "D", "E", "F"], data_ref="< A B C D E F >")
    svg.add_circle("L", "A", aliases=["( A B C D E F )"], cls="geom-dashed", stroke="var(--geom-fg, #18181b)")
    for s1, s2 in (("G", "H"), ("H", "K"), ("K", "I"), ("I", "G")):
        svg.add_segment(s1, s2, stroke_width=2.0)
    cyc = ["A", "B", "C", "D", "E", "F"]
    for idx in range(6):
        svg.add_segment(cyc[idx], cyc[(idx + 1) % 6], stroke_width=1.8)
    svg.add_segment("A", "D", cls="geom-dashed", dashed=True, stroke="var(--geom-secondary, #57534e)")
    svg.add_segment("I", "H", stroke="var(--geom-accent, #d97706)", stroke_width=2.0)
    svg.add_segment("A", "O", cls="geom-dashed", dashed=True, stroke="var(--geom-accent, #d97706)")
    return svg.render()


def _build_0050_g1() -> str:
    """Book I Prop. XLV (p. 32) — Regular heptagon BCDEFGH & all diagonals (487x488)."""
    hep = _regular_ngon_pts(7, radius=1, start_deg=90, step_deg_sign=1)
    names = ["B", "C", "D", "E", "F", "G", "H"]
    pts = {nm: hep[i] for i, nm in enumerate(names)}
    pts["A"] = _exact_pt(0, 0)
    pts["P"] = _exact_pt(0, -1)
    pts["I"] = _intersect_lines_sym(pts["B"], pts["F"], pts["E"], pts["H"])
    pts["K"] = _intersect_lines_sym(pts["B"], pts["F"], pts["E"], pts["G"])
    svg = _SvgBuilder(
        "0050", "g1", "Harmonices Mundi I.45 (p. 32): Regular heptagon BCDEFGH and chord diagonals", pts,
        width=487, height=488, pad=28.0,
        label_offsets={
            "B": (0, -15), "C": (-14, -10), "D": (-15, 4), "E": (-10, 15),
            "F": (10, 15), "G": (15, 4), "H": (14, -10),
            "A": (-12, -8), "P": (0, 16), "I": (11, -10), "K": (-12, 10),
        },
    )
    svg.add_polygon(["B", "E", "F"], data_ref="< B E F >")
    svg.add_circle("A", "B", aliases=["( A B )"])
    for idx in range(7):
        svg.add_segment(names[idx], names[(idx + 1) % 7], stroke_width=2.0)
        svg.add_segment(names[idx], names[(idx + 2) % 7], stroke_width=1.15, opacity=0.72)
        if (names[idx], names[(idx + 3) % 7]) in (("B", "E"), ("F", "B")):
            svg.add_segment(names[idx], names[(idx + 3) % 7], stroke="var(--geom-accent, #d97706)", stroke_width=1.8)
        else:
            svg.add_segment(names[idx], names[(idx + 3) % 7], stroke_width=1.15, opacity=0.72)
    svg.add_segment("B", "P", cls="geom-dashed", dashed=True, stroke="var(--geom-assert, #16a34a)")
    svg.add_segment("A", "E", cls="geom-dashed", dashed=True, stroke="var(--geom-assert, #16a34a)")
    return svg.render()


def _build_0239_g1() -> str:
    """Book IV Cap. V (p. 149) — Three stacked aspect circles inside [0, 0, 770, 2464]."""
    w, h = 770, 2464
    panels = [
        # Top: Decagram {10/3} (flat horizontal top chord => start_deg=72°) + inner pentagon, 108° rays
        (437.0, 438.0, 330.0, 72.0, "cQUINT", 10, 3, 5, [36.0, 144.0]),
        # Middle: Decagon {10} (start_deg=18°) + inner hexagram, 36° rays
        (405.0, 1255.0, 350.0, 18.0, "cDEC", 10, 1, 6, [180.0, 216.0]),
        # Bottom: Octagram {8/3} (apex at 90°) + inner octagon, 135° rays
        (425.0, 2060.0, 342.0, 90.0, "cOCT", 8, 3, 8, [90.0, 225.0]),
    ]
    graphics_elems: list[str] = []
    elements: list[str] = []
    points: list[str] = []
    labels: list[str] = []

    def _seg(x1: float, y1: float, x2: float, y2: float, ref: str, *, stroke: str = "var(--geom-fg, #18181b)", sw: float = 2.4) -> str:
        mx, my = 0.5 * (x1 + x2), 0.5 * (y1 + y2)
        return (
            f'    <path class="geom-line" d="M {x1:.2f} {y1:.2f} L {mx:.2f} {my:.2f} L {x2:.2f} {y2:.2f}"'
            f' fill="none" stroke="{stroke}" stroke-width="{sw:.2f}" data-ref="{escape(ref)}"/>'
        )

    for cx, cy, r, start_deg, ref, n_outer, step_outer, inner_kind, ray_degs in panels:
        elements.append(
            f'    <circle class="geom-circle" cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"'
            f' fill="none" stroke="var(--geom-fg, #18181b)" stroke-width="2.6" data-ref="{ref}"/>'
        )
        o_pts = [
            (cx + r * math.cos(math.radians(start_deg + k * 360.0 / n_outer)), cy - r * math.sin(math.radians(start_deg + k * 360.0 / n_outer)))
            for k in range(n_outer)
        ]
        for k in range(n_outer):
            p1, p2 = o_pts[k], o_pts[(k + step_outer) % n_outer]
            elements.append(_seg(p1[0], p1[1], p2[0], p2[1], ref, sw=2.2))

        # Inner central companion figure
        if inner_kind == 5:
            ri = 82.0
            i_pts = [(cx + ri * math.cos(math.radians(90.0 + k * 72.0)), cy - 18.0 - ri * math.sin(math.radians(90.0 + k * 72.0))) for k in range(5)]
            for k in range(5):
                elements.append(_seg(i_pts[k][0], i_pts[k][1], i_pts[(k + 1) % 5][0], i_pts[(k + 1) % 5][1], ref, sw=1.8))
        elif inner_kind == 6:
            ri = 76.0
            ix, iy = cx - 44.0, cy + 14.0
            for offset in (90.0, 270.0):
                t_pts = [(ix + ri * math.cos(math.radians(offset + k * 120.0)), iy - ri * math.sin(math.radians(offset + k * 120.0))) for k in range(3)]
                for k in range(3):
                    elements.append(_seg(t_pts[k][0], t_pts[k][1], t_pts[(k + 1) % 3][0], t_pts[(k + 1) % 3][1], ref, sw=1.7))
        else:
            ri = 80.0
            ix, iy = cx - 42.0, cy - 16.0
            i_pts = [(ix + ri * math.cos(math.radians(22.5 + k * 45.0)), iy - ri * math.sin(math.radians(22.5 + k * 45.0))) for k in range(8)]
            for k in range(8):
                elements.append(_seg(i_pts[k][0], i_pts[k][1], i_pts[(k + 1) % 8][0], i_pts[(k + 1) % 8][1], ref, sw=1.7))

        # Two exterior aspect rays & planetary stars
        for deg in ray_degs:
            rx = cx + (r + 58.0) * math.cos(math.radians(deg))
            ry = cy - (r + 58.0) * math.sin(math.radians(deg))
            elements.append(_seg(cx, cy, rx, ry, ref, stroke="var(--geom-accent, #c88a1e)", sw=2.4))
            labels.append(
                f'    <text class="geom-label geom-glyph" x="{rx:.2f}" y="{ry:.2f}" text-anchor="middle" dominant-baseline="central"'
                f' style="font-size: 26.0px; font-style: normal; font-family: \'DejaVu Sans\', \'Noto Sans Symbols\', sans-serif; font-weight: 400;"'
                f' data-ref="{ref}">★</text>'
            )

        points.append(
            f'    <circle class="geom-point" cx="{cx:.2f}" cy="{cy:.2f}" r="8.0" fill="var(--geom-fg, #18181b)" data-ref="{ref}"/>'
        )

    return _wrap_5layer_svg(
        "0239", "g1",
        "Harmonices Mundi IV.5 (p. 149): Quintile/Biquintile, Decile, and Octile/Trioctile aspect circles",
        w, h, graphics_elems, [], elements, points, labels,
    )


def _build_0278_g1() -> str:
    """Book V Cap. III Plate V (ad p. 186) — Nested planetary orbs & Platonic intervals inside [0, 125, 546, 1475]."""
    w, h = 546, 1475
    cx, cy = 270.0, 1187.0  # shifted -125 from 1312 inside full 546x1600
    elements: list[str] = []
    points: list[str] = []
    labels: list[str] = []

    def _seg(x1: float, y1: float, x2: float, y2: float, ref: str, *, stroke: str = "var(--geom-accent, #c88a1e)", sw: float = 2.0) -> str:
        mx, my = 0.5 * (x1 + x2), 0.5 * (y1 + y2)
        return (
            f'    <path class="geom-line" d="M {x1:.2f} {y1:.2f} L {mx:.2f} {my:.2f} L {x2:.2f} {y2:.2f}"'
            f' fill="none" stroke="{stroke}" stroke-width="{sw:.2f}" data-ref="{escape(ref)}"/>'
        )

    for idx, rr in enumerate((18.0, 27.0, 36.0, 46.0, 56.0, 68.0, 86.0, 114.0, 128.0, 152.0, 174.0, 196.0)):
        elements.append(
            f'    <circle class="geom-circle" cx="{cx:.2f}" cy="{cy:.2f}" r="{rr:.2f}"'
            f' fill="none" stroke="var(--geom-fg, #18181b)" stroke-width="2.0" data-ref="inner_orb_{idx}"/>'
        )
    outer_radii = [605.0, 640.0, 985.0, 1068.0, 1082.0, 1146.0]
    half_angle = 13.0
    for idx, rr in enumerate(outer_radii):
        a1 = math.radians(90.0 + half_angle)
        a2 = math.radians(90.0 - half_angle)
        x1, y1 = cx + rr * math.cos(a1), cy - rr * math.sin(a1)
        x2, y2 = cx + rr * math.cos(a2), cy - rr * math.sin(a2)
        ym = cy - rr
        elements.append(
            f'    <path class="geom-circle" d="M {x1:.2f} {y1:.2f} A {rr:.2f} {rr:.2f} 0 0 1 {cx:.2f} {ym:.2f}'
            f' A {rr:.2f} {rr:.2f} 0 0 1 {x2:.2f} {y2:.2f}" fill="none" stroke="var(--geom-fg, #18181b)"'
            f' stroke-width="2.0" data-ref="outer_arc_{idx}"/>'
        )

    elements.append(_seg(cx, cy - 1146.0, cx, cy - 1068.0, "/ axis_sat /"))
    elements.append(_seg(cx, cy - 640.0, cx, cy - 605.0, "/ axis_jup /"))
    elements.append(_seg(cx, cy - 196.0, cx, cy + 196.0, "/ axis_inner /"))
    points.append(
        f'    <circle class="geom-point" cx="{cx:.2f}" cy="{cy:.2f}" r="5.0" fill="var(--geom-accent, #c88a1e)" data-ref="Sol"/>'
    )
    for lx, ly, txt, fs in (
        (cx, 18.0, "SATURNI ORBIS", 16.0),
        (cx, 305.0, "CUBUS", 22.0),
        (cx, 480.0, "JOVIS ORBIS", 16.0),
        (cx, 730.0, "TETRAHEDRON", 19.0),
        (cx, cy - 158.0, "MARTIS", 14.0),
        (cx, cy + 158.0, "DODECAHEDRON", 13.0),
    ):
        labels.append(
            f'    <text class="geom-label" x="{lx:.2f}" y="{ly:.2f}" text-anchor="middle" dominant-baseline="central"'
            f' style="font-size: {fs:.1f}px; font-style: normal; font-family: \'Fira Sans Condensed\', \'Fira Sans\', sans-serif; font-weight: 700;">{escape(txt)}</text>'
        )

    return _wrap_5layer_svg(
        "0278", "g1",
        "Harmonices Mundi V.3 (ad pag. 186): Planetary orbs and five regular polyhedral intervals",
        w, h, [], [], elements, points, labels,
    )


def _wrap_5layer_svg(
    folio: str,
    graphic: str,
    aria_label: str,
    width: int,
    height: int,
    graphics_elems: list[str],
    highlights: list[str],
    elements: list[str],
    points: list[str],
    labels: list[str],
) -> str:
    gid = f"{folio}.{graphic}"
    style = "\n".join(
        [
            "  <style>",
            "    .geometor-svg {",
            "      --geom-fg: #18181b;",
            "      --geom-bg: #ffffff;",
            "      --geom-accent: #c88a1e;",
            "      --geom-assert: #16a34a;",
            "      --geom-secondary: #64748b;",
            "      --geom-point-stroke: #ffffff;",
            "      font-family: \"Fira Sans Condensed\", \"Fira Sans\", sans-serif;",
            "    }",
            "    .geom-label { fill: var(--geom-fg, #18181b); font-family: \"Fira Sans Condensed\", \"Fira Sans\", sans-serif; font-weight: 700; font-style: normal; }",
            "    .geom-glyph { font-family: \"DejaVu Sans\", \"Noto Sans Symbols\", sans-serif; font-weight: 400; }",
            "    .geom-point { stroke: var(--geom-point-stroke, #ffffff); stroke-width: 1.5; }",
            "    .geom-polygon { fill: var(--geom-accent, #c88a1e); fill-opacity: 0.08; stroke: none; }",
            "    .geom-dashed { stroke-dasharray: 5 4; }",
            "  </style>",
        ]
    )
    defs = "\n".join(
        [
            "  <defs>",
            '    <marker id="geom-tick-1" viewBox="-6 -6 12 12" refX="0" refY="0" markerWidth="12" markerHeight="12" orient="auto" markerUnits="userSpaceOnUse">',
            '      <line x1="0" y1="-4.5" x2="0" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.6" stroke-linecap="round"/>',
            "    </marker>",
            '    <marker id="geom-tick-2" viewBox="-6 -6 12 12" refX="0" refY="0" markerWidth="12" markerHeight="12" orient="auto" markerUnits="userSpaceOnUse">',
            '      <line x1="-1.8" y1="-4.5" x2="-1.8" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.5" stroke-linecap="round"/>',
            '      <line x1="1.8" y1="-4.5" x2="1.8" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.5" stroke-linecap="round"/>',
            "    </marker>",
            '    <marker id="geom-tick-3" viewBox="-6 -6 12 12" refX="0" refY="0" markerWidth="12" markerHeight="12" orient="auto" markerUnits="userSpaceOnUse">',
            '      <line x1="-3.4" y1="-4.5" x2="-3.4" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.4" stroke-linecap="round"/>',
            '      <line x1="0" y1="-4.5" x2="0" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.4" stroke-linecap="round"/>',
            '      <line x1="3.4" y1="-4.5" x2="3.4" y2="4.5" stroke="var(--geom-assert, #16a34a)" stroke-width="1.4" stroke-linecap="round"/>',
            "    </marker>",
            "  </defs>",
        ]
    )
    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}"'
            f' class="geometor-svg euclid-graphic" data-coord-space="pixel" data-graphic-id="{gid}"'
            f' data-folio="{folio}" data-graphic="{graphic}" role="img" aria-label="{escape(aria_label)}">',
            style,
            defs,
            '  <g data-layer="graphics" id="graphics">',
            *graphics_elems,
            "  </g>",
            '  <g data-layer="highlights" id="highlights" style="pointer-events: none;">',
            *highlights,
            "  </g>",
            '  <g data-layer="elements" id="elements">',
            *elements,
            "  </g>",
            '  <g data-layer="points" id="points">',
            *points,
            "  </g>",
            '  <g data-layer="labels" id="labels">',
            *labels,
            "  </g>",
            "</svg>",
            "",
        ]
    )


EXTRA_SVG_BUILDERS = {
    ("0050", "g1"): _build_0050_g1,
    ("0239", "g1"): _build_0239_g1,
    ("0278", "g1"): _build_0278_g1,
}


SVG_BUILDERS = {
    ("0024", "g1"): lambda: _build_square_qpro("0024", with_diagonal=False),
    ("0025", "g1"): _build_0025_g1,
    ("0025", "g2"): _build_0025_g2,
    ("0025", "g3"): _build_0025_g3,
    ("0026", "g1"): _build_0026_g1,
    ("0032", "g1"): _build_0032_g1,
    ("0034", "g1"): lambda: _build_ptolemy_semicircle("0034", "g1"),
    ("0040", "g1"): lambda: _build_square_qpro("0040", with_diagonal=True),
    ("0041", "g1"): lambda: _build_octagon_diagram("0041"),
    ("0042", "g1"): lambda: _build_octagon_diagram("0042"),
    ("0043", "g1"): _build_0043_g1,
    ("0044", "g1"): _build_0044_g1,
    ("0045", "g1"): _build_0045_g1,
    ("0046", "g1"): lambda: _build_decagon_diagram("0046"),
    ("0046", "g2"): lambda: _build_ptolemy_semicircle("0046", "g2"),
    ("0047", "g1"): _build_0047_g1,
    ("0048", "g1"): lambda: _build_decagon_diagram("0048"),
    ("0049", "g1"): _build_0049_g1,
    ("0055", "g1"): lambda: _build_ptolemy_semicircle("0055", "g1"),
    ("0057", "g1"): _build_0057_g1,
    ("0057", "g2"): _build_0057_g2,
    ("0063", "g1"): _build_0063_g1,
}


def generate_book_i_assets(repo_root: Path | None = None) -> dict[str, Any]:
    """Generate all Book I crops, folio JSONs, and calibrated ``.euclid-graphic`` SVGs."""
    root = (repo_root or Path(__file__).resolve().parents[3]).resolve()
    folios_dir = root / "resources" / "harmonices_mundi" / "folios"
    by_folio: dict[str, list[FolioCropSpec]] = {}
    for spec in FOLIO_CROPS:
        by_folio.setdefault(spec.folio_id, []).append(spec)

    created_pngs: list[str] = []
    created_svgs: list[str] = []
    created_jsons: list[str] = []

    for fid, specs in sorted(by_folio.items()):
        scan_path = folios_dir / f"{fid}.png"
        if not scan_path.is_file():
            raise FileNotFoundError(f"Missing folio scan {scan_path}")
        with Image.open(scan_path) as im:
            gray = im.convert("L")
            for spec in specs:
                x, y, w, h = spec.bbox
                crop = gray.crop((x, y, x + w, y + h))
                crop_name = f"{fid}.{spec.graphic_id}.png"
                crop.save(folios_dir / crop_name, format="PNG")
                created_pngs.append(crop_name)

                svg_name = f"{fid}.{spec.graphic_id}.svg"
                svg_text = SVG_BUILDERS[(fid, spec.graphic_id)]()
                (folios_dir / svg_name).write_text(svg_text, encoding="utf-8")
                created_svgs.append(svg_name)

        manifest = {
            "folio": fid,
            "section": specs[0].section,
            "title": f"Harmonices Mundi — liber_i/{specs[0].unit} (fol. {fid})",
            "graphics": [
                {
                    "id": s.graphic_id,
                    "type": "diagram",
                    "file": f"{fid}.{s.graphic_id}.png",
                    "svg_file": s.svg_file,
                    "bbox": list(s.bbox),
                    "caption": s.caption,
                    "publish_png": False,
                    "invert_png": True,
                }
                for s in specs
            ],
        }
        json_name = f"{fid}.json"
        (folios_dir / json_name).write_text(
            json.dumps(manifest, indent=2) + "\n",
            encoding="utf-8",
        )
        created_jsons.append(json_name)

    return {
        "folios": len(by_folio),
        "crops": created_pngs,
        "svgs": created_svgs,
        "jsons": created_jsons,
    }


def render_all_svgs(repo_root: Path | None = None) -> list[str]:
    """Regenerate all calibrated Book I–V SVGs in ``resources/harmonices_mundi/folios/`` without overwriting JSONs."""
    root = (repo_root or Path(__file__).resolve().parents[3]).resolve()
    folios_dir = root / "resources" / "harmonices_mundi" / "folios"
    written: list[str] = []
    for (fid, gid), builder in {**SVG_BUILDERS, **EXTRA_SVG_BUILDERS}.items():
        svg_name = f"{fid}.{gid}.svg"
        (folios_dir / svg_name).write_text(builder(), encoding="utf-8")
        written.append(svg_name)
    return sorted(written)


def main() -> int:
    svgs = render_all_svgs()
    print(f"Generated {len(svgs)} Harmonices Mundi SVGs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
