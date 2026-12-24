# The space cast, part one. Each function builds one character at the origin, facing -Y, about 2 units tall,
# and returns a dict of the parts a channel clip may want to move.
from amlib import *


def edna():
    """Edna Mothwick, Grandmoth: a rosy maple moth in round glasses and pearls."""
    base = mat('mothskin', color='#F7D774', rough=0.7, sss=0.2)
    body = fuse([ball((0, 0, -0.95), 0.78, scale=(1, .9, 1.05)), ball((0, -0.02, 0.18), 0.74, scale=(1.08, .95, .95)),
                 ball((-0.42, -0.2, -0.45), 0.34), ball((0.42, -0.2, -0.45), 0.34)], base, voxel=0.05, smooth=8)
    Y, P, C = '#FFE27A', '#FF6FA8', '#FFF4DC'

    def col(p):
        z = p[:, 2]
        top = lerpcol(Y, P, np.clip((z - 0.42) / 0.30, 0, 1) * (0.55 + 0.45 * np.sin(p[:, 0] * 6) ** 2))
        ruff = lerpcol(C, Y, np.clip((z + 0.25) / 0.35, 0, 1))
        low = lerpcol(P, C, np.clip((z + 1.1) / 0.5, 0, 1))
        c = np.where((z > 0.10)[:, None], top, np.where((z > -0.55)[:, None], ruff, low))
        face = np.exp(-((p[:, 0] / 0.42) ** 2 + ((z - 0.12) / 0.34) ** 2)) * (p[:, 1] < -0.3)
        cream = np.array(lin(C)[:3])
        return c * (1 - face[:, None] * .75) + cream * face[:, None] * .75

    def ln(p):
        f = np.exp(-((p[:, 0] / 0.46) ** 2 + ((p[:, 2] - 0.18) / 0.36) ** 2)) * (p[:, 1] < -0.25)
        ruff = np.exp(-(((p[:, 2] + 0.5) / 0.22) ** 2))
        return (1 - 0.72 * f) * (1 + 0.95 * ruff)
    F = fur(body, 115000, 0.21, col, gravity=0.28, wild=0.30, clump=0.62, lenfn=ln, seed=3)
    em = eye_mat(iris='#3A1E3F', iris2='#7B4A8C', pupil=0.62, iris_r=0.93, white='#FFF6E6')
    lid = skin('#F7A9C4', rough=0.6, coat=0.05)
    eyes = eye((-0.27, -0.60, 0.22), 0.235, (-0.05, -1, 0.05), em, lid, top=52, bottom=62) + eye((0.27, -0.60, 0.22), 0.235, (0.05, -1, 0.05), em, lid, top=52, bottom=62)
    gold = mat('gold', color='#F2B84B', metal=1, rough=0.18)
    g1 = torus((-0.29, -0.84, 0.19), 0.285, 0.026, gold, (90, 0, 4))
    g2 = torus((0.29, -0.84, 0.19), 0.285, 0.026, gold, (90, 0, -4))
    br = tube([(-0.03, -0.90, 0.24), (0, -0.92, 0.27), (0.03, -0.90, 0.24)], 0.022, gold)
    lens = [ball((-0.29, -0.845, 0.19), 0.27, thin('#FFFFFF', .7), (1, .10, 1)), ball((0.29, -0.845, 0.19), 0.27, thin('#FFFFFF', .7), (1, .10, 1))]
    for l in lens:
        l.visible_shadow = False
    mo = smile_line([(-0.12, -0.80, -0.16), (0, -0.845, -0.215), (0.12, -0.80, -0.16)], 0.018, '#7A2E45')
    ck = [ball((s * 0.47, -0.60, -0.02), 0.10, mat('blush', color='#FF7F9F', rough=.8, sss=.4), (1, .4, .75)) for s in (-1, 1)]
    ant = []
    am = mat('ant', color='#F59AB8', rough=0.6, sss=0.2)
    for s in (-1, 1):
        stem = [(s * 0.16, -0.22, 0.78), (s * 0.34, -0.32, 1.18), (s * 0.66, -0.36, 1.42), (s * 1.0, -0.34, 1.44)]
        ant.append(tube([(a, b, c, r) for (a, b, c), r in zip(stem, (.035, .03, .022, .008))], m=am))
        path = smooth_path([tuple(q) + (0,) for q in stem], 10)
        for i, q in enumerate(path[5:-1]):
            k = i / len(path)
            L = 0.24 * math.sin(math.pi * min(1, (i + 3) / (len(path) - 4))) + 0.03
            for up in (-1, 1):
                ant.append(tube([(q[0], q[1], q[2], .012), (q[0] + s * .04, q[1] - .05, q[2] + up * L * .6, .009), (q[0] + s * .10, q[1] - .02, q[2] + up * L, .002)], m=am, k=4, seg=8, cap=False))
    pearl = mat('pearl', color='#FFF3EA', rough=0.16, coat=1, sss=.3, film=380)
    pearls = []
    for i in range(15):
        a = math.pi * (0.06 + 0.88 * i / 14)
        pearls.append(ball((-0.66 * math.cos(a), -0.42 - 0.46 * math.sin(a), -0.44 - 0.16 * math.sin(a)), 0.062, pearl, seg=24))
    # wings, resting behind her
    wm = mat('wing', lambda n: (lambda co, xyz: {'color': n.ramp(n.math('ADD', n.math('SQRT', n.math('ADD', n.math('MULTIPLY', xyz[0], xyz[0]), n.math('MULTIPLY', xyz[2], xyz[2]))),
             n.math('MULTIPLY', n.noise(co, 5, 4), .22)), [(0.35, '#FFE27A'), (0.72, '#FFDf8A'), (0.80, '#FF5F9E'), (1.0, '#FF8DB9')])})(n.coord('Object'), n.sep(n.coord('Object'))), rough=0.7, sss=0.3, sheen=0.6)
    wings = []
    for s in (-1, 1):
        w = ball((s * 1.02, 0.42, -0.28), 1.0, wm, (0.92, 0.05, 1.12), (6, s * 24, s * -18))
        wings.append(w)
    return dict(body=body, all=[body, F, g1, g2, br, mo] + eyes + lens + ck + ant + pearls + wings, wings=wings)


