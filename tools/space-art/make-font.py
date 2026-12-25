# Draws the alphabet of Wherish and makes a small font of it.
#   py make-font.py            writes out/wherish.ttf (for Blender), out/wherish.woff2 (for the app) and out/chart.html, a page to look at
# Every sign is a few round-ended strokes, given by their middle lines; pathops thickens and joins them.
# Units: 1000 per em, baseline at 0, small signs reach 520, tall ones 760, deep ones -230.
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'pylib'))
import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont

W = 88            # stroke
BEAR = 58         # air on each side
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)


class Sign:
    def __init__(self, w=W):
        self.parts = []; self.w = w

    def _add(self, draw, stroke):
        p = pathops.Path(); draw(p.getPen())
        if stroke:
            p.stroke(stroke, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
            p.convertConicsToQuads(0.3)
        self.parts.append(p); return self

    def line(self, *pts, w=None):
        def d(pen):
            pen.moveTo(pts[0]); [pen.lineTo(q) for q in pts[1:]]; pen.endPath()
        return self._add(d, w or self.w)

    def curve(self, start, *segs, w=None):
        def d(pen):
            pen.moveTo(start); [pen.curveTo(*s) for s in segs]; pen.endPath()
        return self._add(d, w or self.w)

    @staticmethod
    def arcpts(cx, cy, r, a0, a1, ry=None):
        ry = ry or r; n = max(1, math.ceil(abs(a1 - a0) / 45)); step = math.radians((a1 - a0) / n); k = 4 / 3 * math.tan(step / 4)
        a = math.radians(a0); start = (cx + r * math.cos(a), cy + ry * math.sin(a)); segs = []
        for _ in range(n):
            b = a + step
            segs.append(((cx + r * (math.cos(a) - k * math.sin(a)), cy + ry * (math.sin(a) + k * math.cos(a))),
                         (cx + r * (math.cos(b) + k * math.sin(b)), cy + ry * (math.sin(b) - k * math.cos(b))),
                         (cx + r * math.cos(b), cy + ry * math.sin(b))))
            a = b
        return start, segs

    def arc(self, cx, cy, r, a0, a1, ry=None, w=None):
        s, segs = self.arcpts(cx, cy, r, a0, a1, ry); return self.curve(s, *segs, w=w)

    def ring(self, cx, cy, r, ry=None, w=None):
        s, segs = self.arcpts(cx, cy, r, 0, 360, ry)
        def d(pen):
            pen.moveTo(s); [pen.curveTo(*q) for q in segs]; pen.closePath()
        return self._add(d, w or self.w)

    def dot(self, cx, cy, r=62):
        s, segs = self.arcpts(cx, cy, r, 0, 360)
        def d(pen):
            pen.moveTo(s); [pen.curveTo(*q) for q in segs]; pen.closePath()
        return self._add(d, 0)

    def poly(self, *pts, r=74, w=None):    # closed, with soft corners
        def toward(a, b, d):
            L = math.dist(a, b); return (a[0] + (b[0] - a[0]) * d / L, a[1] + (b[1] - a[1]) * d / L)
        def d(pen):
            n = len(pts)
            for i, q in enumerate(pts):
                a, b = toward(q, pts[i - 1], r), toward(q, pts[(i + 1) % n], r)
                pen.moveTo(a) if i == 0 else pen.lineTo(a)
                pen.curveTo(toward(a, q, r * 0.6), toward(b, q, r * 0.6), b)
            pen.closePath()
        return self._add(d, w or self.w)

    def path(self, moves, w=None):         # [('m', p), ('l', p), ('c', p1, p2, p3), ('a', cx, cy, r, a0, a1)]
        def d(pen):
            for m in moves:
                if m[0] == 'm': pen.moveTo(m[1])
                elif m[0] == 'l': pen.lineTo(m[1])
                elif m[0] == 'c': pen.curveTo(*m[1:])
                elif m[0] == 'a':
                    for q in self.arcpts(*m[1:])[1]: pen.curveTo(*q)
            pen.endPath()
        return self._add(d, w or self.w)

    def outline(self):
        p = pathops.Path()
        for q in self.parts:
            pen = p.getPen(glyphSet=None); q.draw(pen)
        p.simplify(fix_winding=True, keep_starting_points=False)
        return p


R = 214; M = 260                          # a full planet: middle line of the ring, and the height of its middle
S = {}
# ---- the five vowels are planets ----
S['o'] = Sign().ring(M, M, R).dot(M + 34, M + 34, 78)                                   # an eye
S['o_o'] = Sign().ring(M, M, R).ring(M + 2 * R, M, R).dot(M + 44, M + 40, 78).dot(M + 2 * R + 44, M + 40, 78)  # a pair of them, joined
S['a'] = Sign().ring(230, 214, 170).dot(462, 512, 66)                                   # a planet with its moon
S['e'] = Sign().ring(M, M, 152).line((0, 158), (520, 362))                              # one with a ring
S['i'] = Sign().ring(140, 134, 92).dot(140, 440, 62)                                    # a small one with the moon above
S['u'] = Sign().path([('m', (46, 430)), ('l', (46, 262)), ('a', M, 262, R, 180, 360), ('l', (474, 430))]).dot(M, 372, 68)     # a moon in a cup
# ---- the consonants are what goes on around them ----
S['b'] = Sign().path([('m', (46, 440)), ('l', (474, 440)), ('l', (474, 262)), ('a', M, 262, R, 0, -180), ('l', (46, 440))])   # a bowl with a lid
S['d'] = Sign().path([('m', (0, 46)), ('c', (210, 60), (372, 330), (372, 560)), ('c', (372, 760), (170, 760), (170, 560)), ('c', (170, 330), (250, 46), (470, 46))])    # a loop
S['f'] = Sign().path([('m', (46, 262)), ('a', M, 262, R, 180, 0), ('l', (46, 262))]).line((M, 262), (M, 46))                 # a mushroom, or something landing
S['g'] = None                                                                             # a galaxy, below
S['h'] = Sign().ring(140, 134, 90).ring(140, 604, 90).line((140, 224), (140, 514))        # two rings on a rope
S['j'] = Sign().path([('m', (46, 474)), ('l', (46, 380)), ('a', 224, 380, 178, 180, 360), ('l', (402, 474))]).line((224, 202), (224, -190))   # a goblet
S['k'] = Sign().line((212, 0), (212, 716)).dot(62, 262, 62).dot(362, 454, 62)             # a post between two moons
S['l'] = Sign().path([('m', (46, 0)), ('l', (46, 560)), ('a', 190, 560, 144, 180, 20)])   # a crook
S['m'] = Sign().path([('m', (0, 200)), ('c', (20, 420), (210, 560), (275, 260)), ('c', (340, -40), (530, 100), (550, 320))])  # a wave
S['n'] = Sign().path([('m', (46, 0)), ('l', (46, 262)), ('a', M, 262, R, 180, 0), ('l', (474, 0))]).dot(M, 150, 68)          # a moon in a doorway
S['p'] = Sign().ring(384, 372, 106).path([('m', (286, 326)), ('c', (160, 270), (60, 160), (20, 0))])                         # a comet
S['r'] = Sign().dot(62, M, 66).arc(96, M, 236, -62, 62)                                   # a sound and its echo
S['s'] = Sign().path([('m', (330, 474)), ('l', (330, -60)), ('a', 188, -60, 142, 0, -160)]).dot(120, 400, 62)                # a hook with a moon
S['t'] = Sign().poly((20, 44), (500, 44), (260, 496))                                     # a peak
S['v'] = Sign().poly((M, 6), (M + 226, M), (M, 514), (M - 226, M))                   # a crystal
S['w'] = Sign().path([('m', (46, 474)), ('l', (46, 300)), ('a', M, 300, R, 180, 360), ('l', (474, 474))]).line((M, 474), (M, -170))                    # an antenna
S['x'] = Sign().ring(196, 300, 150).dot(372, 150, 132)                                    # an eclipse
S['y'] = Sign().path([('m', (30, 420)), ('a', 172, 262, 214, 133, -133)]).line((386, 262), (150, 262))                       # a mouth with something to say
S['z'] = Sign().path([('m', (0, 350)), ('c', (120, 480), (220, 440), (260, 392)), ('c', (310, 334), (410, 310), (520, 430))]) \
               .path([('m', (0, 110)), ('c', (120, 240), (220, 200), (260, 152)), ('c', (310, 94), (410, 70), (520, 190))])  # two ripples


def spiral():
    s = Sign(); pts = []; turns = 1.42; n = 26
    for i in range(n + 1):
        f = i / n; a = math.radians(212 - 360 * turns * f); r = 232 - 206 * f ** 0.86
        pts.append((M + r * math.cos(a), M + r * math.sin(a)))
    segs = []
    for i in range(len(pts) - 1):      # Catmull-Rom to Bezier
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        segs.append(((p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6), (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6), p2))
    return s.curve(pts[0], *segs)


S['g'] = spiral()
# ---- the small signs ----
P = {
    'period': Sign(56).ring(60, 58, 42), 'comma': Sign().dot(56, 6, 56),
    'exclam': Sign().dot(60, 56, 56).dot(60, 262, 56).dot(60, 468, 56),
    'question': Sign().arc(150, 330, 118, 200, -20).dot(150, 56, 56),
    'quotesingle': Sign().dot(46, 640, 46), 'quotedbl': Sign().dot(46, 640, 46).dot(196, 640, 46),
    'hyphen': Sign().line((44, M), (226, M)), 'colon': Sign(56).ring(60, 90, 42).ring(60, 390, 42),
}
CMAP = {'period': '.', 'comma': ',', 'exclam': '!', 'question': '?', 'quotesingle': "'", 'quotedbl': '"', 'hyphen': '-', 'colon': ':'}


def build():
    order = ['.notdef', 'space'] + sorted(S) + list(P)
    glyphs, metrics = {}, {}
    empty = TTGlyphPen(None).glyph(); glyphs['.notdef'] = empty; glyphs['space'] = TTGlyphPen(None).glyph()
    metrics['.notdef'] = (500, 0); metrics['space'] = (360, 0)
    for name, sign in list(S.items()) + list(P.items()):
        o = sign.outline(); x0, y0, x1, y1 = o.bounds; dx = BEAR - x0
        tt = TTGlyphPen(None); pen = Cu2QuPen(tt, 0.8, reverse_direction=False)
        from fontTools.pens.transformPen import TransformPen
        o.draw(TransformPen(pen, (1, 0, 0, 1, round(dx), 0)))
        glyphs[name] = tt.glyph(); metrics[name] = (round(x1 - x0 + 2 * BEAR), BEAR)
    cmap = {32: 'space', 160: 'space', 0x2019: 'quotesingle', 0x201c: 'quotedbl', 0x201d: 'quotedbl', 0x2013: 'hyphen'}
    for n in S:
        if len(n) == 1: cmap[ord(n)] = n; cmap[ord(n.upper())] = n
    for ch in 'cq': cmap[ord(ch)] = 'k'; cmap[ord(ch.upper())] = 'k'      # Wherish has no C and no Q
    for n, ch in CMAP.items(): cmap[ord(ch)] = n
    cmap[0xE000] = 'o_o'                      # the pair of eyes on its own, for programs that don't join letters (Blender)
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap); fb.setupGlyf(glyphs)
    glyf = fb.font['glyf']
    fb.setupHorizontalMetrics({n: (metrics[n][0], glyf[n].xMin if glyf[n].numberOfContours else 0) for n in order})
    fb.setupHorizontalHeader(ascent=900, descent=-260)
    fb.setupNameTable({'familyName': 'Wherish', 'styleName': 'Regular', 'uniqueFontIdentifier': 'Wherish 1', 'fullName': 'Wherish', 'psName': 'Wherish-Regular', 'version': 'Version 1.000'})
    fb.setupOS2(sTypoAscender=900, sTypoDescender=-260, sTypoLineGap=0, usWinAscent=900, usWinDescent=300, sxHeight=520, sCapHeight=520)
    fb.setupPost(keepGlyphNames=False)
    addOpenTypeFeaturesFromString(fb.font, 'feature liga { sub o o by o_o; } liga;')
    ttf = os.path.join(OUT, 'wherish.ttf'); fb.save(ttf)
    f = TTFont(ttf); f.flavor = 'woff2'; f.save(os.path.join(OUT, 'wherish.woff2'))
    print('ttf', os.path.getsize(ttf), 'woff2', os.path.getsize(os.path.join(OUT, 'wherish.woff2')), 'signs', len(S))


def chart():
    import base64
    b = base64.b64encode(open(os.path.join(OUT, 'wherish.woff2'), 'rb').read()).decode()
    h = open(os.path.join(HERE, 'chart.html'), encoding='utf8').read().replace('out/wherish.woff2', 'data:font/woff2;base64,' + b)
    open(os.path.join(OUT, 'chart.html'), 'w', encoding='utf8').write(h)


if __name__ == '__main__':
    build()
    if os.path.exists(os.path.join(HERE, 'chart.html')): chart()
