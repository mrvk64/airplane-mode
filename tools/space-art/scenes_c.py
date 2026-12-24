# Post pictures, part three, and the two halves of the start screen.
from scenelib import *
from scenes_b import person, wood, every
import cast_a, cast_b, cast_c, players

FIN = 'E:/ClaudeWork/airplane-mode/space/final/'


# ---------- Gorb's garden ----------
def yard(after=False):
    sky([(0, '#FFB08A'), (.16, '#E86FA0'), (.42, '#5A4AB8'), (1, '#141A5A')], stars=1.0, light=.85)
    planet((-5.5, 30, 10.5), 3.0, ('#FFE0B8', '#E8A07A', '#FFFFFF'), 'rock', '#FFE0C0', (10, 20, 0), seed=2.7, sun_dir=(.7, -.6, .1), emit=.35); planet((6.8, 34, 13.5), 1.3, ('#BFF0E0', '#6FC8B0', '#FFFFFF'), 'rock', '#C8FFF0', (10, 20, 0), seed=5.7, sun_dir=(-.7, -.6, .1), emit=.35)
    H = lambda x, y: .10 * fbm(x * .5, y * .5, 4, 3)
    g = terrain(18, 16, 120, H, mat('gr', color='#4A8F6A', rough=1), (0, 4, 0))
    fur(g, 170000, .17, lambda p: lerpcol('#3F7A8C', '#9FE07A', np.clip(fbm(p[:, 0] * .7, p[:, 1] * .7, 4, 5) * 1.4 - .1, 0, 1)), gravity=.3, wild=.5, clump=.35, root=.006, tip=.001, seed=3, steps=4, keep=lambda p, m: (np.abs(p[:, 0]) < 7) & (p[:, 1] < 7.5))
    wh = mat('fc', color='#FFFFFF', rough=.55, coat=.1)
    for i in range(26):
        x = -6.6 + i * .53
        box((x, 6.0, .55), (.34, .06, 1.0), wh, .02); lathe([(.001, .20), (.24, 0), (.001, 0)], wh, (x, 6.0, 1.05), seg=4, rot=(0, 0, 45), scale=(1, .18, 1), smooth=False)
    box((0, 6.06, .35), (14, .05, .10), wh, .01); box((0, 6.06, .80), (14, .05, .10), wh, .01)
    # the house next door, one window awake
    box((4.8, 8.6, 1.3), (3.6, 2.6, 2.6), mat('h', color='#FFB8A0', rough=.7), .05); lathe([(.001, 1.5), (3.1, 0), (.001, 0)], mat('rf', color='#7A4FC8', rough=.6), (4.8, 8.6, 2.6), seg=4, rot=(0, 0, 45), smooth=False); box((4.2, 7.28, 1.6), (.7, .06, .8), glow('#FFD98A', 3), .02); box((5.6, 7.28, 1.6), (.7, .06, .8), mat('wn', color='#1E2A5A', rough=.1, coat=1), .02)
    puff_tree((-5.2, 7.4, 0), 2.4, 1.1, '#FF8F6A', '#FFD8A8', seed=4); puff_tree((-3.6, 8.6, 0), 2.0, .9, '#FF7FB0', '#FFD0E4', seed=6)
    # the ring: hula hoop, washing machine door, fairy lights, extension lead
    cx, cz = (.95, 1.62) if not after else (.70, 1.95)
    R = 1.22 if not after else 1.72
    sw = disk_ob(R * .97, mat('sw', lambda n: swirl(n, ('#FFFFFF', '#FFC27A', '#FF4F8E', '#3A1AA8') if not after else ('#FFFFFF', '#8FFFF0', '#4F7AFF', '#6A1FC8'), R * .97, 3.4 if not after else 4.4, 2.3)))
    sw.location = (cx, 1.5, cz); sw.rotation_euler = (rad(90), 0, rad(-10))
    mt = metal('#C8D0DC', .3)
    pcs = 11
    for i in range(pcs):
        a0, a1 = TAU * i / pcs, TAU * (i + .86) / pcs
        m = [mat('hp', color='#FF5F5A', rough=.3, coat=.7), mt, mat('hp2', color='#FFC21F', rough=.3, coat=.7), mat('dt', color='#8F9AA8', metal=.4, rough=.5)][i % 4]
        pts = [(R * math.cos(a0 + (a1 - a0) * t), 0, R * math.sin(a0 + (a1 - a0) * t), .105 + .02 * (i % 3)) for t in (0, .33, .66, 1)]
        o = tube(pts, m=m); o.location = (cx, 1.5, cz); o.rotation_euler = (0, 0, rad(-10))
    for i in range(22):
        a = TAU * i / 22
        p = Vector((R * 1.10 * math.cos(a), -.10, R * 1.10 * math.sin(a))); p.rotate(Euler((0, 0, rad(-10))))
        ball(tuple(p + Vector((cx, 1.5, cz))), .06, glow(['#FF5F7A', '#FFD23F', '#5CFFB0', '#5CC8FF'][i % 4], 7), seg=14)
    for s in (-1, 1):
        box((cx + s * R * .72, 1.55, .35), (.18, .5, .9), wood(), .03, (0, s * 14, 0))
    tube([(cx + R, 1.4, .5, .03), (cx + R + .5, .6, .08, .03), (cx + R + 1.4, .9, .06, .03), (cx + R + 2.2, 3.0, .06, .03)], m=mat('cb', color='#FF8A3C', rough=.5))
    point((cx, .6, cz), 95 if not after else 240, '#FFB0C8' if not after else '#8FD8FF', .5)
    r = random.Random(5)
    for i in range(46):
        a = r.uniform(0, TAU); d = r.uniform(.4, 1.5) * R
        ball((cx + d * math.cos(a), 1.2 - r.uniform(0, 1.8), cz + d * math.sin(a)), r.uniform(.008, .024), glow('#FFF1C8', 12), seg=8)
    # toolbox, a flamingo, a gnome who has opinions
    group([box((0, 0, .16), (.62, .30, .30), mat('tb', color='#E8323F', rough=.3, coat=.7), .03), tube([(-.18, 0, .30, .02), (-.16, 0, .44, .02), (.16, 0, .44, .02), (.18, 0, .30, .02)], m=mt)], (-2.45, -.25, .1), (0, 0, 20))
    fp = mat('fl', color='#FF7AB0', rough=.4, coat=.4)
    group([ball((0, 0, .62), .22, fp, (1.35, .8, .85)), tube([(-.22, 0, .66, .06), (-.42, 0, .95, .045), (-.30, 0, 1.18, .05), (-.40, 0, 1.24, .05)], m=fp), tube([(-.40, 0, 1.22, .04), (-.52, 0, 1.12, .015)], m=mat('bk', color='#1E1E2A', rough=.4)), tube([(.02, .04, .45, .014), (.02, .04, 0, .014)], m=mt), tube([(.02, -.05, .45, .014), (.06, -.05, 0, .014)], m=mt)], (-3.3, 1.6, .08), (0, 0, 14))
    if not after:
        person(cast_a, 'gorb', (-1.05, -.15, 1.22), 14, .78)
    else:
        for x, y, s, rz in ((-1.55, -.2, .74, 16), (-2.75, 1.4, .52, 26), (2.55, -.1, .40, -20), (1.45, -.55, .27, -10), (-.35, -.75, .22, 6)):
            person(cast_a, 'gorb', (x, y, 1.56 * s + .06), rz, s)
        # a very large hand, returning the lawnmower
        sk = skin('#FF7FB0', '#8F4FE8', rough=.35, coat=.7, spots='#FFC0D8', spot_scale=2.5)
        hx, hz = cx + .02, cz + .62
        fuse([tube([(cx, 1.9, cz + .15, .34), (hx, 1.0, hz + .02, .30), (hx, .35, hz + .06, .36), (hx, .02, hz, .34)])] + [tube([(hx - .33 + .22 * k, -.05, hz + .02, .115), (hx - .42 + .28 * k, -.38, hz - .02, .105), (hx - .42 + .28 * k, -.52, hz - .28, .10), (hx - .38 + .25 * k, -.40, hz - .50, .085)]) for k in range(4)] + [tube([(hx + .30, .1, hz - .08, .13), (hx + .58, -.12, hz - .26, .11), (hx + .52, -.30, hz - .50, .09)])], sk, voxel=.034, smooth=3)
        for k in range(4):
            ball((hx - .39 + .255 * k, -.485, hz - .44), 1, mat('nl', color='#5CF0FF', rough=.1, coat=1), (.055, .03, .075))
        group([box((0, 0, .18), (.55, .42, .20), mat('lm', color='#3FC85F', rough=.3, coat=.7), .06), cyl((0, 0, .34), .12, .14, mt)] + [cyl((sx * .24, sy * .24, .10), .10, .07, mat('wh', color='#1E1E2A', rough=.6), (90, 0, 0)) for sx in (-1, 1) for sy in (-1, 1)] + [tube([(sx * .18, .2, .24, .018), (sx * .18, .68, .72, .018)], m=mt) for sx in (-1, 1)], (cx + .02, -.42, cz - .62), (14, 0, 24), 1.12)
    area((-4.5, -5, 5), (0, 0, .8), 2.4, 620, '#FFE9D0', shine=False); area((5, 4, 5), (0, 0, 1), 2.4, 700, '#FF9A7A'); area((-5, 3, 2.5), (0, 0, 1), 2, 420, '#8FA8FF')
    camera((-.35, -7.4, 1.75), (.05, 1, 1.28), 40 if not after else 38, 4.0, (-.4, .2, 1.3))


def wormkit():
    """Some assembly required. Some reality, too."""
    yard(False)


def wormafter():
    """It works. It works very much."""
    yard(True)


# ---------- the cat ----------
def pudding_cat():
    """Pudding: custard-coloured, caramel on top, present in several places."""
    b = fuse([ball((0, .10, -.10), .80, scale=(1.28, 1.05, .74)), ball((-.02, -.52, .46), .52, scale=(1.14, .94, .92)), ball((-.13, -.96, .34), .12), ball((.11, -.96, .34), .12), ball((-.42, -.72, -.52), .20, scale=(1, 1.4, .8)), ball((.38, -.72, -.52), .20, scale=(1, 1.4, .8)),
              tube([(-.38, -.42, .78, .17), (-.48, -.44, 1.02, .10), (-.52, -.45, 1.18, .02)]), tube([(.34, -.42, .78, .17), (.44, -.44, 1.02, .10), (.48, -.45, 1.18, .02)])], mat('pd', color='#FFE0A0', rough=.8), voxel=.036, smooth=6)

    def col(p):
        w = p[:, 2] + .10 * np.sin(p[:, 0] * 7) + .08 * np.sin(p[:, 0] * 13 + 1)
        body = np.clip((w - .28) / .10, 0, 1) * (p[:, 1] > -.05)
        head = np.clip((w - .74) / .08, 0, 1) * (p[:, 1] <= -.05)
        k = np.maximum(body, head)
        c = lerpcol('#FFF1C8', '#FFD98A', np.clip((p[:, 2] + .7) / 1.0, 0, 1))
        return c * (1 - k[:, None]) + np.array(lin('#A8501A')[:3]) * k[:, None]
    F = fur(b, 120000, .15, col, gravity=.30, wild=.30, clump=.6, seed=15, lenfn=lambda p: 1 - .55 * np.exp(-((p[:, 0] / .42) ** 2 + ((p[:, 2] - .42) / .34) ** 2)) * (p[:, 1] < -.6))
    e = eye_mat(iris='#1FA88A', iris2='#C8FF8A', pupil=.42, iris_r=.90, slit=True); l = skin('#F2CF8A', coat=.2)
    ey = eye((-.23, -.885, .57), .175, (-.05, -1, .02), e, l, top=58, bottom=64, tilt=-9) + eye((.21, -.885, .57), .175, (.05, -1, .02), e, l, top=58, bottom=64, tilt=9)
    nz = ball((-.01, -1.075, .42), 1, mat('n', color='#FF7F90', rough=.25, coat=1), (.05, .035, .036))
    mo = tube([(-.13, -1.05, .30, .008), (-.07, -1.075, .27, .012), (-.01, -1.075, .32, .012), (.05, -1.075, .27, .012), (.11, -1.05, .30, .008)], m=mat('m', color='#7A3A1E', rough=.5))
    wk = [tube([(-.01 + s * .17, -1.03, .34 + dz, .005), (-.01 + s * .44, -1.10, .36 + dz * 2.0, .004), (-.01 + s * .68, -1.06, .34 + dz * 3.4, .001)], m=mat('w', color='#FFFFFF', rough=.4)) for s in (-1, 1) for dz in (-.035, 0, .035)]
    return [b, F, nz, mo] + ey + wk


def fur_tube(pts, col, count=9000, length=.12, seed=3):
    t = tube(pts, m=mat('tl', color='#E8B070', rough=.8), seg=24)
    return [t, fur(t, count, length, col, gravity=.2, wild=.35, clump=.6, seed=seed)]