def blorp():
    """Blorp: a slime streamer with a headset. Things he swallowed float around inside him."""
    def jelly(n):
        co = n.coord('Object')
        z = n.sep(co)[2]
        c = n.ramp(n.maprange(z, -1.2, 1.1), [(0.0, '#5CF0C4'), (0.5, '#9BFFB0'), (1.0, '#E6FF9A')])
        rim_ = n.facing(0.35)
        return {'color': c, 'normal': n.bump(n.noise(co, 3.0, 3), 0.10, 0.05), 'emit': c, 'estr': n.maprange(rim_, 0.0, 1.0, 0.05, 0.42)}
    jm = mat('jelly', jelly, rough=0.02, trans=0.90, ior=1.13, coat=1.0, coatr=0.02, sss=0.0)
    bits = [box((0, 0, -0.18), (1.75, 1.35, 1.62), bevel=0.42, seg=8), ball((-0.55, -0.12, 0.62), 0.42), ball((0.42, 0.05, 0.70), 0.46), ball((0, 0, -0.98), 1.02, scale=(1.12, .85, .24)),
            ball((-1.02, -0.2, -0.86), 0.26), ball((0.98, -0.35, -0.92), 0.22), tube([(0.72, -.1, .5, .15), (0.80, -.12, .25, .10), (0.83, -.14, 0.02, .13)])]
    body = fuse(bits, jm, voxel=0.045, smooth=14)
    em = eye_mat(iris='#FF7A2F', iris2='#FFD23F', pupil=0.45, iris_r=0.70)
    lid = mat('jl', color='#3BE0A0', rough=0.08, sss=.6, sscale=.2, coat=1)
    eyes = eye((-0.36, -0.60, 0.30), 0.30, (-0.10, -1, 0.02), em, lid, top=30, bottom=55, tilt=-6) + eye((0.40, -0.62, 0.36), 0.24, (0.12, -1, 0.10), em, lid, top=60, bottom=70)
    dark = mat('m', color='#06382E', rough=.2, coat=1)
    mo = ball((0.02, -0.70, -0.22), 1, dark, (0.36, 0.07, 0.17), (0, 0, 0))
    tg = ball((0.02, -0.745, -0.29), 1, mat('t', color='#FF6F86', rough=.25, coat=1, sss=.3), (0.22, 0.05, 0.09))
    th = [box((x, -0.755, -0.115), (0.12, 0.05, 0.10), mat('w', color='#FFFFFF', rough=.2, coat=1), 0.03) for x in (-0.13, 0.03)]
    # swallowed things
    pm = mat('pad', color='#E83F6F', rough=.35, coat=.5)
    pad = fuse([box((0, 0, 0), (.5, .12, .22), bevel=.08), ball((-.24, 0, -.09), .13), ball((.24, 0, -.09), .13)], pm, voxel=.02, smooth=4)
    pad.location = (-0.22, 0.18, -0.52); pad.rotation_euler = (rad(20), rad(24), rad(12))
    don = torus((0.42, 0.12, -0.22), 0.20, 0.095, mat('don', color='#FF9AC1', rough=.35, coat=.6), (62, 20, 10), seg=48)
    star = ball((0.05, 0.25, 0.42), 0.09, glow('#FFF0A0', 10))
    pl = ball((-0.52, 0.2, 0.05), 0.15, mat('pl', color='#7B5CFF', rough=.5)); rg = torus((-0.52, 0.2, 0.05), 0.24, 0.018, mat('rg', color='#FFD27A', rough=.4), (68, 14, 0), scale=(1, 1, .3))
    bub = [ball((random.uniform(-.75, .75), random.uniform(-.35, .35), random.uniform(-.85, .75)), random.uniform(.018, .055), glass(ior=1.0 / 1.16 * 1.02), seg=20) for _ in range(26)]
    # headset
    hm = mat('hs', color='#1B1E33', rough=.35, coat=.5)
    band = tube([(-1.0, 0.0, 0.16, .07), (-0.92, 0, 0.78, .06), (-0.42, 0, 1.18, .06), (0.42, 0, 1.18, .06), (0.92, 0, .78, .06), (1.0, 0, .16, .07)], m=hm)
    cups = [cyl((s * 0.99, 0, 0.12), 0.27, 0.20, hm, (0, 90, 0), bevel=.05) for s in (-1, 1)] + [torus((s * 1.10, 0, 0.12), 0.17, 0.028, glow('#4FF0FF', 6), (0, 90, 0), seg=48) for s in (-1, 1)]
    mic = tube([(-1.0, -0.12, 0.0, .028), (-0.95, -0.62, -0.20, .024), (-0.55, -0.90, -0.30, .022)], m=hm); mb = ball((-0.50, -0.90, -0.30), .06, hm)
    return dict(body=body, all=[body, mo, tg, pad, don, star, pl, rg, band, mic, mb] + eyes + th + bub + cups)


