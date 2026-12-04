"""Build the Sthenara logo set (PROPOSED, 3 Dec 2026: "hotel crest" redesign).

    python make_logo.py <CormorantGaramond[wght].ttf> <Figtree[wght].ttf>

Fonts (SIL Open Font License) come from github.com/google/fonts: ofl/cormorantgaramond
and ofl/figtree. Every letter is outlined into the SVG, so no font is needed to show it.

The idea, in the manner of hotel brands (a crest, a spaced capital wordmark, a small
descriptor line), kept clear of the benchmark brands' own marks:
- Crest: a gable-roofed frame (the cabin) drawn as a double engraved line, a hairline
  across the eaves (a pediment), and inside the walls a rising sun with rays above three
  lines of water or rice terraces. No letter, so it never repeats the wordmark's S.
- Wordmark: STHENARA in Cormorant Garamond SemiBold capitals, widely tracked.
- 3 Dec 2026 (owner): the crest is removed from the site's logos. The header logo is the wordmark alone and the
  stacked logo is the wordmark over the descriptor. The crest files remain for the favicon only.
- Descriptor: CABIN STAYS · PHILIPPINES in Figtree SemiBold capitals between hairlines.
"""
import math
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).resolve().parent
BASALT, SHELL, MANGO, LAGOON = "#1C2B30", "#F7F6F2", "#F0A93B", "#0F5C63"
NOTE = ("PROPOSED, 3 Dec 2026 (hotel crest redesign, replaces the 2 Dec roofline mark; letter S removed from the crest 3 Dec). "
        "Hand-built geometry; letters outlined from Cormorant Garamond SemiBold and Figtree SemiBold "
        "(SIL Open Font License). No fonts or images needed.")
DESC = ("Proposed Sthenara logo (not yet approved by the owner): a gable-roofed crest, the cabin, "
        "with a rising sun and its rays on the horizon above three lines of water or rice terraces.")


class Face:
    def __init__(self, path, wght):
        font = instantiateVariableFont(TTFont(path), {"wght": wght})
        self.gs = font.getGlyphSet()
        self.cmap = font.getBestCmap()
        self.upm = font["head"].unitsPerEm
        self.cap = font["OS/2"].sCapHeight or 0.7 * self.upm

    def glyph(self, ch):
        return self.gs[self.cmap[ord(ch)]]

    def text(self, s, cap_height, x, baseline, tracking_em=0.0):
        """Outline `s` with its capitals `cap_height` tall, starting at x, on `baseline`.
        Returns (svg path data, advance width without the trailing tracking)."""
        k = cap_height / self.cap
        pen = SVGPathPen(self.gs)
        cx = x
        for i, ch in enumerate(s):
            if ch == " ":
                cx += self.glyph(" ").width * k + tracking_em * self.upm * k
                continue
            g = self.glyph(ch)
            g.draw(TransformPen(pen, (k, 0, 0, -k, cx, baseline)))
            cx += g.width * k
            if i < len(s) - 1:
                cx += tracking_em * self.upm * k
        return pen.getCommands(), cx - x

    def ink_bounds(self, ch, cap_height):
        k = cap_height / self.cap
        bp = BoundsPen(self.gs)
        self.glyph(ch).draw(bp)
        x0, y0, x1, y1 = bp.bounds
        return x0 * k, y0 * k, x1 * k, y1 * k, self.glyph(ch).width * k


def svg(w, h, body, fill, title="Sthenara"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" role="img" '
            f'aria-labelledby="title desc">\n<!-- {NOTE} -->\n<title id="title">{title}</title>\n'
            f'<desc id="desc">{DESC}</desc>\n<g fill="{fill}">{body}</g>\n</svg>\n')


def poly(points):
    return "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in points) + "Z"


def crest(serif, ox=0.0, oy=0.0, s=1.0, ink=BASALT, sun=BASALT):
    """The crest in a 44 x 56 box at (ox, oy), scaled by s. Strokes are drawn as filled
    outlines (outer frame minus inner frame), so the mark has no stroke attributes."""
    def P(pts):
        return [(ox + x * s, oy + y * s) for x, y in pts]

    def frame(inset):
        # Gable: eaves at y=19, peak at y=1.5, sides down to y=54.5, x from 1.5 to 42.5.
        l, r, b, peak, eave = 1.5 + inset, 42.5 - inset, 54.5 - inset, 1.5 + inset * 1.315, 19 + inset * 0.46
        return [(l, eave), (22, peak), (r, eave), (r, b), (l, b)]

    # Outer heavy line (1.8) and inner hairline (0.6), as even-odd rings.
    rings = [frame(0), frame(1.8), frame(3.2), frame(3.8)]
    outer = f'<path fill-rule="evenodd" d="{poly(P(rings[0]))}{poly(P(rings[1]))}"/>'
    inner = f'<path fill-rule="evenodd" d="{poly(P(rings[2]))}{poly(P(rings[3]))}"/>'

    # Pediment: a hairline across the eaves, like a classical facade.
    ey = 20.6
    ped = f'<path d="{poly(P([(5.4, ey), (38.6, ey), (38.6, ey + 0.6), (5.4, ey + 0.6)]))}"/>'
    # The picture inside the walls: a rising sun with seven rays standing on the horizon,
    # and three shortening lines below it for water or rice terraces. No letter, so the
    # crest never repeats the S of the wordmark beside it.
    return outer + inner + ped + sunrise(P, s, ox, oy, sun)