def pudding():
    """Pudding, a cat in four dimensions. Seen here in three of them."""
    world_space('#1E5A8C', '#7A3FC8', '#FFC8A0', base='#070A1E', strength=1.0, stars=1.2, seed=21.4, scale=1.1, light=.6)
    group(pudding_cat(), (.0, .15, -.30), (0, 0, -9), 1.0)
    # a hypercube, drawn in light
    def cube(s, c, st, r):
        P = [Vector((sx * s, sy * s, sz * s)) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        m = glow(c, st)
        for i in range(8):
            for j in range(i + 1, 8):
                if abs((P[i] - P[j]).length - 2 * s) < 1e-4:
                    tube([tuple(P[i]) + (r,), tuple(P[j]) + (r,)], m=m, k=2, seg=10)
            ball(tuple(P[i]), r * 2.4, m, seg=20)
        return P
    A = cube(1.62, '#5CE1FF', 7, .016); B = cube(.62, '#FF8FD0', 7, .012) if False else None
    big = [Vector((p.x * 1.55, p.y * 1.55 + .3, p.z * 1.42)) for p in A]
    m2 = glow('#FF7AC8', 6)
    for i in range(8):
        for j in range(i + 1, 8):
            if abs((A[i] - A[j]).length - 3.24) < 1e-4:
                tube([tuple(big[i]) + (.014,), tuple(big[j]) + (.014,)], m=m2, k=2, seg=10)
        tube([tuple(A[i]) + (.008,), tuple(big[i]) + (.008,)], m=glow('#FFFFFF', 3.5), k=2, seg=8)
        ball(tuple(big[i]), .034, m2, seg=20)
    root = [o for o in bpy.context.collection.objects if o.parent is None and o.type == 'MESH' and o.name.startswith(('tube', 'ball')) and o.data.materials and o.data.materials[0].name.startswith('glow')]
    group(root, (0, 0, 0), (13, 5, 27), .92)
    # the tail leaves through one wall and comes back through another
    cr = lambda p: lerpcol('#FFE4A8', '#B85A1E', np.clip((np.sin(p[:, 2] * 12 + p[:, 0] * 9) > .2).astype(float), 0, 1))
    fur_tube([(.86, .50, -.35, .15), (1.25, .55, -.30, .14), (1.52, .50, .0, .13)], cr, seed=4)
    fur_tube([(-1.55, -.35, .95, .13), (-1.90, -.55, 1.30, .125), (-1.72, -.75, 1.72, .11), (-1.30, -.85, 1.78, .07)], cr, seed=5)
    for loc, c, rot in (((1.55, .50, .05), '#FFC27A', (0, 40, 0)), ((-1.50, -.33, .90), '#FFC27A', (0, -45, 0))):
        torus(loc, .24, .022, glow(c, 9), rot, seg=60); d = disk_ob(.23, mat('sw', lambda n: swirl(n, ('#FFFFFF', '#FFC27A', '#FF5FA8', '#5A2BC8'), .23, 1.2, 2.0))); d.location = loc; d.rotation_euler = tuple(rad(a) for a in rot)
    # a paw from an adjacent Thursday, and the bowl
    fur_tube([(1.75, -.9, 1.45, .13), (1.55, -1.05, 1.12, .125), (1.45, -1.15, .86, .15)], lambda p: np.tile(np.array(lin('#FFF1C8')[:3]), (len(p), 1)), 7000, .10, 6); torus((1.78, -.88, 1.50), .23, .02, glow('#FFC27A', 9), (30, 30, 0), seg=60)
    lathe([(.001, .02), (.26, .02), (.34, .18), (.31, .18), (.24, .05), (.001, .05)], mat('bw', color='#FF5F7A', rough=.25, coat=.9), (-1.15, -1.45, -1.62), seg=64); ball((-1.15, -1.45, -1.47), 1, mat('fd', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 9, 5), [(.3, '#7A3F1E'), (.7, '#C87F42')]), 'normal': n.bump(n.voronoi(n.coord('Object'), 9), .8, .05)}, rough=.7), (.29, .29, .07))
    boulder((0, .3, -3.02), 2.3, rockmat('#2A2A5A', '#7A7AB8', top='#A8A8E0'), (1.3, 1.0, .75), 5, .16, flat=.60)
    dust(60, ((-3, 3), (-1.6, 2), (-1.6, 2.4)), '#FFE9C8', .010, 9, 7)
    area((-4, -5, 4.5), (0, 0, 0), 2.2, 700, '#FFF1DE'); area((4, 3, 3), (0, 0, 0), 2, 900, '#FF8FD0'); area((-4, 3, 1), (0, 0, 0), 2, 800, '#5CE1FF'); area((3, -5, -1), (0, 0, 0), 2.4, 140, '#C8D8FF')
    camera((.35, -8.4, .85), (.03, 0, .12), 44)


# ---------- sport ----------
def gravball():
    """Gravball. Everybody is winning, or facing the other way."""
    world_space('#1E2A7A', '#6A1E8C', '#FF9A7A', base='#04040F', strength=.7, stars=1.2, seed=17.0, scale=1.0, light=.4)
    r = random.Random(11)
    cols = ['#FF8A3C', '#FFC27A', '#5CC8FF', '#C8F4FF', '#FFFFFF', '#FF5F8A']
    ms = [mat('fan', color=c, rough=.6, emit=c, estr=.55) for c in cols]
    base = [ball((0, 0, -90), 1, m, (1, 1, 1.2), seg=10) for m in ms]
    st = mat('std', color='#2A2560', rough=.4, coat=.4)
    # stands: three bowls of seats around a round field of nothing
    for tier, (R, z, tl, n_) in enumerate(((5.2, -1.6, 26, 210), (6.1, -.75, 34, 250), (7.1, .30, 42, 300))):
        torus((0, 6, z - .35), R, .42, st, (0, 0, 0), seg=160, rseg=16, scale=(1, 1, .55))
        torus((0, 6, z - .10), R - .42, .025, glow(['#FF5FA8', '#5CE1FF', '#FFD23F'][tier], 6), seg=160, rseg=8)
        for k in range(n_):
            a = TAU * k / n_
            side = 0 if math.cos(a) < 0 else 2
            for row in range(3):
                q = R - .28 + row * .22
                copy(base[r.choice([side, side + 1, 4 if r.random() < .3 else side])], (q * math.cos(a + row * .01), 6 + q * math.sin(a + row * .01), z + .02 + row * .13 + r.uniform(0, .05)), .068)
    # the field: a glowing ball of hexagons
    def field(n):
        v = n.voronoi(n.coord('Object'), 3.0, feature='DISTANCE_TO_EDGE', rand=.35)
        e = n.maprange(v, 0, .022, 1, 0, True)
        f = n.facing(.5)
        return {'color': '#000000', 'emit': '#7FE8FF', 'estr': n.math('ADD', n.math('MULTIPLY', e, 1.6), n.math('MULTIPLY', n.math('POWER', f, 5.0), 1.4)), 'alpha': n.math('ADD', n.math('MULTIPLY', e, .22), n.math('MULTIPLY', n.math('POWER', f, 4.0), .45), clamp=True)}
    fs = ball((0, 6, 1.25), 2.75, mat('field', field, rough=1, spec=0), seg=96); fs.visible_shadow = False
    for z, c in ((3.75, '#FF8A3C'), (-1.25, '#5CC8FF')):
        torus((0, 6, z), .62, .06, glow(c, 7), seg=80)
    for nm, x, y, z, s, rot in (('p_octo', -1.35, 4.4, 1.85, .54, (10, 34, 24)), ('p_moss', 1.45, 4.5, .85, .54, (-10, -30, -20)), ('p_moon', .55, 5.4, 2.75, .44, (0, 170, 10)), ('p_cubo', -.95, 5.2, .15, .44, (0, -100, 0))):
        d = getattr(players, nm)(); group([o for o in every(d) if o.parent is None], (x, y, z), rot, s)
    ball((.05, 4.1, 1.35), .23, mat('bl', lambda n: (lambda v: {'color': '#FF5F2B', 'emit': n.mix(n.maprange(v, .02, .06, 0, 1, True), '#FFF08A', '#FF5F2B'), 'estr': n.maprange(v, .02, .06, 6.0, .5, True)})(n.voronoi(n.coord('Object'), 2.4, feature='DISTANCE_TO_EDGE')), rough=.3, coat=.8))
    for k in range(9):      # its trail
        ball((.05 + .13 * (k + 1), 4.1 + .05 * k, 1.35 + .10 * (k + 1) - .012 * k * k), .16 * (1 - k / 10), mat('tr', color='#000000', emit='#FF9A3C', estr=2.2, alpha=.34 * (1 - k / 10)), seg=20)
    # the scoreboard, which is doing its best
    box((0, 11.2, 5.35), (6.4, .3, 1.75), mat('sb', color='#0E0B2A', rough=.2, coat=.8), .12)
    for t, x, c in (('SPINNERS', -1.85, '#FFB35A'), ('YETIS', 1.85, '#8FE8FF')):
        neon_text(t, (x, 11.02, 5.85), .42, c, 5)
    neon_text('47', (-1.85, 11.02, 5.08), .92, '#FFB35A', 7); neon_text('FISH', (1.85, 11.02, 5.08), .86, '#8FE8FF', 7); neon_text(':', (0, 11.02, 5.15), .8, '#FFFFFF', 6)
    for x in (-6.5, -3.4, 3.4, 6.5):
        cyl((x * .9, 10, 3.6), .10, 7, mat('bm', lambda n: {'color': '#000000', 'emit': '#BFD8FF', 'estr': 1.4, 'alpha': n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1.0, n.facing(.5)), 2.0), n.maprange(n.sep(n.coord('Object'))[2], -3.5, 3.5, .0, .30))}, rough=1, spec=0), (18, x * 6.5, 0), r2=.01, bevel=0, cap=False)
        ball((x * 1.28, 9.0, 6.9), .20, glow('#FFFFFF', 14), seg=20)
    dust(120, ((-4, 4), (2, 9), (-1.5, 5)), '#FFFFFF', .012, 7, 5)
    area((0, 2, 8), (0, 6, 1), 4, 1500, '#FFFFFF', shine=False); area((-5, 1, 3), (0, 5, 1), 3, 600, '#FFB07A'); area((5, 1, 3), (0, 5, 1), 3, 600, '#8FD8FF')
    camera((0, -4.8, 2.35), (0, 6, 1.75), 33)


# ---------- deep space ----------
def rings():
    """Little Sputter, over the rings, being looked at by nobody. (Until now.)"""
    world_space('#0E1E4A', '#2A1E5A', '#8C5A7A', base='#02030A', strength=.7, stars=1.8, seed=2.9, scale=1.2, light=.4)
    planet((7.4, 21, 4.9), 9.0, ('#F2D9A8', '#D9AE72', '#FFF6E0'), 'gas', '#FFE4B0', (6, 4, 0), seed=3.8, sun_dir=(-.85, -.35, .30), bands=3.6, seg=200)
    ringdisk((7.4, 21, 4.9), 11.0, 27.0, ('#F2DDB8', '#8C7460', '#FFF8E8'), (0, -7.5, 0), 1.3, 1.0, seg=720, rings=30, lines=60.0)
    r = random.Random(2)
    ice = mat('ice', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 2.2, 9), [(.3, '#C8B8A0'), (.7, '#FFFFFF')]), 'normal': n.bump(n.noise(n.coord('Object'), 5, 9, .65), .7, .1)}, rough=.35, sss=.3, sscale=.2, coat=.4)
    base = [boulder((0, 0, -90), 1, ice, (1, .9, .8), i, .30, sub=4) for i in range(5)]
    tilt = Euler((0, rad(-7.5), 0))
    for i in range(620):
        y = r.uniform(-4.2, 16); x = r.uniform(-1, 1) * (4 + .8 * (y + 6))
        p = Vector((x - 7.4, y - 21, r.gauss(0, .05))); p.rotate(tilt); p += Vector((7.4, 21, 4.9))
        if p.z > -.3 and y < 0:
            pass
        copy(base[i % 5], tuple(p), .010 + .16 * r.random() ** 7 * (1.0 if y > -1 else .8), (r.uniform(0, 360), r.uniform(0, 360), 0))
    d = person(cast_c, 'sputter', (-1.05, 0, 1.55), 16, .62)
    sun((.80, .38, -.30), 4.6, '#FFF1D8', .4); area((-4, -4, 3), (-1, 0, 1.5), 2, 160, '#FFE4C0'); area((3, 2, 0), (-1, 0, 1.5), 2, 200, '#8FB0FF')
    camera((-.1, -7.2, 1.62), (.15, 0, 1.62), 38)


def nebula():
    """The Pillars of Mild Concern."""
    world_space('#1F9EB8', '#E86F9E', '#FFE0A0', base='#050A24', strength=1.45, stars=1.6, seed=31.0, scale=.9, light=.3, density=.42)
    from mathutils import noise as mn

    def pm(n):
        co = n.coord('Object')
        g = n.new('ShaderNodeNewGeometry')
        up = n.vmath('DOT_PRODUCT', g.outputs['Normal'], tuple(Vector((-.45, -.05, .9)).normalized()), out='Value')
        f = n.facing(.5)
        s = n.noise(co, 1.4, 11, .66, .8)
        edge = n.math('MULTIPLY', n.math('POWER', f, 1.8), n.maprange(up, -.35, .9, .05, 1.35, True))
        body = n.ramp(s, [(.30, '#0A0726'), (.52, '#2A1460'), (.72, '#6A2F9E')])
        rim = n.ramp(n.math('MULTIPLY', edge, n.maprange(s, .3, .7, .55, 1.4)), [(0, '#4A1F8C'), (.28, '#E84F9E'), (.60, '#FFB08A'), (1, '#FFF6E0')])
        return {'color': '#000000', 'emit': n.mix(n.maprange(edge, .04, .55, 0, 1, True), body, rim), 'estr': n.math('ADD', .60, n.math('MULTIPLY', edge, 2.2)), 'alpha': n.maprange(n.math('ADD', f, n.math('MULTIPLY', n.math('SUBTRACT', n.noise(co, 5.0, 8, .7), .5), .55)), .52, .96, 1, .0, True)}
    m = mat('pil', pm, rough=1, spec=0)
    r = random.Random(3)
    for x, y, h, w, lean in ((-2.5, 3, 7.4, 1.15, .7), (.35, 5, 6.2, .95, .4), (2.75, 7, 4.6, .85, .25)):
        bs = []
        for i in range(44):
            t = i / 43
            R = w * (1.10 - .70 * t + .16 * math.sin(t * 9 + x)) * r.uniform(.86, 1.06)
            bs.append(ball((x + lean * t * t * 2.0 + .30 * w * math.sin(t * 6.5 + x * 3) + r.uniform(-.14, .14) * w, y + r.uniform(-.2, .2), -5.6 + (h + .3) * t), R, seg=20))
        for i in range(9):
            bs.append(ball((x + r.uniform(-1.9, 1.9), y + r.uniform(-.6, .4), -5.6 + r.uniform(-.4, .9)), r.uniform(.7, 1.25), seg=20))
        for i in range(3):      # fingers
            bs.append(tube([(x + lean * 2.0, y, -5.2 + h * .97, .42 * w), (x + lean * 2.0 + r.uniform(-.5, .3), y, -5.2 + h * 1.10 + i * .1, .22 * w), (x + lean * 2.0 + r.uniform(-.6, .3), y, -5.2 + h * 1.24 + i * .15, .05)]))
        o = fuse(bs, m, voxel=.085, smooth=2)

        def dsp(P, M):
            t = np.empty(len(P))
            for i, p in enumerate(P):
                v = Vector(p) * .95 + Vector((x * 2, 0, 0))
                t[i] = mn.fractal(v + mn.noise_vector(v * .7) * .8, .85, 2.15, 7)
            return P + M * (.34 * t)[:, None]
        displace(o, dsp)
    stars3d(330, ((-8, 8), (0, 16), (-5.5, 6)), .035, 5)
    for x, z, s in ((-4.4, 3.2, .060), (3.9, 3.6, .075), (.9, 2.6, .045), (-.9, 4.1, .055), (4.6, -.6, .04)):    # a few bright ones with diffraction spikes
        c = glow('#FFFFFF', 16); ball((x, 2, z), s, c, seg=16)
        for a in (0, 90):
            tube([(x - math.cos(rad(a)) * s * 9, 2, z - math.sin(rad(a)) * s * 9, .0008), (x, 2, z, s * .22), (x + math.cos(rad(a)) * s * 9, 2, z + math.sin(rad(a)) * s * 9, .0008)], m=glow('#BFE8FF', 7), k=6, seg=8)
    camera((0, -8.4, .1), (.15, 4, .1), 34)