def hollis():
    """Hollis Horizon: a black hole who runs a diner. A quiet dark sphere, a burning ring, a chef's hat."""
    void = mat('void', color='#000000', rough=1.0, spec=0.0)
    body = ball((0, 0, 0), 0.82, void, seg=96)

    def disk(n):
        co = n.coord('Object')
        x, y, z = n.sep(co)
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
        a = n.math('ARCTAN2', y, x)
        # swirl: angle shears with radius, so the gas winds into spirals
        sw = n.math('ADD', a, n.math('DIVIDE', 3.2, r))
        v = n.comb(n.math('MULTIPLY', n.math('COSINE', sw), 1.4), n.math('MULTIPLY', n.math('SINE', sw), 1.4), n.math('MULTIPLY', r, 5.5))
        s = n.noise(v, 2.4, 9, 0.62)
        t = n.maprange(r, 1.0, 2.15, 0, 1)
        hot = n.ramp(t, [(0.0, '#FFF6DC'), (0.16, '#FFD27A'), (0.42, '#FF8A3C'), (0.72, '#D93A5E'), (1.0, '#5A1F6E')])
        edge = n.math('MULTIPLY', n.maprange(r, 0.98, 1.08, 0, 1, True), n.maprange(r, 1.55, 2.15, 1, 0, True))
        den = n.math('MULTIPLY', edge, n.maprange(s, 0.36, 0.66, 0.08, 1, True))
        dop = n.maprange(x, -2.0, 2.0, 1.75, 0.55)
        fall = n.maprange(r, 1.0, 2.1, 9.0, 1.2)
        return {'color': '#000000', 'emit': hot, 'estr': n.math('MULTIPLY', fall, dop), 'alpha': den}
    dm = mat('disk', disk, rough=1.0, spec=0.0)
    vs, fs = [], []
    R0, R1, K, S = 0.96, 2.2, 24, 160
    for i in range(K + 1):
        r = R0 + (R1 - R0) * i / K
        for j in range(S):
            a = TAU * j / S
            vs.append((r * math.cos(a), r * math.sin(a), 0.012 * math.sin(a * 3 + r * 4)))
    for i in range(K):
        for j in range(S):
            fs.append((i * S + j, i * S + (j + 1) % S, (i + 1) * S + (j + 1) % S, (i + 1) * S + j))
    d1 = mesh_ob('disk', vs, fs, dm)
    d1.rotation_euler = (rad(14), rad(-9), 0)
    # the light bent up and over the top: a second ring facing us
    def halo(n):
        co = n.coord('Object')
        x, y, z = n.sep(co)
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
        a = n.math('ARCTAN2', y, x)
        s = n.noise(n.comb(n.math('MULTIPLY', n.math('COSINE', a), 2.0), n.math('MULTIPLY', n.math('SINE', a), 2.0), n.math('MULTIPLY', r, 9.0)), 2.6, 8, 0.6)
        band = n.math('MULTIPLY', n.maprange(r, 0.835, 0.875, 0, 1, True), n.maprange(r, 0.90, 1.16, 1, 0, True))
        den = n.math('MULTIPLY', band, n.maprange(s, 0.3, 0.7, 0.25, 1, True))
        hot = n.ramp(n.maprange(r, 0.84, 1.12, 0, 1), [(0.0, '#FFFBEA'), (0.3, '#FFC66B'), (0.7, '#FF6A3C'), (1.0, '#B22A5E')])
        return {'color': '#000000', 'emit': hot, 'estr': n.maprange(r, 0.84, 1.1, 12.0, 1.5), 'alpha': den}
    vs, fs = [], []
    for i in range(13):
        r = 0.82 + 0.38 * i / 12
        for j in range(S):
            a = TAU * j / S
            vs.append((r * math.cos(a), r * math.sin(a), 0))
    for i in range(12):
        for j in range(S):
            fs.append((i * S + j, i * S + (j + 1) % S, (i + 1) * S + (j + 1) % S, (i + 1) * S + j))
    h1 = mesh_ob('halo', vs, fs, mat('halo', halo, rough=1.0, spec=0.0))
    h1.rotation_euler = (rad(90), 0, 0)
    h1.location = (0, -0.02, 0)
    # gentle white eyes and a shy smile, glowing on the dark
    wm = glow('#FFF7E8', 3.2)
    eyes = [ball((s * 0.25, -0.79, 0.11), 1, wm, (0.105, 0.035, 0.165)) for s in (-1, 1)]
    sm = tube([(-0.13, -0.82, -0.16), (0, -0.835, -0.215), (0.13, -0.82, -0.16)], 0.018, wm)
    ck = [ball((s * 0.44, -0.70, -0.07), 1, glow('#FF6A5A', 0.9), (0.08, 0.03, 0.045)) for s in (-1, 1)]
    # the hat, being pulled in very slowly
    hatm = mat('hat', color='#FFF9F0', rough=.75, sss=.35, sscale=.15, sheen=.3)
    puff = fuse([ball((-0.02, 0.05, 1.42), 0.36, scale=(1.05, 1, .8)), ball((-0.34, 0.03, 1.34), 0.27), ball((0.32, 0.03, 1.36), 0.28), ball((0.0, -0.2, 1.38), 0.27), ball((0.16, 0.0, 1.62), .22), ball((-0.18, 0.05, 1.60), .22),
                 cyl((0, 0.02, 1.08), 0.33, 0.46, bevel=0)], hatm, voxel=0.03, smooth=7)
    band = cyl((0, 0.02, 0.92), 0.345, 0.17, mat('band', color='#FF7A45', rough=.5, coat=.3))
    puff.rotation_euler = (rad(-4), rad(9), 0); band.rotation_euler = (rad(-4), rad(9), 0)
    return dict(body=body, disk=d1, halo=h1, all=[body, d1, h1, sm, puff, band] + eyes + ck)


