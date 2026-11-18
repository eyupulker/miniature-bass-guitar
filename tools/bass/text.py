"""Text as vector outlines (DejaVu Sans Bold), so labels can be etched and stencils cut."""
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from shapely import affinity
from shapely.geometry import LineString, Polygon

from .settings import FONT_PATH


class FlatPen(BasePen):
    def __init__(self, glyphset):
        super().__init__(glyphset)
        self.contours, self.cur = [], []

    def _moveTo(self, p):
        self.cur = [p]

    def _lineTo(self, p):
        self.cur.append(p)

    def _qCurveToOne(self, p1, p2):
        p0 = self.cur[-1]
        for i in range(1, 7):
            t = i / 6
            self.cur.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]))

    def _curveToOne(self, p1, p2, p3):
        p0 = self.cur[-1]
        for i in range(1, 9):
            t = i / 8
            a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
            self.cur.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0],
                             a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))

    def _closePath(self):
        if len(self.cur) > 2:
            self.contours.append(self.cur)
        self.cur = []

    _endPath = _closePath


FONT = TTFont(FONT_PATH)
GLYPHS = FONT.getGlyphSet()
CMAP = FONT.getBestCmap()
UPM = FONT["head"].unitsPerEm
CAP = getattr(FONT["OS/2"], "sCapHeight", 0) or 0.73 * UPM


def text_shapes(s, x, y, h, angle=0, anchor="middle"):
    """Glyph outlines of s with cap height h, vertically centred on (x, y), in page coordinates."""
    k = h / CAP
    pen_x, glyphs = 0.0, []
    for ch in s:
        name = CMAP.get(ord(ch))
        if name is None:
            continue
        pen = FlatPen(GLYPHS)
        GLYPHS[name].draw(pen)
        for c in pen.contours:
            glyphs.append([((pen_x + px) * k, -py * k) for px, py in c])
        pen_x += GLYPHS[name].width
    width = pen_x * k
    dx = {"start": 0, "middle": -width / 2, "end": -width}[anchor]
    out = []
    for c in glyphs:
        pts = [(px + dx, py + h / 2) for px, py in c]
        ring = LineString(pts + [pts[0]])
        ring = affinity.rotate(ring, angle, origin=(0, 0))
        out.append(affinity.translate(ring, x, y))
    return out


def text_region(s, x, y, h, angle=0, anchor="middle"):
    """Filled letters (counters cut out) for masks and stencils."""
    region = Polygon()
    for ring in text_shapes(s, x, y, h, angle, anchor):
        region = region.symmetric_difference(Polygon(ring.coords).buffer(0))
    return region