def galaxy():
    """Home, from quite far away. You are the third dot from the left."""
    world_color('#010106', 1.0)
    def gal(n):
        co = n.coord('Object'); x, y, z = n.sep(co)
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
        a = n.math('ADD', n.math('ARCTAN2', y, x), n.math('MULTIPLY', n.math('LOGARITHM', n.math('ADD', r, .06), 2.718), 3.3))
        wob = n.noise(co, 1.1, 8, .62)
        arm = n.math('ADD', .5, n.math('MULTIPLY', n.math('COSINE', n.math('ADD', n.math('MULTIPLY', a, 2.0), n.math('MULTIPLY', n.math('SUBTRACT', wob, .5), 4.2))), .5))
        s = n.noise(co, 3.2, 13, .70, .5); s2 = n.noise(n.mapping(co, (1, 1, 1), (4, 1, 0)), 7.5, 10, .68)
        t = n.math('MULTIPLY', n.math('POWER', arm, 1.7), n.maprange(s, .30, .72, .15, 1.25))
        t = n.math('MULTIPLY', t, n.math('MULTIPLY', n.maprange(r, 2.4, 3.8, 1.0, .0, True), 1.25))
        core = n.math('POWER', n.maprange(r, 0, 1.7, 1, 0, True), 2.2)
        dust_ = n.math('MULTIPLY', n.maprange(s2, .50, .62, 0, .8, True), n.maprange(r, .25, .9, 0, 1, True))
        tt = n.math('MULTIPLY', t, n.math('SUBTRACT', 1.0, dust_))
        col = n.mix(core, n.ramp(tt, [(0, '#160A4A'), (.16, '#4A2FD8'), (.38, '#6FA0FF'), (.75, '#F0F4FF')]), '#FFE4B0')
        pink = n.math('MULTIPLY', n.maprange(n.noise(co, 7.0, 6, .6), .56, .66, 0, 1, True), n.maprange(arm, .5, .9, 0, 1, True))
        col = n.mix(n.math('MULTIPLY', pink, .8), col, '#FF5FA0')
        k = n.math('ADD', tt, n.math('MULTIPLY', core, 1.25))
        return {'color': '#000000', 'emit': col, 'estr': n.math('MULTIPLY', k, 2.6), 'alpha': n.maprange(k, .0, .5, 0, 1, True)}
    root = empty()
    for i, z in enumerate((-.05, 0, .05)):
        d = disk_ob(3.8, mat('gal', gal, rough=1, spec=0), 160, 16); d.location = (0, 0, z); d.parent = root
    r = random.Random(8); cs = [glow(c, 9) for c in ('#BFD8FF', '#FFFFFF', '#FFE0B0', '#FF9AC0')]
    bs = [ball((0, 0, -90), 1, m, seg=6) for m in cs]
    for i in range(5200):
        q = 3.7 * r.random() ** .72
        arm = r.randrange(2)
        a = -3.3 * math.log(q + .06) / 1.0 + arm * math.pi + r.gauss(0, .34 + .12 / (q + .2))
        o = copy(bs[r.choices((0, 1, 2, 3), (5, 3, 2 if q < 1 else .6, .6))[0]], (q * math.cos(a), q * math.sin(a), r.gauss(0, .05 + .16 * math.exp(-q * 1.6))), .0035 + .012 * r.random() ** 7); o.parent = root
    b = ball((0, 0, 0), 1, mat('blg', lambda n: {'color': '#000000', 'emit': n.ramp(n.facing(.5), [(0, '#FFFBEE'), (.35, '#FFE0A8'), (.8, '#FF9A6A')]), 'estr': n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1.0, n.facing(.5)), 3.0), 2.2), 'alpha': n.math('POWER', n.math('SUBTRACT', 1.0, n.facing(.5)), 4.5)}, rough=1, spec=0), (1.05, 1.05, .62)); b.parent = root
    root.rotation_euler = (rad(-52), rad(20), rad(0))
    stars3d(420, ((-11, 11), (5, 22), (-8, 8)), .032, 4)
    for x, y, z, s in ((-4.6, 9, 3.0, .30), (5.2, 12, -2.8, .34), (3.9, 10, 3.7, .18)):   # other people's homes
        d = disk_ob(1, mat('sg', gal, rough=1, spec=0), 64, 8); d.data.transform(Matrix.Scale(3.6, 4)); d.scale = (s * .5, s * .5, s * .5); d.location = (x, y, z); d.rotation_euler = (rad(60 + x * 9), rad(x * 20), 0)
    camera((0, -9.4, .1), (.0, 0, .02), 42)


# ---------- town and travel ----------
def portal():
    """Stop 9. The 4:15 to Somewhere Nicer."""
    sky([(0, '#2B3A5A'), (.4, '#1A2444'), (1, '#0A1024')], light=.7)
    wet = mat('rd', lambda n: {'color': '#141A2B', 'rough': n.maprange(n.noise(n.coord('Object'), .8, 6), .38, .60, .03, .35, True), 'normal': n.bump(n.noise(n.coord('Object'), 11, 6), .08, .02)}, coat=1, coatr=.03)
    box((0, 6, -.05), (40, 30, .1), wet, 0); box((0, 3.4, .06), (40, 5.2, .18), mat('pv', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 3, 8), [(.3, '#3A4260'), (.7, '#5A6484')]), 'rough': n.maprange(n.noise(n.coord('Object'), .9, 6), .4, .6, .06, .5, True)}, coat=.7), .04)
    r = random.Random(3)
    for i in range(13):
        h = r.uniform(4, 11); x = -14 + i * 2.35
        w = mat('bd', lambda n, i=i: (lambda s, fr: {'color': '#1A2140', 'emit': '#FFC878', 'estr': n.math('MULTIPLY', n.math('MULTIPLY', n.math('GREATER_THAN', n.sep(fr)[0], .72), n.math('MULTIPLY', n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', s[0], 1.7)), .38), n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', s[2], 1.3)), .42))), 1.6)})(n.sep(n.coord('Object')), (lambda q: q)(n.new('ShaderNodeTexWhiteNoise').outputs[1])), rough=.7)
        # one random number per window: feed the noise with the window's own row and column
        nt = w.node_tree; wn = next(x_ for x_ in nt.nodes if x_.type == 'TEX_WHITE_NOISE'); nn = N(nt); s = nn.sep(nn.coord('Object'))
        nt.links.new(nn.comb(nn.math('FLOOR', nn.math('MULTIPLY', s[0], 1.7)), float(i), nn.math('FLOOR', nn.math('MULTIPLY', s[2], 1.3))), wn.inputs[0])
        box((x, 15 + r.uniform(-2, 3), h / 2), (2.1, 2, h), w, .02)
    haze(11.5, '#2B4A7A', .5, 0, 8, 60, 30)
    # the door, and what is on the other side of it
    img = FIN + 'islands.png'
    st = mat('st', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 2.4, 9), [(.3, '#5A6A8C'), (.7, '#A8B8D8')]), 'normal': n.bump(n.noise(n.coord('Object'), 5, 9, .65), .6, .06)}, rough=.7)
    d = disk_ob(1.58, image_mat(img, 1.35) if os.path.exists(img) else mat('sw', lambda n: swirl(n, R=1.58)), 160, 6)
    # lay the picture on the disk (its own x and y), front to the viewer
    if os.path.exists(img):
        nt = d.data.materials[0].node_tree; nn = N(nt); s = nn.sep(nn.coord('Generated')); ti = next(x_ for x_ in nt.nodes if x_.type == 'TEX_IMAGE')
        nt.links.new(nn.comb(nn.maprange(s[0], 0, 1, .14, .89), s[1], 0.0), ti.inputs['Vector'])
    d.location = (.55, 2.6, 1.85); d.rotation_euler = (rad(90), 0, rad(-6))
    for i in range(15):
        a = TAU * i / 15
        box((.55 + 1.80 * math.cos(a) * math.cos(rad(-6)), 2.6 + 1.80 * math.cos(a) * math.sin(rad(-6)), 1.85 + 1.80 * math.sin(a)), (.42, .46, .74), st, .05, (0, 90 - math.degrees(a) + 90, -6))
    torus((.55, 2.45, 1.85), 1.55, .035, glow('#FFC27A', 9), (90, 0, -6), seg=140); torus((.55, 2.42, 1.85), 1.61, .014, glow('#FF5FA0', 8), (90, 0, -6), seg=140)
    area((.55, 2.1, 1.85), (.2, -2, .4), 2.4, 260, '#FFD0A0', shine=False)
    # petals and light coming through; rain on this side
    pe = [mat('pe', color=c, rough=.6, emit=c, estr=.4) for c in ('#FF9AC0', '#FFD0E0', '#FFE9A8')]
    for i in range(50):
        t = r.random(); ball((.4 + r.uniform(-1, 1) * (.8 + t * 1.6), 2.4 - 3.6 * t, 1.7 + r.uniform(-1, 1) * (.7 + t * .4) - t * .6), 1, pe[i % 3], (.040, .008, .026), (r.uniform(0, 360), r.uniform(0, 360), 0), 10)
    rm = mat('rn', color='#8FB0E0', rough=.1, emit='#8FB8F0', estr=.5, alpha=.5); rb = cyl((0, 0, -80), .0045, .34, rm, (3, 4, 0), bevel=0, seg=6)
    for i in range(340):
        copy(rb, (r.uniform(-6, 6), r.uniform(-3, 7), r.uniform(0, 5.4)))
    # the stop: a pole, a bench, someone with a suitcase
    mt = metal('#C8D4E8', .25)
    cyl((-2.55, 1.7, 1.45), .045, 2.8, mt); box((-2.55, 1.65, 2.75), (.92, .07, .62), mat('sg', color='#FF6A3C', rough=.3, coat=.8), .06); text('STOP 9', (-2.55, 1.60, 2.86), .21, mat('t', color='#FFFFFF', rough=.4, emit='#FFFFFF', estr=.8), (90, 0, 0), .003); text('SOMEWHERE NICER', (-2.55, 1.60, 2.62), .085, mat('t', color='#FFFFFF', rough=.4, emit='#FFFFFF', estr=.8), (90, 0, 0), .002)
    person(players, 'p_ghost', (-1.42, .95, 1.02), 28, .62)
    group([box((0, 0, .28), (.62, .24, .46), mat('sc', color='#C8642B', rough=.5, coat=.3), .05), box((0, -.125, .28), (.64, .01, .05), mat('sl', color='#5A2A14', rough=.5), 0), tube([(-.11, 0, .51, .018), (-.09, 0, .60, .018), (.09, 0, .60, .018), (.11, 0, .51, .018)], m=mat('sh', color='#5A2A14', rough=.5))], (-.62, .55, .14), (0, 0, -14))
    um = lathe([(.001, .42), (.30, .36), (.56, .20), (.72, 0), (.70, 0), (.54, .185), (.29, .34), (.001, .40)], mat('um', color='#FFD23F', rough=.35, coat=.6, sss=.2), (-1.78, .85, 2.02), seg=10, rot=(8, -14, 0)); cyl((-1.80, .85, 1.52), .014, 1.05, mt, (8, -14, 0), bevel=0)
    area((-4, -4, 5), (-1, 1, 1), 2.4, 260, '#8FB0F0', shine=False)
    camera((-.75, -6.4, 1.45), (-.35, 2, 1.72), 36, 4.5, (0, 1.6, 1.4))