def gorb():
    """Gorb Dunkle: a cheerful one-eyed dad with a hard hat, a moustache and a tool belt."""
    sk = skin('#7FD84A', '#2E9A5A', rough=.36, sss=.4, coat=.45, spots='#4FB53E', spot_scale=2.4, belly='#E6F7A2', bump=.10)
    body = fuse([ball((0, 0, -0.42), 1.02, scale=(1.05, .92, .98)), ball((0, 0, 0.42), 0.72, scale=(1.05, .95, .92)),
                 tube([(-0.85, -.05, -.25, .20), (-1.22, -.22, -.52, .17), (-1.14, -.58, -.70, .19)]), tube([(0.85, -.05, -.25, .20), (1.24, -.20, -.12, .17), (1.36, -.50, .24, .18)]),
                 ball((-0.45, -.18, -1.36), .32), ball((0.45, -.18, -1.36), .32)], sk, voxel=.045, smooth=12)
    em = eye_mat(iris='#C9772B', iris2='#FFC65A', pupil=0.36, iris_r=0.66)
    lid = skin('#6CC942', rough=.36, coat=.45)
    eyes = eye((0, -0.50, 0.46), 0.42, (0.06, -1, 0.04), em, lid, top=46, bottom=60)
    mst = mat('mst', color='#5A3218', rough=.7)
    mbase = fuse([tube([(0, -.86, .02, .10), (-.22, -.90, .0, .12), (-.46, -.80, .06, .07), (-.58, -.70, .17, .02)]), tube([(0, -.86, .02, .10), (.22, -.90, .0, .12), (.46, -.80, .06, .07), (.58, -.70, .17, .02)])], mst, voxel=.022, smooth=5)
    mf = fur(mbase, 26000, .10, lambda p: lerpcol('#6B3B1B', '#A8662F', np.random.default_rng(1).random(len(p))), gravity=.5, wild=.25, clump=.7, seed=5, comb=lambda P, M: np.stack([np.sign(P[:, 0]) * .9, np.zeros(len(P)), np.zeros(len(P))], 1))
    mo = mouth(body, (0, -0.84, -0.22), .26, .15, .20, teeth=(3, 0, False), smile=.45)
    hat = mat('hard', color='#FFC21F', rough=.22, coat=.8)
    dome = lathe([(0.001, .60), (.20, .575), (.40, .47), (.55, .30), (.62, .10), (.64, 0), (.70, -.02), (.72, -.05), (.63, -.06), (.60, 0.02)], hat, (0, -.02, .93), rot=(-10, 5, 0))
    peak = ball((0.0, -.52, .92), 1, hat, (.50, .32, .045), (-14, 5, 0))
    ridge = tube([(0.05, -.58, 1.08, .06), (0.03, -.36, 1.44, .06), (0.0, 0.05, 1.56, .06), (0, .45, 1.32, .06)], m=hat)
    lampb = cyl((0.02, -.63, 1.18), .13, .10, mat('lb', color='#3A3F4A', metal=1, rough=.35), (80, 0, 0)); lamp = ball((0.02, -.68, 1.18), .10, glow('#FFF4C8', 9), (1, .5, 1))
    leather = mat('belt', color='#8A4B22', rough=.55, coat=.15)
    belt = torus((0, 0, -.86), .98, .09, leather, (0, 0, 0), scale=(1.02, .90, 1.0)); buck = box((0, -.96, -.86), (.30, .08, .24), mat('bk', color='#E8C15A', metal=1, rough=.25), .04)
    steel = mat('steel', color='#C9D3DE', metal=1, rough=.25)
    ham = [cyl((1.40, -.62, .52), .035, .62, mat('wood', color='#C98A4B', rough=.6), (12, 14, 0)), box((1.49, -.70, .84), (.40, .15, .16), steel, .03, (12, 14, 0))]
    pouch = box((-.52, -.80, -.98), (.32, .16, .34), leather, .05, (0, 0, 28)); wr = tube([(-.52, -.86, -.78, .035), (-.56, -.88, -.58, .035)], m=steel); wr2 = torus((-.57, -.89, -.50), .075, .028, steel, (90, 0, 0), seg=32)
    return dict(body=body, all=[body, mbase, mf, dome, peak, ridge, lampb, lamp, belt, buck, pouch, wr, wr2] + eyes + mo + ham)
