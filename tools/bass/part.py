"""Part (one piece with its cut, drawn and etched lines) and Sheet (a laser job that places parts)."""
from shapely import affinity
from shapely.geometry import LineString, Point

from .settings import KA, KP, LEFT
from .shapes import flat_lines, polys
from .text import text_shapes


class Part:
    """One piece. region: finished material shape. etch: lines. drawn: extra cuts drawn as is."""

    def __init__(self, name, material, region, face="front", handed=True, qty=1, note=""):
        self.name, self.material, self.region = name, material, region
        self.face, self.handed, self.qty, self.note = face, handed, qty, note
        self.etch, self.drawn, self.texts = [], [], []

    def label(self, s, x, y, h=4.0, angle=0, anchor="middle"):
        self.texts.append((s, x, y, h, angle, anchor))
        return self

    def clip(self, area):
        """Keep only what lies inside area (the 10 cm practice neck pieces); labels are dropped."""
        self.region = self.region.intersection(area)
        self.etch = [g.intersection(area) for g in self.etch if not g.intersection(area).is_empty]
        self.drawn = [g.intersection(area) for g in self.drawn if not g.intersection(area).is_empty]
        self.texts = []
        return self

    def kerf(self):
        return {"ply": KP, "acr": KA, "tape": 0.1}[self.material]

    def mirrored(self):
        return (LEFT and self.handed) != (self.face == "back")

    def placed(self, ox, oy, rot=0):
        """Geometry on the sheet: (outer rings, inner rings, drawn cuts, etch lines)."""
        def tf(g):
            if self.mirrored():
                g = affinity.scale(g, 1, -1, origin=(0, 0))
            if rot:
                g = affinity.rotate(g, rot, origin=(0, 0))
            return g

        comp = self.region.buffer(self.kerf() / 2, join_style="mitre", mitre_limit=2.0)
        comp = tf(comp)
        bx0, by0 = comp.bounds[0], comp.bounds[1]

        def mv(g):
            return affinity.translate(g, ox - bx0, oy - by0)

        outer, inner = [], []
        for p in polys(comp):
            outer.append(mv(LineString(p.exterior.coords)))
            inner += [mv(LineString(i.coords)) for i in p.interiors]
        drawn = [mv(tf(g)) for g in flat_lines(self.drawn)]
        etch = [mv(tf(g)) for g in flat_lines(self.etch)]
        for s, x, y, h, angle, anchor in self.texts:
            p = tf(Point(x, y))
            a = (angle * (-1 if self.mirrored() else 1) + rot) % 360
            if 90 < a <= 270:          # keep every label readable
                a -= 180
            etch += [mv(g) for g in text_shapes(s, p.x, p.y, h, a, anchor)]
        footprint = mv(comp)
        return outer, inner, drawn, etch, footprint

    def size(self, rot=0):
        g = self.region.buffer(self.kerf() / 2)
        if rot:
            g = affinity.rotate(g, rot, origin=(0, 0))
        b = g.bounds
        return b[2] - b[0], b[3] - b[1]


class Sheet:
    def __init__(self, name, title, material, w, h):
        self.name, self.title, self.material, self.w, self.h = name, title, material, w, h
        self.items, self.reserved = [], []

    def put(self, part, x, y, rot=0):
        self.items.append((part, x, y, rot))

    def pack(self, parts, rects, gap=4):
        """Shelf packing into one rect (x0, y0, x1, y1) or a list of them, filled in order.
        Rotates a part 90 degrees when that fits better."""
        rects = [rects] if isinstance(rects[0], (int, float)) else list(rects)
        parts = [p for p in parts for _ in range(p.qty)]
        ri = 0
        x0, y0, x1, y1 = rects[ri]
        x, y, shelf = x0, y0, 0
        for p in sorted(parts, key=lambda q: -min(q.size())):
            w, h = p.size()
            rot = 0
            if h > w and h <= (x1 - x0):
                rot, (w, h) = 90, p.size(90)
            if x + w > x1:
                x, y, shelf = x0, y + shelf + gap, 0
            while y + h > y1:
                ri += 1
                if ri == len(rects):
                    raise SystemExit(f"{self.name}: no room for {p.name}")
                x0, y0, x1, y1 = rects[ri]
                x, y, shelf = x0, y0, 0
            self.put(p, x, y, rot)
            x += w + gap
            shelf = max(shelf, h)

    def geometry(self):
        out = []
        for part, x, y, rot in self.items:
            out.append((part,) + part.placed(x, y, rot))
        return out