def station(tall=False):
    """Wormhole Transit Authority, platform 9 and also platform 9."""
    world_color('#1A1040', .5)
    bx, bz, px = (2.62, 1.30, -.55) if tall else (0, 0, 0)   # the tall picture stacks the board over the platform
    tl = mat('tl', lambda n: (lambda s: {'color': n.mix(n.math('MAXIMUM', n.math('LESS_THAN', n.math('FRACT', n.math('MULTIPLY', s[0], 3.2)), .05), n.math('LESS_THAN', n.math('FRACT', n.math('MULTIPLY', s[2], 5.0)), .07)), '#FFF6E8', '#C8B8D8')})(n.sep(n.coord('Object'))), rough=.12, coat=1)
    box((0, 7.5, 6.2 if tall else 2.2), (26, .3, 14 if tall else 6), tl, 0); box((0, 7.32, 1.05), (26, .05, .42), mat('bd', color='#FF5F5A', rough=.2, coat=1), .01); box((0, 7.32, .62), (26, .05, .12), mat('bd', color='#2B1E6E', rough=.2, coat=1), .01)
    box((0, -1.4 if tall else 1.4, -.15), (26, 12 if tall else 6.4, .3), checks('#F4ECE0', '#B8A8D0', 1.0, .10), .02); box((0, 4.55, -.10), (26, .16, .22), mat('ye', color='#FFD23F', rough=.4), .02)
    # the tunnel mouth, where a train should be
    sw = disk_ob(1.95, mat('sw', lambda n: swirl(n, ('#FFFFFF', '#FFC890', '#C84FE0', '#1E1A8C'), 1.95, 4.0, 2.4))); sw.location = (2.6 + px, 7.1, 1.75); sw.rotation_euler = (rad(90), 0, 0)
    torus((2.6 + px, 7.1, 1.75), 2.02, .16, metal('#FFC54A', .2), (90, 0, 0), seg=140); [ball((2.6 + px + 2.02 * math.cos(a), 6.9, 1.75 + 2.02 * math.sin(a)), .06, glow('#5CF4FF', 8), seg=12) for a in [TAU * i / 20 for i in range(20)]]
    area((2.6, 6.6, 1.8), (1.5, 0, .4), 3, 520, '#E8A0F0', shine=False)
    # departures
    box((-2.65 + bx, 3.6, 3.28 + bz), (4.3, .22, 1.62), mat('bb', color='#0E0B22', rough=.85, spec=.1), .06)
    for x in (-4.4, -.9):
        cyl((x + bx, 3.6, 4.6 + bz + (1.4 if tall else 0)), .03, 4.0 if tall else 1.2, metal(), bevel=0)
    for i, (a, b, c) in enumerate((('LAST WEEK', 'ON TIME', '#7CFFB0'), ('TUESDAY', 'DELAYED', '#FFC23F'), ('HERE', 'DEPARTED', '#FF6F7A'))):
        z = 3.78 + bz - i * .48
        text(a, (-4.62 + bx, 3.46, z), .30, glow('#FFD98A', 4), (90, 0, 0), .002, 'LEFT'); text(b, (-.68 + bx, 3.46, z), .30, glow(c, 5), (90, 0, 0), .002, 'RIGHT')
    # platform life
    d = person(cast_c, 'wta', (.95, 1.7, 1.62), -6, .92)
    wd = wood(); group([box((0, 0, .48), (1.9, .52, .07), wd, .02), box((0, .24, .86), (1.9, .06, .42), wd, .02)] + [box((sx * .8, 0, .24), (.08, .46, .48), metal('#5A4A8C', .4), .01) for sx in (-1, 1)], (-2.75 - 2.4 * px, 2.6, 0), (0, 0, 6))
    person(players, 'p_cactus', (-3.15 - 2.4 * px, 2.45, 1.22), 10, .42); person(players, 'p_tricat', (-2.25 - 2.4 * px, 2.45, 1.18), -8, .46)
    group([box((0, 0, .26), (.52, .22, .44), mat('sc', color='#2FA8A0', rough=.4, coat=.4), .05), tube([(-.09, 0, .48, .016), (-.07, 0, .57, .016), (.07, 0, .57, .016), (.09, 0, .48, .016)], m=metal())], (-1.45 - 1.6 * px, 1.3 if tall else 1.7, 0), (0, 0, 22))
    for x in (() if tall else (-5, -1.6, 1.8, 5.2)):
        lathe([(.05, .22), (.34, 0), (.32, 0), (.03, .2)], mat('lm', color='#FF7A45', rough=.35, coat=.7), (x, 2.0, 4.35), seg=48); ball((x, 2.0, 4.36), .12, glow('#FFF1C8', 12), seg=20); point((x, 2.0, 4.2), 90, '#FFE4B8', .2)
    area((-3, -5, 4), (0, 2, 1), 3, 380, '#FFF1E0', shine=False)
    if tall:
        for x in (-2.0, 1.9):
            lathe([(.05, .22), (.34, 0), (.32, 0), (.03, .2)], mat('lm', color='#FF7A45', rough=.35, coat=.7), (x, 2.0, 6.15), seg=48); ball((x, 2.0, 6.16), .12, glow('#FFF1C8', 12), seg=20); point((x, 2.0, 6.0), 190, '#FFE4B8', .2); cyl((x, 2.0, 8.3), .02, 4, metal(), bevel=0)
        area((0, -4, 7), (0, 6, 4), 4, 420, '#FFE8D8', shine=False)
        camera((.1, -7.2, 2.1), (-.05, 3, 2.55), 33, 5.6, (0, 1.8, 1.4))
    else:
        camera((-.75, -5.9, 1.75), (-.55, 3, 1.72), 32, 5.6, (0, 1.8, 1.4))


def rocketlot():
    """Gleeb's Used Rockets. One careful owner. Several careless ones."""
    sky([(0, '#FFE0A0'), (.14, '#FFA86F'), (.38, '#E8608C'), (.7, '#6A3FA8'), (1, '#1E1E6E')], stars=.7, light=.95, sun=((.35, .9, .18), '#FFF6D8', 120))
    planet((-7, 40, 13), 5.0, ('#FFD9B0', '#F2A07A', '#FFF6E8'), 'gas', '#FFE0C0', (18, 18, 0), seed=7.1, sun_dir=(.7, -.6, .1), emit=.4, ring=dict(rot=(74, 16, 0)))
    g = mat('ast', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 3, 9), [(.3, '#7A4A5A'), (.7, '#B87F7A')]), 'normal': n.bump(n.noise(n.coord('Object'), 12, 8, .65), .3, .03)}, rough=.7, coat=.1)
    box((0, 10, -.05), (60, 50, .1), g, 0)
    for i in range(9):
        box((-6 + i * 1.7, 3.6, .012), (.07, 3.0, .012), mat('ln', color='#FFF6E0', rough=.6), 0)
    wh = mat('w', color='#FFFFFF', rough=.2, coat=.9)

    def rocket(loc, a, b, s=1, rz=0, dent=0):
        ra, rb = mat('ra', color=a, rough=.2, coat=1), mat('rb', color=b, rough=.2, coat=1)
        o = [lathe([(.001, 3.25), (.10, 3.05), (.30, 2.55), (.46, 1.95), (.52, 1.35), (.47, .75), (.36, .45), (.30, .42), (.001, .42)], ra, seg=80), lathe([(.001, 3.27), (.105, 3.05), (.315, 2.53), (.30, 2.53), (.001, 3.2)], rb, seg=80), torus((0, 0, 1.0), .515, .035, rb), lathe([(.20, .42), (.32, .16), (.30, .15), (.18, .42)], metal('#8F98A8', .3), seg=48),
             torus((0, -.50, 1.78), .19, .045, metal('#FFC54A', .2), (82, 0, 0), seg=48), ball((0, -.47, 1.78), 1, mat('gl', color='#1E3A6E', rough=.03, coat=1, emit='#5CC8FF', estr=.35), (.18, .06, .18))]
        for k in range(3):
            an = rad(-90 + k * 120)
            f = tube([(.38 * math.cos(an), .38 * math.sin(an), .95, .06), (.80 * math.cos(an), .80 * math.sin(an), .62, .075), (.92 * math.cos(an), .92 * math.sin(an), .12, .065), (.95 * math.cos(an), .95 * math.sin(an), .03, .05)], m=rb); o.append(f)
            o.append(tube([(.40 * math.cos(an), .40 * math.sin(an), .60, .05), (.72 * math.cos(an), .72 * math.sin(an), .42, .05), (.92 * math.cos(an), .92 * math.sin(an), .10, .05)], m=rb))
        return group(o, loc, (0, dent, rz), s)
    rocket((-3.2, 3.2, 0), '#FF5F5A', '#FFF1D8', 1.05, 12); rocket((1.05, 4.9, 0), '#2FB8C8', '#FFC21F', 1.04, -10, 4); rocket((4.35, 3.4, 0), '#FFC21F', '#7A4FE8', .95, -20); rocket((-6.4, 7, 0), '#7CD85F', '#FFFFFF', 1.1, 0); rocket((7.0, 7.6, 0), '#FF8FC0', '#5A2BC8', 1.15, 10, -7)
    for x, y, z, t, c in ((-3.2, 1.95, .82, '5 TEETH', '#E8323F'), (.75, 3.35, .82, 'RUNS*', '#2B4FE8'), (4.3, 2.2, .78, 'FREE?', '#1FA85F')):
        group([box((0, 0, 0), (1.12, .05, .50), wh, .03), text(t, (0, -.032, 0), .235, mat('t', color=c, rough=.5), (90, 0, 0), .003), box((0, .06, -.5), (.06, .04, .7), wood(), .01)], (x, y, z), (-10, 0, 0))
    fl = ['#FF5F5A', '#FFD23F', '#5CE1FF', '#7CF08A', '#FF8FD0']
    for z0, y0 in ((6.9, 9.6), (5.35, 2.6)):
        pts = [(-9 + 18 * k / 30, y0, z0 - .55 * abs(math.sin(math.pi * k / 7.5)), .012) for k in range(31)]
        tube(pts, m=mat('st', color='#FFFFFF', rough=.6), k=2, seg=6)
        for k in range(1, 30):
            p = pts[k]; plate([(-.16, 0), (.16, 0), (0, -.38)], .012, mat('fl', color=fl[k % 5], rough=.6, sss=.3), (p[0], p[1], p[2]), (r_ := (k * 37) % 23 - 11, 0, 0), .003)
    box((1.9, 8.6, 5.25), (7.6, .3, 1.7), mat('sb', color='#2A1660', rough=.3, coat=.8), .15); neon_text("GLEEB'S", (1.9, 8.42, 5.65), .72, '#FFD23F', 6); neon_text('USED ROCKETS', (1.9, 8.42, 4.92), .56, '#FF5FA0', 7)
    for k in range(26):
        ball((-1.75 + k * .292, 8.40, 6.02), .06, glow('#FFF1C8', 9 if k % 2 else 3), seg=10); ball((-1.75 + k * .292, 8.40, 4.48), .06, glow('#FFF1C8', 3 if k % 2 else 9), seg=10)
    for x in (-1.2, 5.0):
        cyl((x, 8.7, 2.3), .12, 4.6, metal())
    person(cast_c, 'gleeb', (-1.05, .15, 1.30), 10, .80)
    for (x, y) in ((-1.05, .2),):
        fuse([tube([(-.45 + x, y, .75, .17), (-.48 + x, y, .12, .15)]), tube([(.45 + x, y, .75, .17), (.48 + x, y, .12, .15)])], mat('pt', color='#5A3A8C', rough=.7), voxel=.04, smooth=3); [ball((x + s * .48, y - .10, .08), 1, mat('sh', color='#FFFFFF', rough=.2, coat=1), (.17, .27, .10)) for s in (-1, 1)]
    sun((-.35, .82, -.32), 1.2, '#FFD0A0', 2); sun((.45, .55, -.62), 2.6, '#FFE9D0', 2); area((-4, -5, 4), (0, 1, 1), 2.5, 260, '#FFE4E8', shine=False)
    camera((.55, -6.6, 1.55), (.25, 4, 1.98), 32, 5.6, (-.6, .8, 1.4))


# ---------- other rooms ----------
def tvwall():
    """Everything is on. Somebody has the Remote."""
    world_color('#0A0618', .5)
    names = ['gleeb', 'islands', 'soup', 'edna', 'donut', 'gill', 'whale', 'fib', 'singularity', 'p_octo', 'zib', 'market', 'jar', 'hayley', 'giant', 'wub', 'coffee', 'trip', 'fenn', 'desert', 'blorp', 'mushrooms', 'doug', 'vanta', 'nebula']
    r = random.Random(6); k = 0
    wm = [wood('#4A2412', '#9A5A30'), mat('c1', color='#E8E0D0', rough=.4, coat=.3), mat('c2', color='#E8524F', rough=.3, coat=.6), mat('c3', color='#2FA8A0', rough=.3, coat=.6), mat('c4', color='#2A2540', rough=.35, coat=.5), mat('c5', color='#F2B03F', rough=.3, coat=.6)]
    for row in range(4):
        x = -4.7 + r.uniform(-.2, .2)
        while x < 4.6:
            w = r.uniform(1.25, 1.75); h = 1.28
            cx = x + w / 2; cz = -2.35 + row * 1.36
            dz = r.uniform(-.02, .02); rz, ry = r.uniform(-6, 6), r.uniform(-1.6, 1.6)
            m = wm[r.randrange(6)]
            o = [box((0, .35, 0), (w, 1.1, h), m, .09, seg=5), box((-.10 * w, -.215, .02), (w * .74, .10, h * .82), mat('bz', color='#100C1C', rough=.25, coat=.7), .08, seg=5)]
            nm = names[k % len(names)]; k += 1
            f = FIN + nm + '.png'
            s = ball((-.10 * w, -.245, .02), 1, None, (w * .335, .075, h * .36), seg=48)
            q = r.random()
            if os.path.exists(f) and q > .10:
                sm = image_mat(f, 1.75, .05)
            else:
                sm = mat('stat', lambda n: (lambda v: {'color': '#000000', 'emit': n.comb(v, v, n.math('MULTIPLY', v, 1.12)), 'estr': 1.5})(n.sep(n.new('ShaderNodeTexWhiteNoise').outputs[1])[0]), rough=.05, coat=1)
                nt = sm.node_tree; nn = N(nt); wn = next(x_ for x_ in nt.nodes if x_.type == 'TEX_WHITE_NOISE')
                nt.links.new(nn.vmath('FLOOR', nn.vmath('MULTIPLY', nn.coord('Generated'), (64.0, 0.0, 48.0))), wn.inputs[0])
            s.data.materials.append(sm); o.append(s)
            o += [cyl((w * .375, -.235, .30 - i * .20), .062, .07, metal('#E8C15A'), (90, 0, 0), bevel=.012, seg=24) for i in range(2)] + [box((w * .375, -.215, -.32), (w * .14, .04, .34), mat('sp', color='#1A1428', rough=.9), .02)]
            if row == 3:
                o += [tube([(0, .3, h / 2, .012), (sx * .34, .3, h / 2 + .62, .008)], m=metal()) for sx in (-1, 1)]
            group(o, (cx, r.uniform(-.08, .08), cz + dz), (0, ry, rz)); x += w + .05
    box((0, 1, -3.12), (20, 8, .2), mat('fl', color='#120C22', rough=.08, coat=1), .01)
    for i in range(16):     # cables
        x0 = r.uniform(-4.5, 4.5); tube([(x0, -.35, -3.0, .025), (x0 + r.uniform(-.6, .6), -1.0, -2.99, .025), (x0 + r.uniform(-1.2, 1.2), -1.8, -2.99, .025), (x0 + r.uniform(-1.8, 1.8), -3.2, -2.99, .025)], m=mat('cb', color=r.choice(['#1A1428', '#E8323F', '#2B2540', '#F2B03F']), rough=.5))
    d = cast_c.remote()
    group([o for o in d['all'] if o and o.parent is None and o not in d['shards']], (.35, -2.6, -.15), (0, 0, 0), .62)
    for s in d['shards']:
        s.location = (s.location.x * .85 + .3, -2.4 + s.location.y * .3, s.location.z * .85); s.scale = (.6, .6, .6)
    point((.35, -3.2, .5), 45, '#FF3D81', .3); area((-3, -6, 3), (0, -2, 0), 2, 200, '#C8B8FF', shine=False); area((3.5, -2.4, 2.5), (.3, -2.6, 0), 1.2, 160, '#5CE1FF')
    camera((.0, -9.0, .1), (0, 0, -.30), 38, 3.2, (.3, -2.7, 0))