def sunrise(P, s, ox, oy, sun, rays=True, hy=39.5, r=7.2):
    cx, cy, rs = ox + 22 * s, oy + hy * s, r * s
    half = f'<path fill="{sun}" d="M{cx - rs:.2f} {cy:.2f}A{rs:.2f} {rs:.2f} 0 0 1 {cx + rs:.2f} {cy:.2f}Z"/>'
    ray_d = ""
    if rays:
        for deg in (15, 40, 65, 90, 115, 140, 165):
            a = math.radians(deg)
            ux, uy = math.cos(a), -math.sin(a)
            px, py = -uy * 0.42, ux * 0.42
            r0, r1 = r + 2.0, r + (6.2 if deg == 90 else 5.0)
            pts = [(22 + ux * r0 + px, hy + uy * r0 + py), (22 + ux * r1 + px, hy + uy * r1 + py),
                   (22 + ux * r1 - px, hy + uy * r1 - py), (22 + ux * r0 - px, hy + uy * r0 - py)]
            ray_d += poly(P(pts))
    lines = ""
    for i, half_w in enumerate((15.5, 11.5, 7.5)):
        y = hy + 0.0 + i * 3.4
        t = 1.3 if i == 0 else 0.8
        lines += poly(P([(22 - half_w, y), (22 + half_w, y), (22 + half_w, y + t), (22 - half_w, y + t)]))
    out = half + f'<path d="{lines}"/>'
    if ray_d:
        out += f'<path fill="{sun}" d="{ray_d}"/>'
    return out


def main(serif_path, sans_path):
    serif = Face(serif_path, 600)
    sans = Face(sans_path, 600)
    out = HERE
    files = {}

    # Mark alone (44 x 56), Basalt and reversed (Shell with a Mango sun).
    files["sthenara-mark.svg"] = svg(44, 56, crest(serif), BASALT)
    files["sthenara-mark-reversed.svg"] = svg(44, 56, crest(serif, sun=MANGO), SHELL)

    # Wordmark alone: caps 20 tall, tracking 0.16 em.
    d, ww = serif.text("STHENARA", 20, 0, 20, 0.16)
    files["sthenara-wordmark.svg"] = svg(ww, 20.5, f'<path d="{d}"/>', BASALT)

    # Header logo (3 Dec 2026, owner: crest removed from the site's logos): the wordmark on its own.
    cap = 18
    d, ww = serif.text("STHENARA", cap, 0, cap, 0.16)
    body = f'<path d="{d}"/>'
    files["sthenara-lockup-horizontal.svg"] = svg(ww, cap + 0.5, body, BASALT)
    files["sthenara-lockup-horizontal-reversed.svg"] = svg(ww, cap + 0.5, body, SHELL)
    horizontal_ratio = ww / (cap + 0.5)

    # Footer / social logo: wordmark with the descriptor between hairlines, no crest.
    wcap = 22
    _, ww = serif.text("STHENARA", wcap, 0, 0, 0.18)
    dcap = 6.2
    _, dwid = sans.text("CABIN STAYS · PHILIPPINES", dcap, 0, 0, 0.32)
    W = max(ww, dwid + 2 * 34) + 8
    cx = W / 2
    y_word = wcap + 1
    y_desc = y_word + 16 + dcap
    dw, _ = serif.text("STHENARA", wcap, cx - ww / 2, y_word, 0.18)
    dd, _ = sans.text("CABIN STAYS · PHILIPPINES", dcap, cx - dwid / 2, y_desc, 0.32)
    ly = y_desc - dcap / 2 - 0.3
    left = poly([(cx - dwid / 2 - 30, ly), (cx - dwid / 2 - 8, ly), (cx - dwid / 2 - 8, ly + 0.6), (cx - dwid / 2 - 30, ly + 0.6)])
    right = poly([(cx + dwid / 2 + 8, ly), (cx + dwid / 2 + 30, ly), (cx + dwid / 2 + 30, ly + 0.6), (cx + dwid / 2 + 8, ly + 0.6)])
    H = y_desc + 4
    stacked = f'<path d="{dw}"/><path d="{dd}"/><path d="{left}{right}"/>'
    files["sthenara-lockup-stacked.svg"] = svg(W, H, stacked, BASALT)
    files["sthenara-lockup-stacked-reversed.svg"] = svg(W, H, stacked, SHELL)
    print(f"stacked viewBox {W:.2f} x {H:.2f}")

    # Favicon / app icon: solid Basalt tile, Shell crest, Mango sun. A small size cannot hold
    # the hairline, so the icon keeps the heavy frame, the S and the sun only.
    def icon(size, radius):
        s = size * 0.78 / 56
        ox, oy = (size - 44 * s) / 2, (size - 56 * s) / 2
        def P(pts):
            return [(ox + x * s, oy + y * s) for x, y in pts]
        frame = [(1.5, 19), (22, 1.5), (42.5, 19), (42.5, 54.5), (1.5, 54.5)]
        frame_in = [(4.6, 20.4), (22, 5.6), (39.4, 20.4), (39.4, 51.4), (4.6, 51.4)]
        return (f'<rect width="{size}" height="{size}" rx="{radius}" fill="{BASALT}"/>'
                f'<path fill-rule="evenodd" d="{poly(P(frame))}{poly(P(frame_in))}"/>'
                + sunrise(P, s, ox, oy, MANGO, rays=False, hy=38, r=9.5))
    files["favicon.svg"] = svg(64, 64, icon(64, 14), SHELL)

    for name, text in files.items():
        (out / name).write_text(text, encoding="utf-8")
    print(f"wrote {len(files)} files to {out}")
    print(f"horizontal ratio {horizontal_ratio:.4f}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