def spaghetti():
    """The Special. It serves itself. It serves itself from you."""
    world_color('#1A0E2A', .5)
    cl = mat('cl', lambda n: (lambda s: {'color': n.mix(n.math('MULTIPLY', n.math('ADD', n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', s[0], 1.7)), .5), n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', s[1], 1.7)), .5)), .5), '#FFFFFF', '#E8203F')})(n.sep(n.coord('Object'))), rough=.8, sheen=.5)
    box((0, 1, -.10), (14, 7.5, .2), cl, .04)
    pl = lathe([(.001, .03), (1.1, .03), (1.5, .12), (1.95, .30), (2.0, .32), (1.96, .25), (1.45, .04), (.001, 0)], mat('pl', color='#FFFFFF', rough=.12, coat=1), seg=160); torus((0, 0, .27), 1.86, .022, mat('rm', color='#2B4FE8', rough=.3, coat=1), seg=160, rseg=8)
    bh = blackhole((.55, .2, 3.05), .46, (20, -16, 0), 1.0, outer=2.5)
    nd = mat('nd', color='#FFD98A', rough=.22, sss=.5, sscale=.05, coat=.8)
    r = random.Random(4)
    for i in range(90):     # the heap
        a = r.uniform(0, TAU); q = r.uniform(.1, .95); c = Vector((q * math.cos(a) * .7, q * math.sin(a) * .7, 0)); R = r.uniform(.22, .55); ph = r.uniform(0, TAU); tl = r.uniform(-.5, .5)
        pts = []
        for k in range(9):
            b = ph + k * .62
            p = c + Vector((R * math.cos(b), R * math.sin(b), 0)); d_ = p.xy.length
            pts.append((p.x, p.y, .18 + .62 * math.exp(-(d_ / .72) ** 2) * r.uniform(.75, 1.05) + tl * .10 * math.sin(b), .042))
        tube(pts, m=nd, k=5, seg=10, cap=False)
    for i in range(34):     # the strands that have already decided
        a = TAU * i / 34 + r.uniform(-.1, .1); q = r.uniform(.10, .85); pts = []
        for k in range(15):
            t = k / 14
            rad_ = q * (1 - t) ** 1.25 + .40 * math.sin(math.pi * min(1, t * 1.02)) ** 2 * (1 - t) + .40 * t
            an = a + 4.6 * t ** 1.6
            pts.append((.55 * t ** 1.3 + rad_ * math.cos(an), .2 * t + rad_ * math.sin(an) * (1 - .55 * t), .55 + 2.45 * t ** .92, .042 * (1 - .72 * t)))
        tube(pts, m=nd, k=5, seg=10, cap=False)
    sc = mat('sc', color='#D9240F', rough=.15, coat=1, sss=.3, sscale=.1); fuse([ball((r.uniform(-.35, .35), r.uniform(-.35, .35), .74 + r.uniform(-.03, .05)), r.uniform(.16, .26), scale=(1, 1, .5)) for _ in range(9)], sc, voxel=.03, smooth=4)
    mb = mat('mb', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 4, 8), [(.3, '#4A1E0E'), (.7, '#8C4522')]), 'normal': n.bump(n.noise(n.coord('Object'), 6, 9, .7), .8, .08)}, rough=.4, coat=.6)
    for x, y, z, s in ((-.55, -.45, .72, .22), (.48, -.55, .66, .20), (1.35, -.35, 2.55, .17), (-.35, -.2, 3.45, .13), (-.05, -.65, 2.15, .15)):
        ball((x, y, z), s, mb, seg=40)
    lf = mat('lf', color='#3FB84F', rough=.35, sss=.3, coat=.4); [ball((x, y, z), 1, lf, (.15, .07, .02), ro, 20) for x, y, z, ro in ((-.05, -.5, .98, (10, 20, 30)), (.12, -.42, 1.0, (-10, -10, -40)), (.95, -.5, 1.75, (40, 30, 0)))]
    fk = metal('#F0F4FA', .08)      # a fork, bending toward the inevitable
    fork = [tube([(-2.75, -.5, .05, .05), (-2.70, -.45, .75, .042), (-2.45, -.35, 1.45, .04), (-1.95, -.20, 1.98, .06)], m=fk)] + [tube([(-1.95, -.20 + dy, 1.98, .022), (-1.62, -.12 + dy, 2.28, .018), (-1.28, -.05 + dy * .8, 2.44, .012)], m=fk) for dy in (-.09, -.03, .03, .09)]
    # candle and glass, leaning in
    cd = [cyl((2.75, .9, .55), .16, 1.0, mat('cn', color='#FFF6E0', rough=.4, sss=.6), bevel=.03), tube([(2.75, .9, 1.05, .06), (2.62, .87, 1.28, .075), (2.36, .8, 1.52, .005)], m=mat('fm', lambda n: {'color': '#000000', 'emit': '#FFC24F', 'estr': 8.0}))]; point((2.6, .7, 1.4), 60, '#FFB45A', .08)
    lathe([(.001, 0), (.34, 0), (.35, .03), (.05, .07), (.04, .62), (.12, .72), (.34, .95), (.40, 1.30), (.36, 1.62), (.34, 1.62), (.37, 1.3), (.31, .98), (.001, .76)], thin('#FFFFFF', 1.2, .25), (-3.2, 1.3, 0), rot=(0, 7, 0), seg=80); lathe([(.001, .78), (.30, .98), (.36, 1.22), (.001, 1.22)], mat('wn', color='#8C0F2E', rough=.05, coat=1, emit='#8C0F2E', estr=.15), (-3.2, 1.3, 0), rot=(0, 7, 0), seg=60)
    backdrop('#6A1E4A', '#0E0820', y=8, size=16, center=(.03, .16), radius=.5, seed=5)
    for i in range(26):
        ball((r.uniform(-8, 8), r.uniform(5.5, 7.5), r.uniform(1, 7)), r.uniform(.07, .2), glow(r.choice(['#FF9A5A', '#FF5F8A', '#FFD27A', '#8F7AFF']), r.uniform(2, 6)), seg=14)
    area((-4, -4.5, 5), (0, 0, 1), 2.2, 720, '#FFF1DE'); area((4.5, 3, 3.5), (0, 0, 1.4), 2, 800, '#FF8A5A'); area((-4.5, 3, 2), (0, 0, 1.4), 2, 520, '#8F9CFF')
    camera((.25, -7.4, 2.75), (.05, 0, 1.60), 41, 3.6, (0, -.5, 1.4))


def void():
    """A void, by Countess Vanta. Before: nothing. After: nothing, but with intent."""
    world_color('#050310', .5)
    fl = box((0, 6, -.05), (40, 34, .1), mat('fl', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), .7, 11, .68, 2.2), [(.44, '#07050F'), (.5, '#3A2F6A'), (.54, '#07050F')])}, rough=.03, coat=1), 0)
    def gal(n):
        co = n.coord('Object')
        w = n.noise(co, .55, 11, .64, 1.1)
        x, y, z = n.sep(co)
        fold = n.math('ADD', .75, n.math('MULTIPLY', n.math('SINE', n.math('MULTIPLY', x, 7.5)), .35))
        c = n.ramp(w, [(.30, '#0A0628'), (.44, '#3A1F9E'), (.55, '#D93FA8'), (.66, '#FFB37A'), (.78, '#FFF0D0')])
        v = n.voronoi(co, 5.5); q = n.sep(n.voronoi(co, 5.5, out='Color'))
        s = n.math('MULTIPLY', n.math('LESS_THAN', v, n.math('ADD', .015, n.math('MULTIPLY', n.math('POWER', q[0], 6.0), .11))), n.math('GREATER_THAN', q[1], .4))
        return {'color': '#05030F', 'emit': n.mix(s, c, '#FFFFFF'), 'estr': n.math('MULTIPLY', fold, n.math('ADD', .85, n.math('MULTIPLY', s, 4.0)))}
    gm = mat('gal', gal, rough=.45, sheen=.6)
    for s in (-1, 1):       # curtains of actual sky
        vs, fs = [], []; K, J = 120, 30
        for i in range(K + 1):
            t = i / K; x = s * (1.45 + 4.2 * t)
            for j in range(J + 1):
                z = 6.2 * j / J; pinch = 1 - .42 * math.exp(-((z - 2.0) / 1.0) ** 2)
                xx = s * (1.45 + 4.2 * (1 - (1 - t) * 1.0)) if False else s * (5.65 - (4.2 * (1 - t)) * pinch)
                vs.append((xx, 7.2 + .22 * math.sin(t * 42) * (.6 + .4 * (1 - z / 6.2)), z))
        for i in range(K):
            for j in range(J):
                a = i * (J + 1) + j; fs.append((a, a + J + 1, a + J + 2, a + 1))
        mesh_ob('curt', vs, fs, gm); torus((s * 3.95, 7.0, 2.0), .62, .055, metal('#FFC54A', .15), (90, 0, 0), scale=(1.0, 1.0, .5) if False else (1, .35, 1))
    cyl((0, 7.1, 6.25), .06, 13, metal('#FFC54A', .15), (0, 90, 0))
    # one chair, doing a lot
    gold = metal('#FFC54A', .14); vel = mat('vel', color='#C81F5A', rough=.8, sheen=1, sheenr=.3)
    ch = [fuse([box((0, 0, .98), (1.05, .95, .22), bevel=.10)], vel, voxel=.035, smooth=5), fuse([ball((0, .42, 2.05), .52, scale=(1, .20, 1.45)), box((0, .42, 1.55), (.95, .18, .8), bevel=.08)], vel, voxel=.035, smooth=5)]
    ch += [tube([(-.52, .46, 1.15, .045), (-.60, .47, 1.9, .045), (-.42, .48, 2.62, .05), (0, .48, 2.90, .06), (.42, .48, 2.62, .05), (.60, .47, 1.9, .045), (.52, .46, 1.15, .045)], m=gold), ball((0, .48, 2.98), .12, gold)]
    ch += [tube([(sx * .46, sy * .40, .92, .055), (sx * .52, sy * .44, .50, .045), (sx * .48, sy * .42, .20, .03), (sx * .56, sy * .48, .04, .045)], m=gold) for sx in (-1, 1) for sy in (-1, 1)] + [tube([(sx * .52, .40, 1.62, .04), (sx * .66, .0, 1.62, .05), (sx * .62, -.42, 1.54, .06), (sx * .54, -.36, 1.05, .04)], m=gold) for sx in (-1, 1)] + [torus((0, 0, .86), .60, .03, gold, scale=(.92, .84, 1))]
    group(ch, (.0, 3.0, 0), (0, 0, -20), 1.05)
    # a chandelier of small stars
    cz = 4.55
    cyl((0, 3.2, 5.9), .015, 2.4, gold, bevel=0)
    for R, z, k, c in ((1.25, 0, 22, '#FFE9C8'), (.85, .38, 15, '#FFFFFF'), (.45, .70, 9, '#FFD0F0'), (.55, -.34, 11, '#C8E8FF'), (.22, -.62, 5, '#FFFFFF')):
        torus((0, 3.2, cz + z), R, .014, gold, seg=100, rseg=8)
        for i in range(k):
            a = TAU * i / k; ball((R * math.cos(a), 3.2 + R * math.sin(a), cz + z - .08), .040, glow(c, 11), seg=12); tube([(R * math.cos(a), 3.2 + R * math.sin(a), cz + z - .10, .008), (R * math.cos(a), 3.2 + R * math.sin(a), cz + z - .32 - .1 * (i % 2), .014)], m=mat('cr', color='#E8F4FF', rough=0, emit='#C8E0FF', estr=.6), k=2, seg=6)
    point((0, 3.2, cz - .1), 210, '#FFE4C8', .8)
    lathe([(.001, 0), (.34, 0), (.38, .05), (.16, .30), (.12, .62), (.30, 1.0), (.34, 1.3), (.20, 1.52), (.24, 1.62), (.001, 1.5)], mat('vs', color='#0A0714', rough=.06, coat=1, film=430), (-2.35, 3.2, 0), seg=100)
    for i in range(7):      # flowers that are only outlines
        a = TAU * i / 7; tube([(-2.35, 3.2, 1.5, .012), (-2.35 + .25 * math.cos(a), 3.2 + .2 * math.sin(a), 2.1, .010), (-2.35 + .62 * math.cos(a), 3.2 + .4 * math.sin(a), 2.55 + .2 * (i % 3), .008)], m=glow('#FF8FD0', 3.5), k=6, seg=6); torus((-2.35 + .62 * math.cos(a), 3.2 + .4 * math.sin(a), 2.62 + .2 * (i % 3)), .13, .012, glow('#FF8FD0', 6), (70, a * 40, 0), seg=30, rseg=8)
    ball((2.45, 3.6, .52), .52, mat('orb', color='#FFFFFF', metal=1, rough=.02), seg=80)
    area((-3.6, -2.4, 4.6), (0, 3, 1.3), 1.6, 420, '#FFE4F0', shine=False); area((4, 5.6, 3), (0, 3, 1.4), 1.4, 420, '#8F9CFF', shine=False)
    camera((.45, -5.2, 1.65), (.02, 3, 2.18), 36)


def rave():
    """DJ Wub-9 at the Mitochondria. Capacity: yes."""
    world_color('#0A0420', .5)
    box((0, 6, -.05), (30, 24, .1), mat('fl', color='#120828', rough=.10, coat=1), 0)
    bt = [box((0, 5.2, .85), (4.4, 1.1, 1.3), mat('bt', color='#1A1030', rough=.25, coat=.8), .10)]
    cs = ['#3FF0FF', '#FF4FD8', '#FFD23F', '#8A6BFF']
    for i in range(20):
        for j in range(5):
            h = .5 + .5 * math.sin(i * .9) * math.cos(i * .37)
            if j / 5 < h + .15:
                box((-1.95 + i * .205, 4.62, .42 + j * .205), (.15, .03, .13), glow(cs[(i // 5) % 4], 5), .01)
    for sx in (-1, 1):
        cyl((sx * 1.25, 5.1, 1.56), .42, .07, mat('dk', color='#0E0B1A', rough=.15, coat=1), bevel=.01); cyl((sx * 1.25, 5.1, 1.61), .13, .02, glow('#FF8A3C', 3), bevel=0)
    d = person(cast_b, 'wub', (0, 5.6, 3.0), 0, .95)
    for sx in (-1, 1):
        for k in range(3):
            box((sx * 3.45, 5.8, .75 + k * 1.45), (1.5, 1.1, 1.38), mat('spk', color='#17122A', rough=.5), .06); cyl((sx * 3.45, 5.22, .72 + k * 1.45), .52, .08, mat('cn', color='#2A2348', rough=.35, coat=.6), (90, 0, 0)); torus((sx * 3.45, 5.18, .72 + k * 1.45), .52, .03, glow(cs[(k + (sx > 0)) % 4], 6), (90, 0, 0), seg=60)
    # a planet as the mirror ball
    mb = mat('mb', lambda n: (lambda q: {'normal': n.bump(q, .9, .05), 'emit': n.new('ShaderNodeTexWhiteNoise').outputs[1], 'estr': .0})(n.voronoi(n.coord('Object'), 9, feature='DISTANCE_TO_EDGE', rand=.15)), color='#E8F0FF', metal=1, rough=.05)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=44, v_segments=22, radius=1); mo = bm_ob('mb', bm, metal('#F0F4FF', .04), smooth=False); mo.location = (0, 6.6, 6.2); mo.scale = (.95, .95, .95); mo.rotation_euler = (rad(16), 0, 0)
    ringdisk((0, 6.6, 6.2), 1.25, 2.0, ('#FF8FD8', '#5A3FE8', '#C8F4FF'), (72, 14, 0), 1.5, .9, emit=.9)
    r = random.Random(9)
    for i in range(18):     # lasers
        c = cs[i % 4]; a = rad(-70 + 140 * i / 17)
        p0 = Vector((-3.4 if i % 2 else 3.4, 6.2, 5.3)); d_ = Vector((math.sin(a) * 1.1, -.9, -.55 + .55 * math.cos(i * 1.7))).normalized()
        tube([tuple(p0) + (.012,), tuple(p0 + d_ * 11) + (.012,)], m=glow(c, 10), k=2, seg=6)
    for i in range(6):
        x = -5 + i * 2.0
        cyl((x, 7.5, 4.3), .06, 8.6, mat('bm', lambda n, c=cs[i % 4]: {'color': '#000000', 'emit': c, 'estr': 1.8, 'alpha': n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1.0, n.facing(.5)), 2.0), n.maprange(n.sep(n.coord('Object'))[2], -4.3, 4.3, .02, .34))}, rough=1, spec=0), (180, (i - 2.5) * 11, 0), r2=1.15, bevel=0, cap=False)
    # the crowd, from behind
    sil = mat('sil', color='#150C2E', rough=.6, sheen=.8, sheent=lin('#FF5FD0'))
    sh = []
    for i in range(4):
        b = [ball((0, 0, 0), .36, scale=(1, .9, 1.05)), ball((0, 0, -.62), .42, scale=(1.1, .8, 1.2))]
        if i == 0: b += [tube([(.12 * s, 0, .3, .05), (.20 * s, 0, .62, .04), (.22 * s, 0, .74, .08)]) for s in (-1, 1)]
        if i == 1: b += [tube([(.22 * s, 0, .22, .12), (.42 * s, 0, .55, .02)]) for s in (-1, 1)]
        if i == 2: b += [tube([(0, 0, .3, .10), (.05, 0, .75, .09), (0, 0, .88, .14)])]
        if i == 3: b += [ball((.24 * s, 0, .32), .17) for s in (-1, 1)]
        b += [tube([(s * .36, 0, -.45, .10), (s * .62, -.02, .10, .08), (s * .50, -.02, .62 + .2 * (i % 2), .09)]) for s in ((-1, 1) if i % 2 else (1,))]
        sh.append(fuse(b, sil, voxel=.05, smooth=4))
    for i in range(64):
        y = r.uniform(-1.6, 3.6); copy(sh[i % 4], (r.uniform(-1, 1) * (2.6 + (y + 4) * .42), y, .82 + r.uniform(-.12, .22)), r.uniform(.72, 1.0), (0, r.uniform(-9, 9), r.uniform(-25, 25)))
    for o in sh:
        o.location = (0, 0, -80)
    dust(160, ((-4, 4), (-1, 7), (.8, 5.5)), '#FFFFFF', .012, 8, 4)
    haze(7.8, '#7A2BC8', .55, 0, 9, 40, 30); haze(3.9, '#4F2BD8', .10, 0, 5, 40, 30)
    area((0, 3.2, 6.5), (0, 5.4, 2.5), 2, 620, '#E8C8FF', shine=False); area((-4, 7.5, 4), (0, 2, 1), 2.4, 900, '#FF4FD8', shine=False); area((4, 7.5, 4), (0, 2, 1), 2.4, 900, '#3FF0FF', shine=False)
    camera((.1, -5.6, 1.95), (0, 5, 2.75), 31)


def poster(tall=False):
    """Captain Brock Versus the Moon (the Moon won)."""
    def rays(n):
        x, y, z = n.sep(n.coord('Object'))
        a = n.math('ARCTAN2', n.math('SUBTRACT', z, .2), x)
        s = n.math('GREATER_THAN', n.math('SINE', n.math('MULTIPLY', a, 13.0)), 0.0)
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', z, z)))
        return {'color': '#000000', 'emit': n.mix(n.maprange(r, 1.2, 6.5, 0, 1, True), n.mix(s, '#FFE27A', '#FFC23A'), n.mix(s, '#FF7A3C', '#E8402B')), 'estr': .95}
    b = mesh_ob('bd', [(-14, 0, -14), (14, 0, -14), (14, 0, 14), (-14, 0, 14)], [(0, 1, 2, 3)], mat('rays', rays, rough=1, spec=0), False); b.location = (0, 6, 0); world_color('#FFB06A', .35)
    # the Moon, furious
    mm = mat('mn', lambda n: (lambda v: {'color': n.mix(n.maprange(v, .12, .24, 0, 1, True), '#9AA0C0', '#E8ECFA'), 'normal': n.bump(n.math('ADD', n.maprange(v, .10, .26, 0, 1, True), n.math('MULTIPLY', n.noise(n.coord('Object'), 9, 8), .3)), .8, .08)})(n.voronoi(n.vmath('ADD', n.coord('Object'), n.vmath('MULTIPLY', n.noise(n.coord('Object'), 2, 3, out=1), (.2, .2, .2))), 3.0)), rough=.75)
    M = ball((2.25, 3.0, 1.45), 1.42, mm, seg=96)
    e = eye_mat(iris='#E8323F', iris2='#FFB05A', pupil=.30, iris_r=.52); l = mat('ml', color='#B8BEDC', rough=.7)
    eye((1.72, 1.80, 1.72), .30, (-.30, -1, -.25), e, l, top=14, bottom=50, tilt=-16); eye((2.55, 1.74, 1.72), .30, (-.45, -1, -.25), e, l, top=14, bottom=50, tilt=16)
    mouth(M, (2.10, 1.68, .95), .42, .16, .28, teeth=(5, 5, False), smile=-.35, tongue=None, tooth_h=.4)
    d = person(cast_b, 'brock', (-1.0, -.15, -.38), 14, 1.05)
    # cape
    cp = mat('cp', color='#E8203F', rough=.55, sheen=.6, coat=.15); vs, fs = [], []; K, J = 50, 40
    for i in range(K + 1):
        u = i / K
        for j in range(J + 1):
            v = j / J
            vs.append((-1.75 - 2.4 * v + (u - .5) * (.9 + 1.7 * v), .75 + .5 * v + .24 * math.sin(u * 14 + v * 5) * v, -1.15 + 1.6 * v + (u - .5) * (1.2 + 1.5 * v) + .22 * math.sin(v * 7 + u * 3) * v))
    for i in range(K):
        for j in range(J):
            a = i * (J + 1) + j; fs.append((a, a + J + 1, a + J + 2, a + 1))
    c = mesh_ob('cape', vs, fs, cp); sd = c.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .03
    # saucers, booms
    for x, y, z, s, ro in ((.55, 3.4, 2.75, .42, (0, 14, 0)), (-3.3, 4.2, 2.6, .5, (0, -12, 0)), (3.5, 1.6, -.55, .36, (0, 18, 0))):
        group([lathe([(.001, .16), (.42, .12), (.98, 0), (1.0, -.04), (.5, -.16), (.001, -.18)], metal('#7FD8C8', .2), seg=64), ball((0, 0, .18), .40, mat('dm', color='#FFD0F0', rough=.05, coat=1, emit='#FF8FD0', estr=.35), (1, 1, .8))] + [ball((.72 * math.cos(a), .72 * math.sin(a), .03), .06, glow('#FFE27A', 7), seg=12) for a in [TAU * i / 8 for i in range(8)]], (x, y, z), ro, s)
    r = random.Random(3); fm = mat('bm', lambda n: {'color': '#000000', 'emit': n.ramp(n.math('ADD', n.math('SUBTRACT', 1.0, n.facing(.4)), n.math('MULTIPLY', n.math('SUBTRACT', n.noise(n.coord('Object'), 3, 6), .5), .8)), [(.1, '#8C1A0E'), (.4, '#FF6A1E'), (.75, '#FFD23F'), (1, '#FFFBE0')]), 'estr': 1.5}, rough=1)
    for x, y, z, s in ((-3.2, 3.2, .55, .55), (3.35, 2.2, -1.35, .5), (.9, 4.4, .25, .45)):
        fuse([ball((x + r.uniform(-1, 1) * s, y + r.uniform(-.4, .4) * s, z + r.uniform(-1, 1) * s), r.uniform(.35, .75) * s) for _ in range(12)], fm, voxel=.05, smooth=2)
    y0 = mat('t1', color='#FFFFFF', rough=.25, coat=.8, emit='#FFFFFF', estr=.25); s0 = mat('t2', color='#2A0F5A', rough=.4)
    g0 = mat('t3', color='#FFD23F', rough=.25, coat=.8, emit='#FFC21F', estr=.3)
    for t, x, z, s, m in ((('CAPTAIN', .36, -1.46, .64, y0), ('BROCK', .36, -2.15, .90, y0), ('VERSUS THE MOON', .36, -2.60, .30, g0)) if tall else (('CAPTAIN BROCK', .0, -1.60, .72, y0), ('VERSUS THE MOON', .0, -2.20, .52, g0))):
        text(t, (x, -1.35, z), s, m, (90, 0, 0), .06, bevel=.012); text(t, (x + .045, -1.22, z - .05), s, s0, (90, 0, 0), .05, bevel=.03)
    area((-3.5, -5, 4), (-.5, 0, 0), 2.2, 820, '#FFF6E8'); area((4.5, 2, 3), (0, 0, 0), 2, 800, '#FFD27A'); area((-4.5, 2.5, 1), (0, 0, 0), 2, 800, '#5CE1FF'); area((1, -4, 1), (2.2, 2.6, 1.4), 2, 260, '#C8D8FF')
    if tall:
        camera((.45, -9.7, -.75), (.45, 0, -1.50), 37)
    else:
        camera((0, -9.7, -.12), (.0, 0, -.22), 46)


def clones():
    """Hiring season at Thaddeus Prime. The interviews are going very well."""
    world_color('#0E1A2A', .6)
    box((0, 6, -2.35), (30, 24, .1), mat('fl', color='#1A2A3E', rough=.08, coat=1), 0); box((0, 9, 2), (30, .2, 10), mat('wl', lambda n: (lambda s: {'color': n.mix(n.math('LESS_THAN', n.math('FRACT', n.math('MULTIPLY', s[0], .55)), .02), '#22384F', '#0A1420')})(n.sep(n.coord('Object'))), rough=.4, metal=.4), 0)
    gm = thin('#E8FFF4', .8, .16, '#A8F0D0'); mt = metal('#D8E4F0', .2)
    for i, (x, y, v) in enumerate(((-3.55, 3.4, 1), (-1.25, 2.9, 0), (1.25, 2.9, 2), (3.55, 3.4, 0), (-2.5, 6.6, 0), (0, 6.6, 1), (2.5, 6.6, 0), (-5.2, 6.8, 2), (5.2, 6.8, 1))):
        root, A = cast_c._thad(x, y, .80, v); root.location = (x, y, -.30 + .10 * math.sin(i * 2.1)); root.rotation_euler = (0, 0, rad(-x * 4))
        c = cyl((x, y, .15), 1.03, 3.7, gm, bevel=0, cap=False, seg=96); c.visible_shadow = False
        for z in (-2.0, 2.25):
            cyl((x, y, z), 1.12, .55, mt, bevel=.06, seg=96)
        for z in (-1.68, 1.94):
            torus((x, y, z), 1.06, .045, glow('#5CFFB0', 6), seg=96, rseg=10)
        point((x, y - .75, 1.35), 62, '#F4FFF8', .3); point((x, y - .5, -1.45), 14, '#5CFFB0', .3)
        r = random.Random(i)
        for _ in range(14):
            ball((x + r.uniform(-.8, .8), y - r.uniform(.3, .7), r.uniform(-1.6, 1.8)), r.uniform(.015, .05), thin('#FFFFFF', 1.4, .5), seg=12)
        text(['No. %d' % (i + 1), 'CEO', 'INTERN'][0 if i > 3 else (1 if i in (1, 3) else 2)] if i != 0 else 'OOPS', (x, y - 1.13, -2.0), .24, mat('t', color='#1A2A3E', rough=.5), (90, 0, 0), .004)
    root, A = cast_c._thad(.0, .0, .78, 0); root.location = (0, -.1, -.92); root.rotation_euler = (0, 0, rad(-8))
    area((-2.6, -5, 3), (0, 0, -.4), 2, 1050, '#FFF1E0', shine=False); area((3.5, 1.5, 2.5), (0, 0, -.4), 1.5, 520, '#FF8FD0', shine=False); area((-3.5, 1.5, 1.5), (0, 0, -.4), 1.5, 420, '#5CE1FF', shine=False)
    camera((.0, -7.8, .55), (0, 3, -.12), 34, 5.6, (0, .3, 0))


def lecture():
    """Professor Jar explains. Please hold your questions, forever."""
    world_color('#2A1E1A', .5)
    wl = box((0, 5, 1), (20, .2, 9), mat('wl', color='#C8743F', rough=.8), 0); box((0, 1, -2.55), (20, 10, .1), wood('#5A2E16', '#A8683A', .3, .5, (.6, 6, 1)), 0)
    box((.55, 4.8, .95), (6.6, .16, 3.9), wood('#4A2210', '#8C4F2B'), .06); box((.55, 4.71, .95), (6.2, .06, 3.5), mat('bb', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 1.6, 10, .66, .6), [(.3, '#123A34'), (.7, '#2B5F54')])}, rough=.85), .01)
    ck = mat('ck', color='#FFFFFF', rough=1, emit='#FFFFFF', estr=.35); yk = mat('yk', color='#FFE27A', rough=1, emit='#FFE27A', estr=.35); pk = mat('pk', color='#FF9AC0', rough=1, emit='#FF9AC0', estr=.35)
    for t, x, z, s, m, al in (('1 + 1 = WINDOW', -2.2, 2.20, .46, ck, 'LEFT'), ('(if Tuesday)', -2.0, 1.76, .24, yk, 'LEFT'), ('GRAVITY:', -2.2, 1.22, .30, ck, 'LEFT'), ('it means well', -.55, 1.22, .28, pk, 'LEFT'), ('E = mc2 (sorry)', -2.2, .72, .30, ck, 'LEFT'), ('WHAT IS UP?', 1.15, .12, .28, yk, 'LEFT'), ('down, but', 1.35, -.22, .22, ck, 'LEFT'), ('confident', 1.35, -.48, .22, ck, 'LEFT')):
        text(t, (x, 4.665, z), s, m, (90, 0, 0), .001, al, 0)
    torus((2.85, 4.66, 1.05), .52, .014, ck, (90, 0, 0), seg=60, rseg=6); torus((2.85, 4.66, 1.05), .30, .012, pk, (90, 0, 0), seg=60, rseg=6); [tube([(2.85 + .60 * math.cos(a), 4.66, 1.05 + .60 * math.sin(a), .012), (2.85 + .82 * math.cos(a), 4.66, 1.05 + .82 * math.sin(a), .012)], m=yk, k=2, seg=6) for a in [TAU * i / 10 for i in range(10)]]
    box((.55, 4.62, -.92), (6.3, .22, .08), wood(), .01); [cyl((x, 4.55, -.85), .035, .28, m, (0, 90, 12), seg=16, bevel=.005) for x, m in ((-1.2, ck), (-.7, yk), (2.4, pk))]
    box((0, .6, -1.68), (5.4, 1.7, .16), wood('#6B3416', '#C07A42', .25, .8, (.6, 6, 1)), .04); [box((sx * 2.3, .6, -2.15), (.22, 1.4, .8), wood(), .03) for sx in (-1, 1)]
    person(cast_b, 'jar', (-.95, .45, -.62), 10, .72); point((-1.35, -.35, .25), 26, '#FFF6E8', .15); point((-.55, .75, -.05), 16, '#FFD0E0', .15); point((-.95, -.75, -.75), 14, '#FFF1DE', .2)
    r = random.Random(3); y = 0
    for i, c in enumerate(('#2B6E8C', '#C8323F', '#E8B03F', '#4F8F5A')):
        box((1.55, .55, -1.52 + i * .19), (1.05 - i * .05, .78, .17), mat('bk', color=c, rough=.5), .02, (0, 0, (i * 41) % 17 - 8))
    ball((1.55, .55, -.62), .20, mat('ap', color='#E8203F', rough=.15, coat=1)); tube([(1.55, .55, -.46, .015), (1.58, .55, -.32, .012)], m=wood())
    lathe([(.001, 0), (.24, 0), (.28, .05), (.10, .32), (.08, .62), (.11, .64), (.09, .64), (.065, .60), (.08, .33), (.001, .08)], thin('#FFFFFF', 1.2, .25), (.55, .2, -1.60), seg=60); lathe([(.001, .03), (.22, .04), (.12, .26), (.001, .26)], mat('lq', color='#FF5FD0', rough=.05, coat=1, emit='#FF5FD0', estr=.9), (.55, .2, -1.60), seg=60); point((.55, -.1, -1.35), 5, '#FF5FD0', .05)
    area((-3.5, -4, 4), (0, 0, -.4), 2.2, 620, '#FFF1DE', shine=False); area((4, 1.5, 3), (0, 1, 0), 1.6, 420, '#FFB45A', shine=False); area((0, 2.6, 4.6), (.5, 4.7, .9), 2.4, 320, '#FFF6E0', shine=False)
    camera((.35, -6.6, .45), (.12, 2, .15), 38, 3.6, (0, .3, 0))


def marathon():
    """The 76-Year Marathon. She is winning. She is the marathon."""
    world_space('#2A3AB8', '#E8508C', '#FFC88A', base='#050720', strength=1.0, stars=1.3, seed=13.6, scale=1.0, light=.6)
    def tr(n):
        x, y, z = n.sep(n.coord('Object'))
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
        l = n.math('LESS_THAN', n.math('FRACT', n.math('MULTIPLY', r, 2.2)), .05)
        return {'color': n.mix(l, n.ramp(n.noise(n.coord('Object'), 20, 5), [(.3, '#C8402B'), (.7, '#F2704A')]), '#FFFFFF')}
    vs, fs = [], []; S = 300
    for i in range(7):
        for j in range(S):
            a = TAU * j / S; r_ = 7.0 + 3.2 * i / 6; vs.append((r_ * math.cos(a), r_ * math.sin(a), 0))
    for i in range(6):
        for j in range(S):
            fs.append((i * S + j, i * S + (j + 1) % S, (i + 1) * S + (j + 1) % S, (i + 1) * S + j))
    t = mesh_ob('track', vs, fs, mat('tr', tr, rough=.7)); t.location = (5.2, 9.2, -1.55); t.rotation_euler = (rad(5), rad(-8), 0); sd = t.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .25
    planet((5.2, 9.2, -1.55), 5.2, ('#4FC8B0', '#2F9E7A', '#C8E88A'), 'rock', '#A8FFE0', (20, 10, 0), seed=8.1, sun_dir=(-.7, -.6, .4))
    person(cast_b, 'hayley', (-1.15, .3, .62), 14, .92)
    lg = mat('lg', color='#8FE4FA', rough=.25, sss=.5, sscale=.2, coat=.8); sh = mat('sh', color='#FF4F6A', rough=.3, coat=.7)
    fuse([tube([(-1.45, .3, -.05, .16), (-1.55, -.10, -.50, .14), (-1.72, .28, -.92, .11)])], lg, voxel=.03, smooth=4); fuse([tube([(-.85, .3, -.05, .16), (-.62, .62, -.45, .14), (-.35, 1.0, -.30, .11)])], lg, voxel=.03, smooth=4); ball((-1.78, .15, -1.0), 1, sh, (.15, .27, .12)); ball((-.26, 1.08, -.25), 1, sh, (.15, .12, .26))
    r = random.Random(4); fl = ['#FF5F5A', '#FFD23F', '#5CE1FF', '#7CF08A']
    # finish arch
    m = mat('ar', color='#FFFFFF', rough=.3, coat=.7)
    for x in (1.55, 5.05):
        cyl((x, 3.6, .55), .11, 4.0, m)
    box((3.3, 3.6, 2.6), (3.9, .24, .82), mat('bn', color='#2B1E8C', rough=.3, coat=.7), .08); neon_text('FINISH', (3.3, 3.46, 2.72), .44, '#FFFFFF', 4); neon_text('see you in 76 years', (3.3, 3.46, 2.36), .19, '#FFD23F', 5)
    for i in range(140):
        box((r.uniform(-4, 6), r.uniform(-1, 5), r.uniform(-.8, 3.6)), (.06, .006, .10), mat('cf', color=fl[i % 4], rough=.4, emit=fl[i % 4], estr=.2), 0, (r.uniform(0, 360), r.uniform(0, 360), 0))
    person(players, 'p_blip', (4.1, 2.4, -.22), -28, .46); person(players, 'p_moon', (5.1, 3.0, -.05), -34, .42)
    area((-4.5, -5, 5), (0, 0, .4), 2.4, 900, '#FFF6EE'); area((4, 5, 4), (0, 0, .4), 2.4, 900, '#FFB07A'); area((-5, 3, 1), (0, 0, .4), 2, 700, '#8FC8FF')
    camera((-.1, -7.8, .95), (.35, 1, .58), 36)


# ---------- the two halves of the start screen, and wallpapers (tall) ----------
def facade(n, wall, lit='#FFD98A', kx=2.2, kz=1.9, amount=.42, ls=2.0):
    """A wall with windows, some of them awake."""
    s = n.sep(n.coord('Object')); g = n.new('ShaderNodeNewGeometry'); nn = n.sep(g.outputs['Normal'])
    side = n.math('GREATER_THAN', n.math('ABSOLUTE', nn[0]), .7)
    u = n.math('ADD', n.math('MULTIPLY', s[0], n.math('SUBTRACT', 1.0, side)), n.math('MULTIPLY', s[1], side))
    fu, fz = n.math('FRACT', n.math('MULTIPLY', u, kx)), n.math('FRACT', n.math('MULTIPLY', s[2], kz))
    w = n.math('MULTIPLY', n.math('MULTIPLY', n.math('GREATER_THAN', fu, .28), n.math('LESS_THAN', fu, .76)), n.math('MULTIPLY', n.math('GREATER_THAN', fz, .28), n.math('LESS_THAN', fz, .80)))
    w = n.math('MULTIPLY', w, n.math('LESS_THAN', n.math('ABSOLUTE', nn[2]), .5))
    oi = n.new('ShaderNodeObjectInfo'); wn = n.new('ShaderNodeTexWhiteNoise')
    n.links.new(n.comb(n.math('FLOOR', n.math('MULTIPLY', u, kx)), n.math('ADD', side, n.math('MULTIPLY', oi.outputs['Random'], 50.0)), n.math('FLOOR', n.math('MULTIPLY', s[2], kz))), wn.inputs[0])
    on = n.math('LESS_THAN', wn.outputs[0], amount)
    return {'color': n.mix(w, wall, '#3A5A7A'), 'emit': lit, 'estr': n.math('MULTIPLY', n.math('MULTIPLY', w, on), ls), 'rough': n.maprange(w, 0, 1, .6, .12)}


def harbor(tall=True):
    """Harbor City at golden hour, as a model somebody loves."""
    sky([(0, '#FFE2A8'), (.10, '#FFC890'), (.26, '#FFA59A'), (.46, '#A8A8E8'), (.72, '#5F9AE8'), (1, '#3A78D8')], light=.9, sun=((-.42, .88, .20), '#FFF6D8', 70))
    H = lambda x, y: np.where(y > 2.0, .30, -.8) + .9 * np.clip((y - 9) / 12, 0, 1) * fbm(x * .22, y * .22, 4, 3) * 3.2 * np.clip((y - 9) / 6, 0, 1)
    land = terrain(44, 34, 300, H, mat('ld', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), .9, 8), [(.35, '#6FA85A'), (.7, '#B8CF7A')])}, rough=.9), (0, 17, 0))
    w = box((0, -2, -.32), (60, 24, .5), water('#1E6E9E', '#8FE0E8', 1.6, .30, .05), 0)
    qy = mat('q', color='#C8A888', rough=.8); box((0, 2.35, .06), (44, 1.2, .58), qy, .05)
    r = random.Random(14)
    walls = ['#FFB8A0', '#FFE0A8', '#A8D8D0', '#FF9A8A', '#F4F0E8', '#C8B8E8', '#8FC0E0', '#FFD0D8']; roofs = ['#C84F3F', '#8C3F4F', '#4F6A9A', '#B8683A', '#3F7A7A']
    wm = [mat('hw', lambda n, c=c: facade(n, c, kx=2.4, kz=2.2, amount=.5), coat=.1) for c in walls]; rm = [mat('rf', color=c, rough=.6) for c in roofs]
    def gable(x, y, w_, d, h, i, rh):
        box((x, y, .3 + h / 2), (w_, d, h), wm[i % 8], .02)
        z = .3 + h; o = mesh_ob('gb', [(-w_ / 2 - .05, -d / 2 - .06, 0), (w_ / 2 + .05, -d / 2 - .06, 0), (0, -d / 2 - .06, rh), (-w_ / 2 - .05, d / 2 + .06, 0), (w_ / 2 + .05, d / 2 + .06, 0), (0, d / 2 + .06, rh)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], rm[r.randrange(5)], False); o.location = (x, y, z)
    x = -11.0; i = 0
    while x < 11.0:     # the waterfront row
        w_ = r.uniform(.72, 1.05)
        if not (2.15 < x < 5.0):
            gable(x + w_ / 2, 3.5, w_, 1.0, r.uniform(.85, 1.6), i, r.uniform(.35, .55))
        x += w_ + .03; i += 1
    for row, (y, hmin, hmax) in enumerate(((5.0, 1.0, 2.0), (6.5, 1.3, 2.6))):
        x = -12.0 + row * .3
        while x < 12:
            w_ = r.uniform(.8, 1.2)
            if not (2.3 < x < 4.9 and row == 0):
                gable(x, y, w_, 1.1, r.uniform(hmin, hmax), i, r.uniform(.35, .6))
            x += w_ + r.uniform(.05, .3); i += 1
    # downtown
    tw = [mat('tw', lambda n, c=c: facade(n, c, kx=3.0, kz=2.6, amount=.46, ls=2.4), coat=.4, metal=.1) for c in ('#5F86B8', '#D9A08A', '#8FA8C8', '#C8B0A0', '#6F78B0', '#E8C8A8')]
    for k in range(26):
        x = r.gauss(-1.2, 3.6); y = r.uniform(8.4, 12); h = 1.8 + 5.0 * math.exp(-((x + 1.0) / 3.0) ** 2) * r.uniform(.55, 1.1)
        w_ = r.uniform(.7, 1.15); m = tw[k % 6]
        box((x, y, .3 + h / 2), (w_, w_, h), m, .03)
        q = r.random()
        if q < .35: box((x, y, .3 + h + .25), (w_ * .62, w_ * .62, .5), m, .02); cyl((x, y, .3 + h + .85), .02, .8, metal(), bevel=0)
        elif q < .55: lathe([(.001, .8), (w_ * .66, 0), (.001, 0)], rm[k % 5], (x, y, .3 + h), seg=4, rot=(0, 0, 45), smooth=False)
        elif q < .7: ball((x, y, .3 + h), w_ * .46, metal('#FFC54A', .25), (1, 1, .7))
    # lighthouse
    wh = mat('w', color='#FFFFFF', rough=.4, coat=.3)
    boulder((-4.6, .75, -.35), .95, rockmat('#8C7A6A', '#C8B49A'), (1.25, .9, .55), 3, .2)
    lathe([(.42, 0), (.27, 2.5), (.001, 2.5)], mat('lh', lambda n: {'color': n.mix(n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', n.sep(n.coord('Object'))[2], 1.0)), .5), '#FFFFFF', '#E8403F')}, rough=.4, coat=.4), (-4.6, .75, .05), seg=64)
    cyl((-4.6, .75, 2.60), .38, .08, wh); cyl((-4.6, .75, 2.82), .21, .36, glow('#FFF1B8', 9), bevel=0); lathe([(.001, .32), (.30, 0), (.001, 0)], rm[0], (-4.6, .75, 3.0), seg=48); point((-4.6, .4, 2.9), 60, '#FFE9A8', .2)
    # the Ferris wheel (saved, eventually)
    fw = []; R = 1.62; cz = 2.25; wm_ = mat('fw', color='#FFFFFF', rough=.3, coat=.6)
    for yy in (-.16, .16):
        fw += [torus((0, yy, 0), R, .035, wm_, (90, 0, 0), seg=100, rseg=10), torus((0, yy, 0), R * .62, .022, wm_, (90, 0, 0), seg=80, rseg=8)] + [tube([(0, yy, 0, .022), (R * math.cos(a), yy, R * math.sin(a), .022)], m=wm_, k=2, seg=8) for a in [TAU * k / 12 for k in range(12)]]
    cc = ['#FF5F5A', '#FFC21F', '#3FB8D8', '#7CC85F', '#FF8FC0', '#8F6BE8']
    fw += [group([box((0, 0, -.15), (.30, .30, .22), mat('cb', color=cc[k % 6], rough=.3, coat=.7), .05), lathe([(.001, .12), (.20, 0), (.001, 0)], mat('cr', color='#FFFFFF', rough=.4), (0, 0, .0), seg=20)], (R * math.cos(TAU * k / 12), 0, R * math.sin(TAU * k / 12))) for k in range(12)] + [ball((R * math.cos(TAU * k / 36), -.20, R * math.sin(TAU * k / 36)), .032, glow('#FFE9A8', 7), seg=10) for k in range(36)]
    group(fw, (3.55, 3.3, cz + .35), (0, 0, -14)); [tube([(3.55, 3.3 + s * .35, cz + .35, .06), (3.55 + q * .9, 3.3 + s * .5, .32, .07)], m=wm_, k=2) for s in (-1, 1) for q in (-1, 1)]
    # boats
    def sail(x, y, s, c, rz):
        hull = ball((0, 0, 0), 1, mat('hl', color='#FFFFFF', rough=.3, coat=.8), (.62, .20, .17)); hull2 = ball((0, 0, .02), 1, mat('hl2', color=c, rough=.3, coat=.8), (.64, .205, .10))
        group([hull, hull2, cyl((0, 0, .75), .016, 1.3, wood(), bevel=0), plate([(.04, .22), (.52, .22), (.04, 1.32)], .012, mat('sl', color='#FFFDF6', rough=.8, sss=.4), bevel=0), plate([(-.04, .25), (-.42, .25), (-.04, 1.12)], .012, mat('sl', color=c, rough=.8, sss=.4), bevel=0)], (x, y, -.02), (0, 3, rz), s)
    for a in ((-1.6, -1.3, .92, '#FF7A5A', 12), (1.35, -2.6, 1.05, '#3FB8D8', -16), (-3.2, -3.4, .9, '#FFC21F', 24), (4.4, -.7, .8, '#FF8FC0', -8), (.3, .8, .6, '#7CC85F', 30)):
        sail(*a)
    fr = [box((0, 0, .10), (2.2, .62, .30), wh, .10), box((-.05, 0, .38), (1.6, .50, .26), mat('f2', lambda n: facade(n, '#FFF6EA', kx=5, kz=3.4, amount=.8), rough=.4), .04), box((-.15, 0, .60), (1.0, .40, .18), wh, .04), cyl((-.35, 0, .84), .10, .36, mat('fn', color='#E8403F', rough=.3, coat=.6)), box((0, 0, -.02), (2.22, .64, .10), mat('f3', color='#E8403F', rough=.3, coat=.6), .05)]; group(fr, (2.35, .15, -.02), (0, 0, 7), .95)
    for k in range(30):     # trees along the quay and on the hills
        if k < 14: puff_tree((-9 + k * 1.35, 2.72, .33), .22, .16, *r.choice([('#5FA84F', '#A8D87A'), ('#FF9A5A', '#FFD08A'), ('#7AB85A', '#C8E08A')]), seed=k)
        else:
            x = r.uniform(-14, 14); y = r.uniform(11.5, 15); puff_tree((x, y, float(H(np.array([[x]]), np.array([[y]]))[0, 0])), .5, .5, *r.choice([('#5FA84F', '#A8D87A'), ('#FF9A5A', '#FFD08A')]), seed=k)
    cm = mat('cl', color='#FFFFFF', rough=1, sss=.7, sscale=.4, emit='#FFC8B0', estr=.16); cb = [cloud(cm, k + 21, 18, 1.7, .6, .055, .15) for k in range(3)]
    for x, y, z, s, k in ((-6.5, 20, 8.6, 1.5, 0), (5.8, 22, 10.4, 1.7, 1), (-1.0, 26, 14.6, 1.9, 2), (9, 26, 6.6, 1.4, 0), (-10, 27, 13.6, 2.0, 1), (2.5, 24, 18.5, 1.8, 2), (-5, 25, 20.5, 1.5, 0)):
        copy(cb[k], (x, y, z), s, (0, 0, k * 140))
    for o in cb: o.location = (0, 0, -90)
    # a small airliner, because where else would you be
    pw = mat('pw', color='#FFFFFF', rough=.25, coat=.9); pr = mat('pr', color='#FF6A3C', rough=.3, coat=.9)
    pl = [fuse([tube([(-1.0, 0, .02, .05), (-.8, 0, 0, .14), (0, 0, 0, .165), (.7, 0, .02, .14), (1.15, 0, .10, .03)])], pw, voxel=.02, smooth=3), mesh_ob('wg', [(-.25, 0, -.04), (.15, 0, -.04), (.62, -1.05, .02), (.44, -1.05, .02), (.62, 1.05, .02), (.44, 1.05, .02)], [(0, 1, 2, 3), (1, 0, 5, 4)], pw, False), plate([(.82, .06), (1.12, .06), (1.24, .46), (1.08, .46)], .03, pr), mesh_ob('tl', [(.86, 0, .08), (1.08, 0, .08), (1.24, -.38, .10), (1.12, -.38, .10), (1.24, .38, .10), (1.12, .38, .10)], [(0, 1, 2, 3), (1, 0, 5, 4)], pr, False)]
    for o in (pl[1], pl[3]):
        sd = o.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .035; sd.offset = 0
    pl += [cyl((-.02, s * .42, -.12), .055, .22, pr, (0, 90, 0), bevel=.015, seg=24) for s in (-1, 1)] + [ball((-.62 + k * .13, -.150, .045), 1, mat('wn', color='#2A4A6E', rough=.1), (.030, .02, .034), seg=10) for k in range(10)]
    group(pl, (1.0, 8.0, 7.2 if tall else 4.3), (10, 10, 14), .95)
    tube([(2.3, 8.3, 6.98 if tall else 4.1, .03), (4.6, 8.9, 6.55 if tall else 3.8, .05), (7.5, 9.7, 6.0 if tall else 3.4, .02)], m=mat('ct', color='#FFFFFF', rough=1, emit='#FFFFFF', estr=.4, alpha=.45))
    sun((.42, -.80, -.36), 4.2, '#FFC890', 1.2); sun((-.3, .75, -.5), 1.5, '#FFF1E8', 5); area((0, -7, 5), (0, 2, 1), 6, 300, '#FFE4D0', shine=False)
    if tall:
        camera((.1, -15.5, 4.3), (.0, 4, 2.75), 40, 1.1, (0, 3.2, 1.6))
    else:
        camera((.1, -12.5, 3.2), (.0, 4, 1.9), 40, 1.1, (0, 3.2, 1.6))


def elsewhere(extra=True):
    """The other choice."""
    world_space('#1E4FA8', '#C83F9E', '#FFC08A', base='#05061A', strength=1.05, stars=1.5, seed=26.3, scale=1.05, light=.55, density=.49)
    planet((-5.6, 24, 11.8), 3.9, ('#FFC89A', '#E8784F', '#FFF1D8'), 'gas', '#FFC8A0', (22, 20, 0), seed=1.9, sun_dir=(.75, -.6, .0), ring=dict(a=1.3, b=2.2, rot=(72, 18, 0), cols=('#FFE0B8', '#C87F8A', '#FFFFFF')), emit=.12)
    planet((6.4, 30, 17.5), 2.0, ('#5CE0D0', '#2F9EB8', '#E0FFF8'), 'gas', '#B0FFF0', (10, 30, 0), seed=4.9, sun_dir=(-.75, -.6, .1), emit=.12); planet((5.2, 22, 6.2), .8, ('#D0A8FF', '#8F5CE8', '#FFFFFF'), 'rock', '#E0C8FF', seed=2.2, sun_dir=(-.75, -.6, .1), emit=.12)
    gr = rockmat('#2B2150', '#7A5CA8', top='#4FD8B8', bump=.6, scale=1.4)
    rk = boulder((0, 1.6, -3.55), 4.3, gr, (1.12, .95, .72), 9, .12, flat=.66, sub=6)
    bpy.context.view_layer.update(); top = -.72
    # the door between channels
    R = 2.05; cz = 1.72
    sw = disk_ob(R * .98, mat('sw', lambda n: swirl(n, ('#FFFFFF', '#FFD08A', '#FF4F9E', '#4A1FC8'), R * .98, 4.2, 2.1)), 200, 14); sw.location = (0, 2.4, cz); sw.rotation_euler = (rad(90), 0, 0); sw['spin'] = 1
    torus((0, 2.4, cz), R + .06, .13, mat('rg', color='#FFC54A', metal=1, rough=.16), (90, 0, 0), seg=200); torus((0, 2.28, cz), R - .02, .035, glow('#FFE4B0', 10), (90, 0, 0), seg=200, rseg=10)
    for i in range(16):
        a = TAU * i / 16; ball((math.cos(a) * (R + .06), 2.24, cz + math.sin(a) * (R + .06)), .085, mat('gm', color='#5CF0FF', rough=.05, coat=1, emit='#5CF0FF', estr=3.2), seg=20)
    point((0, 1.5, cz), 340, '#FFB0C8', .8)
    # little screens drifting out of it
    r = random.Random(6)
    tvs = [('islands', -2.85, 1.7, 3.05, .62, (8, -12, 26)), ('donut', 2.80, 1.5, 3.20, .60, (6, 12, -28)), ('whale', 1.65, 1.0, 4.65, .52, (12, 9, -14)), ('eyeflowers', -1.55, 1.1, 4.75, .50, (12, -9, 16)), ('coffee', 0.05, .9, 5.55, .42, (14, 3, 0))]
    cols = ['#FF7A45', '#2FB8C8', '#FFC21F', '#8F6BE8', '#FF5F8A']; out = []
    for i, (nm, x, y, z, s, ro) in enumerate(tvs):
        f = FIN + nm + '.png'
        c = mat('tv', color=cols[i], rough=.22, coat=.9)
        o = [box((0, .30, 0), (1.55, .95, 1.22), c, .16, seg=6), box((-.10, -.18, 0), (1.12, .10, .92), mat('bz', color='#120C22', rough=.25, coat=.7), .08), ball((-.10, -.21, 0), 1, image_mat(f, 1.5, .05) if os.path.exists(f) else glow(cols[(i + 2) % 5], 2), (.51, .09, .40), seg=64)] + [cyl((.62, -.20, .22 - k * .22), .06, .07, metal('#FFE0A0'), (90, 0, 0), bevel=.01, seg=24) for k in range(2)] + [tube([(0, .3, .6, .016), (sx * .34, .3, 1.12, .012)], m=metal()) for sx in (-1, 1)] + [ball((sx * .34, .3, 1.14), .045, metal(), seg=14) for sx in (-1, 1)]
        out.append(group(o, (x, y, z), ro, s))
    # the welcoming committee
    G = {}
    for mod, nm, x, y, z, s, rz in ((cast_a, 'gorb', -1.62, .35, top + .92, .60, 14), (cast_a, 'edna', 1.62, .55, top + .98, .60, -14), (cast_b, 'fib', .02, -.62, top + .64, .50, 0), (cast_a, 'blorp', -.75, -1.62, top + .42, .40, 10), (players, 'p_octo', .98, -1.55, top + .45, .42, -10), (cast_b, 'zib', 2.62, -.55, top + .78, .46, -24), (cast_c, 'weather', -2.62, -.55, top + .74, .44, 24)):
        G[nm] = person(mod, nm, (x, y, z), rz, s)['g']
    G['wub'] = person(cast_b, 'wub', (3.05, 2.6, 1.75), -20, .52)['g']; G['sputter'] = person(cast_c, 'sputter', (-3.05, 2.8, 1.35), 22, .46)['g']
    # crystals and small mushrooms at the edges
    cm = mat('cr', color='#8FF0FF', rough=.05, trans=.6, coat=1, emit='#5CE1FF', estr=.45)
    for x, y, h in ((-3.2, 1.2, 1.0), (-3.45, .9, .65), (3.35, 1.0, .9), (3.6, .7, .55), (-2.05, -2.1, .42), (2.25, -2.0, .5)):
        crystal((x, y, top - .1), h, h * .16, cm, (r.uniform(-14, 14), r.uniform(-14, 14), 0))
    for x, y, h, c in ((-1.75, -1.75, .42, 0), (1.95, -1.5, .5, 1), (-.02, -2.25, .30, 2), (2.6, .6, .55, 0), (-2.4, .7, .5, 1)):
        a, b, g_ = [('#FF5FA8', '#FFE27A', '#7FF0FF'), ('#FF8A3C', '#FFF08A', '#9AFFD0'), ('#6A5CFF', '#7FF0FF', '#FF9AF0')][c]; group(mushroom((0, 0, 0), h, h * .52, a, b, g_, 1.1, .1, int(h * 100)), (x, y, top - .03))
    blackhole((3.0, 26, 10.2), .95, (16, -14, 0), 1.0, outer=2.8) if extra else None
    dust(170, ((-3.8, 3.8), (-1.5, 3), (-.6, 6)), '#FFF1C8', .013, 9, 3); stars3d(120, ((-9, 9), (8, 26), (-4, 18)), .05, 3)
    for i in range(14):
        a = r.uniform(0, TAU); boulder((r.choice([-1, 1]) * r.uniform(3.4, 5.4), r.uniform(1, 6), r.uniform(-4.5, 6)), r.uniform(.08, .26), rockmat('#2B2150', '#7A5CA8'), seed=i, sub=3)
    area((-4, -6, 5), (0, 0, .5), 3, 900, '#FFF1E0', shine=True); area((5, 3.5, 4), (0, 0, .8), 2.4, 900, '#FF8AB0'); area((-5.5, 3.5, 2.5), (0, 0, .8), 2.4, 900, '#5CC8FF'); area((3.5, -5.5, -1), (0, 0, 0), 3, 160, '#C8B8FF', shine=False)
    camera((0, -15.0, 2.1), (0, 1, 1.62), 40)
    return G, sw, out


def wallpaper():
    """The dark sky behind the feed: quiet enough to read on."""
    world_space('#1B6E9E', '#7A2F9E', '#E8743F', base='#050A18', strength=1.25, stars=.9, seed=19.5, scale=1.25, light=1.0, density=.42)
    camera((0, 0, 0), (0, 1, .12), 26)
