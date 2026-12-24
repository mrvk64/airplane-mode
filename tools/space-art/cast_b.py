# The space cast, part two.
from amlib import *
from mathutils import noise

LOOK = {
    'zib':     (0.25, 0.22, 74, '#FFD36B', '#D9572B', '#FFE9A8', '#7FE8FF', '#FFF1DE', 0.0),
    'wub':     (0.05, -0.05, 66, '#2B2A9E', '#0A0524', '#FF4FD8', '#3FF0FF', '#CFE8FF', 0.1),
    'vanta':   (0.10, 0.12, 74, '#E7467C', '#4B0F3A', '#FFB6E0', '#B58CFF', '#FFE9F6', 0.0),
    'brock':   (0.05, 0.10, 78, '#FFD84A', '#F0701E', '#FFF3B0', '#8FE8FF', '#FFF6E8', 0.0),
    'solenne': (0.10, 0.08, 62, '#7A1E8C', '#1A0A3E', '#FFB35A', '#FF5FA2', '#FFE9C8', -0.1),
    'trip':    (0.10, 0.05, 72, '#37D3C0', '#0E4F7A', '#FFF08A', '#7FF0FF', '#FFF1DE', 0.0),
    'fib':     (0.05, 0.08, 70, '#C8F56B', '#1E8C6A', '#FFE27A', '#7FF0FF', '#FFF6EE', 0.0),
    'doug':    (0.00, -0.18, 66, '#FF9AB4', '#D13A6A', '#FFFFFF', '#FFFFFF', '#FFFFFF', 0.0),
    'jar':     (0.12, 0.10, 72, '#F6B94A', '#7A3B1E', '#FFE27A', '#7FFFE0', '#FFF6E8', 0.0),
    'hayley':  (0.10, 0.12, 66, '#FF7A5A', '#6A1E6E', '#FFD27A', '#8FF4FF', '#FFFFFF', 0.0),
    'iris':    (0.02, 0.02, 80, '#123A5E', '#050817', '#FF8A5A', '#4FF0E0', '#FFF4E6', 0.0),
    'soup':    (4.10, -0.02, 68, '#5AB8E8', '#1E4E9E', '#FFD9A0', '#A8F0FF', '#FFF4E0', 0.0),
}


def zib():
    """Zib Zaskar, planet critic: eyes on stalks, eyelids that have seen it all."""
    sk = skin('#A77BFF', '#5A2FD0', rough=.32, sss=.4, coat=.6, belly='#F3D9FF', spots='#7A48E8', spot_scale=3.1, bump=.10)
    body = fuse([ball((0, 0, -.35), .80, scale=(1.02, .92, 1.0)), ball((0, .05, -1.15), 1.02, scale=(1.1, .95, .75)), tube([(-.30, -.05, .25, .20), (-.36, -.10, .62, .17), (-.40, -.16, .92, .20)]),
                 tube([(.30, -.05, .25, .20), (.36, -.10, .62, .17), (.42, -.16, .92, .20)]), tube([(-.70, -.2, -.6, .16), (-1.0, -.5, -.75, .13), (-.78, -.86, -.62, .15)])], sk, voxel=.04, smooth=10)
    em = eye_mat(iris='#F2C230', iris2='#FF8A2B', pupil=.34, iris_r=.64)
    lid = skin('#8F62F2', rough=.32, coat=.6)
    eyes = eye((-.42, -.22, .98), .335, (.02, -1, -.10), em, lid, top=4, bottom=48, tilt=8) + eye((.44, -.22, .98), .335, (.02, -1, -.10), em, lid, top=12, bottom=48, tilt=-10)
    mo = tube([(-.20, -.755, -.36, .03), (-.05, -.79, -.31, .038), (.12, -.775, -.33, .036), (.24, -.735, -.42, .02)], m=mat('lip', color='#5B1E6E', rough=.3, coat=.6))
    beret = mat('beret', color='#C4203F', rough=.85, sheen=.9, sheenr=.3)
    b1 = ball((.02, -.02, .47), 1, beret, (.50, .52, .16), (-14, 9, 0)); b2 = ball((.04, -.02, .65), .06, beret)
    sc = mat('scarf', color='#1F2B4D', rough=.8, sheen=.6)
    s1 = torus((0, -.01, -.66), .82, .15, sc, (7, 0, 0), scale=(1.03, .93, 1)); s2 = tube([(.36, -.74, -.68, .13), (.48, -1.0, -.86, .14), (.46, -1.10, -1.22, .16), (.52, -1.10, -1.42, .15)], m=sc)
    fk = mat('fork', color='#E6EDF5', metal=1, rough=.15)
    f = [tube([(-.80, -.90, -.80, .028), (-.72, -.95, -.25, .024), (-.68, -.97, .02, .04)], m=fk)] + [tube([(-.68 + dx, -.97, .02, .016), (-.68 + dx, -.98, .24, .012)], m=fk) for dx in (-.075, 0, .075)]
    mole = [ball((s * .5, -.60, -.52), .05, mat('mk', color='#6A3AD8', rough=.4), seg=16) for s in (-1, 1)]
    return dict(body=body, all=[body, mo, b1, b2, s1, s2] + eyes + f + mole)


def wub():
    """DJ Wub-9: a glowing jellyfish behind an equaliser visor."""
    def bell(n):
        co = n.coord('Object')
        x, y, z = n.sep(co)
        a = n.math('ARCTAN2', y, x)
        ribs = n.math('POWER', n.math('ABSOLUTE', n.math('SINE', n.math('MULTIPLY', a, 6.0))), 8.0)
        f = n.facing(.30)
        c = n.ramp(n.maprange(z, -.3, 1.05), [(0, '#FF5FD2'), (.45, '#8F6BFF'), (1, '#4FE9FF')])
        return {'color': c, 'emit': c, 'estr': n.math('ADD', n.math('MULTIPLY', n.math('POWER', f, 2.2), 1.25), n.math('MULTIPLY', ribs, .20))}
    bm_ = mat('bell', bell, rough=.03, trans=.92, ior=1.12, coat=1, coatr=.02)
    prof = [(.001, 1.05), (.30, 1.02), (.60, .88), (.84, .62), (.97, .28), (1.0, -.02), (.95, -.20), (.86, -.26), (.80, -.20), (.86, 0), (.84, .28), (.72, .56), (.50, .78), (.24, .90), (.001, .92)]
    dome = lathe(prof, bm_, (0, 0, .05), seg=128)
    for v in dome.data.vertices:   # a frilly hem
        if v.co.z < -.05:
            a = math.atan2(v.co.y, v.co.x)
            k = min(1, (-.05 - v.co.z) / .2)
            v.co.z += .06 * k * math.sin(a * 9)
            v.co.x *= 1 + .05 * k * math.sin(a * 9 + 1)
            v.co.y *= 1 + .05 * k * math.sin(a * 9 + 1)
    core = [ball((0, 0, .36), .34, glow('#FF9AF0', 2.4), (1, 1, .8)), ball((-.24, .1, .28), .17, glow('#7FE9FF', 2.2)), ball((.25, .08, .27), .17, glow('#FFC27A', 2.0))]
    vis = mat('visor', color='#07061A', rough=.05, coat=1)
    vs, fs = [], []
    K, H = 60, 10
    for i in range(K + 1):
        a = rad(-64 + 128 * i / K)
        for j in range(H + 1):
            t = j / H * 2 - 1
            r = 1.035 - .05 * t * t
            vs.append((r * math.sin(a), -r * math.cos(a), .27 + .215 * t))
    for i in range(K):
        for j in range(H):
            a = i * (H + 1) + j
            fs.append((a, a + H + 1, a + H + 2, a + 1))
    visor = mesh_ob('visor', vs, fs, vis)
    sd = visor.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .05; sd.offset = -1
    bars = []
    hs = [.3, .65, .45, .95, .7, .4, .55, 1.0, .75, .5, .85, .35, .6]
    for i, h in enumerate(hs):
        a = rad(-50 + 100 * i / (len(hs) - 1))
        for k in range(6):
            if k / 6 >= h:
                break
            c = ['#3FF0FF', '#5FD0FF', '#9A8CFF', '#FF6FE0', '#FF5F9E', '#FFD23F'][k]
            r = 1.05
            o = box((r * math.sin(a), -r * math.cos(a), .135 + k * .052), (.095, .02, .034), glow(c, 6), .008, (0, 0, math.degrees(a)), 2)
            bars.append(o)
    hm = mat('hp', color='#FFFFFF', rough=.22, coat=.8)
    cups = []
    for s in (-1, 1):
        cups += [cyl((s * 1.08, .08, .22), .30, .20, hm, (0, 90, 0), bevel=.06), torus((s * 1.20, .08, .22), .19, .035, glow('#FF4FD8', 6), (0, 90, 0), seg=48)]
    band = tube([(-1.08, .08, .42, .055), (-.98, .08, .86, .055), (-.55, .08, 1.22, .06), (.55, .08, 1.22, .06), (.98, .08, .86, .055), (1.08, .08, .42, .055)], m=hm)
    tm = mat('tent', color='#FFB0F0', rough=.05, trans=.75, ior=1.15, emit='#FF7AE0', estr=.55, coat=1)
    tm2 = mat('tent2', color='#A0F0FF', rough=.05, trans=.75, ior=1.15, emit='#5FE0FF', estr=.7, coat=1)
    ten = []
    rg = random.Random(4)
    for i in range(18):
        a = TAU * i / 18 + rg.uniform(-.1, .1)
        r = rg.uniform(.35, .84)
        ph = rg.uniform(0, 6)
        L = rg.uniform(1.0, 1.7)
        w = .055 if i % 3 else .095
        pts = [(r * math.cos(a) + .13 * math.sin(ph + k * 1.1) * k / 6, r * math.sin(a) + .10 * math.cos(ph + k * .9) * k / 6, -.12 - L * k / 6, w * (1 - k / 7.5)) for k in range(7)]
        ten.append(tube(pts, m=tm if i % 2 else tm2, seg=12))
        q = pts[-1]
        ten.append(ball(q[:3], .035, glow('#FFF0FF' if i % 2 else '#E0FFFF', 9), seg=16))
    return dict(body=dome, bars=bars, all=[dome, visor, band] + core + bars + cups + ten, ten=ten)


def vanta():
    """Countess Vanta: she decorates the void, and wears a galaxy as hair."""
    blk = mat('vanta', color='#0B0716', rough=.55, sheen=1.0, sheenr=.22, sheent=lin('#C08CFF'), coat=.25, coatr=.25)
    head = fuse([ball((0, 0, .12), .60, scale=(.92, .92, 1.16)), ball((0, -.10, -.38), .30, scale=(.95, .9, .9)), cyl((0, .04, -.80), .19, .7, bevel=0), ball((0, .05, -1.45), .72, scale=(1.25, .75, .62))], blk, voxel=.035, smooth=12)

    def gal(n):
        co = n.coord('Object')
        f = n.noise(co, 1.7, 9, .62, 1.2)
        g = n.noise(n.mapping(co, (1, 1, 1), (5, 2, 1)), 2.8, 9, .6, .8)
        col = n.ramp(f, [(.32, '#0A0524'), (.48, '#3B1A8C'), (.58, '#C23FB0'), (.70, '#FFB37A')])
        v = n.voronoi(co, 15); c = n.sep(n.voronoi(co, 15, out='Color'))
        s = n.math('MULTIPLY', n.math('LESS_THAN', v, n.math('ADD', .05, n.math('MULTIPLY', n.math('POWER', c[0], 5.0), .16))), n.math('GREATER_THAN', c[1], .4))
        em = n.mix(s, col, '#FFFFFF')
        return {'color': '#05030F', 'emit': em, 'estr': n.math('ADD', n.maprange(g, .35, .7, .35, 1.25), n.math('MULTIPLY', s, 5.0))}
    gm = mat('galaxy', gal, rough=.35, coat=.8, coatr=.05)
    hair = fuse([ball((0, .12, .72), .62, scale=(1.05, .95, .72)), ball((-.42, .10, .98), .42), ball((.40, .12, 1.06), .46), ball((.02, .14, 1.30), .46), ball((.24, .12, 1.56), .30), ball((.40, .10, 1.76), .17),
                 tube([(-.56, .1, .55, .22), (-.70, .0, .15, .20), (-.62, -.06, -.28, .13), (-.74, -.08, -.58, .06)]), tube([(.56, .1, .55, .22), (.70, .0, .15, .18), (.63, -.04, -.20, .12)])], gm, voxel=.035, smooth=9)
    em = eye_mat(iris='#FF4FA0', iris2='#FFD0F0', pupil=.30, iris_r=.62, white='#FFF4FF', slit=True, glow_s=.5)
    lid = mat('vlid', color='#3A1158', rough=.35, sheen=.8, coat=.5, film=420)
    eyes = eye((-.225, -.44, .20), .175, (.03, -1, -.02), em, lid, top=22, bottom=40, tilt=-16) + eye((.225, -.44, .20), .175, (.03, -1, -.02), em, lid, top=22, bottom=40, tilt=16)
    gold = mat('gold', color='#FFC54A', metal=1, rough=.16)
    lash = []
    for s in (-1, 1):
        for i in range(4):
            a = rad(28 + i * 18)
            x, z = s * (.225 + .16 * math.cos(a)), .23 + .11 * math.sin(a)
            lash.append(tube([(x, -.60, z, .012), (x + s * .07, -.64, z + .05, .009), (x + s * .12, -.63, z + .12, .002)], m=mat('la', color='#000000', rough=.4), k=5, seg=8))
    lips = [tube([(-.13, -.625, -.215, .012), (-.05, -.665, -.19, .032), (0, -.67, -.205, .026), (.05, -.665, -.19, .032), (.13, -.625, -.205, .012)], m=mat('lips', color='#FF2F7E', rough=.15, coat=1)),
            tube([(-.11, -.63, -.225, .012), (0, -.665, -.255, .038), (.11, -.63, -.215, .012)], m=mat('lips2', color='#FF2F7E', rough=.15, coat=1))]
    # a collar like a crescent moon
    col = []
    vs, fs = [], []
    K, J = 64, 10
    for i in range(K + 1):
        a = rad(-155 + 310 * i / K)
        w = math.cos(a / 2.0) ** .6 if abs(a) < math.pi else 0
        for j in range(J + 1):
            t = j / J
            r = .42 + t * (.75 + .45 * abs(math.sin(a)))
            z = -.95 + t * (.55 + .85 * max(0, math.cos(a)))
            vs.append((r * math.sin(a), .10 + r * math.cos(a) * .75, z))
    for i in range(K):
        for j in range(J):
            q = i * (J + 1) + j
            fs.append((q, q + J + 1, q + J + 2, q + 1))
    cm = mat('collar', color='#7A1450', rough=.6, sheen=1, sheenr=.3, sss=.1)
    co_ = mesh_ob('collar', vs, fs, cm)
    sd = co_.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .05
    edge = tube([tuple(vs[i * (J + 1) + J]) for i in range(0, K + 1, 4)], .035, gold, k=8)
    neck = [ball((.27 * math.sin(a), .03 - .27 * math.cos(a), -.86 - .05 * math.cos(a)), .05, gold, seg=20) for a in [rad(-80 + 160 * i / 8) for i in range(9)]]
    gem = ball((0, -.33, -1.02), .10, mat('gem', color='#7FF0FF', rough=0, trans=.9, ior=1.6, emit='#2FD0FF', estr=.6), (1, .6, 1.25), seg=6)
    ear = [ball((s * .56, -.10, -.18), .07, mat('ge', color='#7FF0FF', rough=0, trans=.8, ior=1.6, emit='#2FD0FF', estr=.6), (.8, .8, 1.5), seg=6) for s in (-1, 1)]
    return dict(body=head, all=[head, hair, co_, edge, gem] + eyes + lash + lips + neck + ear)


def brock():
    """Captain Brock Meteor: a heroic chin, a golden quiff, an old suit that still nearly fits."""
    sk = skin('#4FB3F2', '#2C7FD6', rough=.34, sss=.4, coat=.45, bump=.08)
    head = fuse([box((0, .02, .30), (1.10, .98, .95), bevel=.36, seg=6), box((0, -.05, -.26), (1.30, 1.0, .66), bevel=.22, seg=6), ball((-.105, -.50, -.44), .17), ball((.105, -.50, -.44), .17), ball((0, -.58, .06), .15, scale=(.8, 1, 1.3)),
                 cyl((0, .08, -.8), .42, .6, bevel=0), ball((-.66, .02, .15), .17, scale=(.6, .8, 1.1)), ball((.66, .02, .15), .17, scale=(.6, .8, 1.1))], sk, voxel=.04, smooth=9)
    em = eye_mat(iris='#2FC27A', iris2='#B9F56B', pupil=.34, iris_r=.62)
    lid = skin('#3F9FE6', rough=.34, coat=.45)
    eyes = eye((-.24, -.42, .33), .165, (.03, -1, .02), em, lid, top=22, bottom=38, tilt=4) + eye((.24, -.42, .33), .165, (.03, -1, .02), em, lid, top=36, bottom=42, tilt=-4)
    hm = mat('quiff', lambda n: {'color': n.ramp(n.noise(n.mapping(n.coord('Object'), (2, 2, 9)), 2.0, 5), [(.3, '#F2A81E'), (.7, '#FFE27A')])}, rough=.28, coat=.9, coatr=.08)
    q = fuse([ball((0, .16, .82), .62, scale=(.98, .9, .42)), tube([(-.45, .0, .84, .20), (-.20, -.38, 1.08, .24), (.18, -.50, 1.26, .24), (.50, -.34, 1.40, .17), (.62, -.12, 1.32, .06)]), tube([(-.40, .1, .92, .22), (0, -.12, 1.18, .27), (.40, -.10, 1.32, .18), (.62, .05, 1.38, .05)]),
              tube([(-.57, .05, .7, .10), (-.62, -.02, .4, .08), (-.61, -.05, .18, .03)]), tube([(.57, .05, .7, .10), (.62, -.02, .4, .08), (.61, -.05, .18, .03)])], hm, voxel=.03, smooth=5)
    brow = [tube([(-.42, -.53, .50, .03), (-.26, -.59, .545, .055), (-.10, -.60, .50, .03)], m=hm), tube([(.10, -.60, .55, .03), (.27, -.59, .67, .055), (.43, -.53, .62, .03)], m=hm)]
    mo = mouth(head, (.05, -.60, -.20), .34, .13, .24, (0, -7, 0), teeth=(7, 0, False), smile=.55, tongue=None, tooth_h=.95, tcol='#FFFFFF')
    suit = mat('suit', color='#F4F1EA', rough=.35, coat=.4)
    gold = mat('gold', color='#FFC23A', metal=1, rough=.2)
    body = fuse([ball((0, .1, -1.55), .95, scale=(1.35, .8, .72))], suit, voxel=.05, smooth=6)
    col = torus((0, .07, -.93), .50, .12, mat('cl', color='#E8323F', rough=.3, coat=.6), (4, 0, 0), scale=(1.05, .95, 1.1))
    star = []
    vs = []
    for i in range(10):
        a = TAU * i / 10 + math.pi / 2
        r = .21 if i % 2 == 0 else .09
        vs.append((r * math.cos(a), 0, r * math.sin(a)))
    vs.append((0, -.07, 0))
    st = mesh_ob('star', vs, [(i, (i + 1) % 10, 10) for i in range(10)], gold, False)
    st.location = (.46, -.62, -1.30); st.rotation_euler = (rad(-18), 0, rad(24))
    sh = [ball((s * 1.05, .1, -1.12), .30, gold, (1.1, 1, .7)) for s in (-1, 1)]
    spark = [tube([(.40 - d[0], -.93, -.13 - d[1], .001), (.40, -.93, -.13, .016), (.40 + d[0], -.93, -.13 + d[1], .001)], m=glow('#FFFFFF', 14), k=6, seg=8) for d in ((.13, 0), (0, .13))]
    return dict(body=head, all=[head, q, body, col, st] + eyes + brow + mo + sh + spark)


def solenne():
    """Solenne: an actual star. Plasma skin, a corona for hair, lashes."""
    def plasma(n):
        co = n.coord('Object')
        w = n.noise(co, 2.2, 5, .6, out=1)
        v = n.vmath('ADD', co, n.vmath('MULTIPLY', w, (.5, .5, .5)))
        a = n.noise(v, 5.5, 10, .68)
        cells = n.voronoi(v, 11)
        t = n.math('ADD', n.math('MULTIPLY', a, .8), n.math('MULTIPLY', cells, .35))
        f = n.facing(.42)
        col = n.ramp(t, [(.30, '#FFF6C8'), (.46, '#FFD24A'), (.60, '#FF9A2B'), (.78, '#F2551E')])
        col = n.mix(n.math('MULTIPLY', f, .9), col, '#FF5A1E')
        return {'color': '#000000', 'emit': col, 'estr': 1.25}
    body = ball((0, 0, 0), .92, mat('plasma', plasma, rough=1, spec=0), seg=96)
    # corona: thousands of glowing strands
    P, M = surface_points(body, 26000, 2, keep=lambda p, m: (m[:, 1] > -.62) | (np.hypot(p[:, 0], p[:, 2]) > .70))
    rg = np.random.default_rng(5)
    k = len(P)
    ang = np.arctan2(P[:, 2], P[:, 0])
    flame = .30 + .30 * np.abs(np.sin(ang * 3.5 + .6)) ** 2.2 + .22 * np.abs(np.sin(ang * 5.0 + 2)) ** 5 + rg.uniform(0, .16, k)
    D = M.copy(); D[:, 1] *= .35; D /= np.linalg.norm(D, axis=1)[:, None]
    T = np.stack([-D[:, 2], np.zeros(k), D[:, 0]], 1)
    S_ = 9
    pts = np.empty((k, S_, 3))
    ph = ang * 3.0
    for s in range(S_):
        t = s / (S_ - 1)
        pts[:, s] = P * .985 + D * (flame * t)[:, None] + T * (.17 * np.sin(ph + t * 3.4) * t * t + rg.normal(0, .012, k) * t)[:, None]
    cu = bpy.data.hair_curves.new('corona')
    cu.add_curves([S_] * k)
    cu.attributes['position'].data.foreach_set('vector', pts.reshape(-1).astype(np.float32))
    ra = cu.attributes.get('radius') or cu.attributes.new('radius', 'FLOAT', 'POINT')
    ra.data.foreach_set('value', np.tile(np.linspace(.0075, .0008, S_), k).astype(np.float32))
    m = bpy.data.materials.new('corona'); m.use_nodes = True
    n = N(m.node_tree)
    for x in list(n.nodes):
        n.nodes.remove(x)
    hi = n.new('ShaderNodeHairInfo')
    e = n.new('ShaderNodeEmission'); n.links.new(n.ramp(hi.outputs['Intercept'], [(0, '#FFE27A'), (.35, '#FF9A2B'), (.75, '#FF4A3C'), (1, '#C22A8C')]), e.inputs[0])
    n.links.new(n.maprange(hi.outputs['Intercept'], 0, 1, 1.5, .55), e.inputs[1])
    tr = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader')
    n.links.new(n.maprange(hi.outputs['Intercept'], .15, 1, .45, 1.0), mx.inputs[0]); n.links.new(e.outputs[0], mx.inputs[1]); n.links.new(tr.outputs[0], mx.inputs[2])
    o = n.new('ShaderNodeOutputMaterial'); n.links.new(mx.outputs[0], o.inputs[0])
    cu.materials.append(m)
    cor = link(bpy.data.objects.new('corona', cu))
    em = eye_mat(iris='#5A2FD0', iris2='#C08CFF', pupil=.42, iris_r=.78, white='#FFFFFF')
    lid = mat('sl', color='#FF7A2B', rough=.5, emit='#FF7A1E', estr=.85)
    eyes = eye((-.31, -.76, .10), .215, (-.02, -1, .05), em, lid, top=48, bottom=60, tilt=-5) + eye((.31, -.76, .10), .215, (-.02, -1, .05), em, lid, top=48, bottom=60, tilt=5)
    lash = []
    lm = mat('la', color='#3A0F2E', rough=.4)
    for s in (-1, 1):
        for i in range(4):
            a = rad(30 + i * 22)
            x, z = s * (.31 + .20 * math.cos(a)), .13 + .17 * math.sin(a)
            lash.append(tube([(x, -.95, z, .016), (x + s * .07, -1.0, z + .05, .012), (x + s * .13, -1.0, z + .13, .003)], m=lm, k=5, seg=8))
    mo = tube([(-.17, -.93, -.27, .012), (-.08, -.965, -.33, .028), (0, -.97, -.345, .032), (.08, -.965, -.33, .028), (.17, -.93, -.27, .012)], m=mat('lp', color='#C2185B', rough=.15, coat=1))
    ck = [ball((s * .50, -.76, -.16), 1, glow('#FF5F8A', 1.15), (.11, .05, .065)) for s in (-1, 1)]
    return dict(body=body, corona=cor, all=[body, cor, mo] + eyes + lash + ck)


def trip():
    """Trip Larynx: three mouths, three opinions, one headset."""
    sk = skin('#FF8A2B', '#E8431E', rough=.35, sss=.45, coat=.5, spots='#FFB65A', spot_scale=3.4, bump=.10)
    body = fuse([ball((0, 0, -.10), .92, scale=(1, .9, 1.25)), ball((0, .02, -1.15), .98, scale=(1.05, .85, .6)), ball((-.28, -.12, .92), .30), ball((.28, -.12, .92), .30)], sk, voxel=.045, smooth=11)
    em = eye_mat(iris='#2B7BE8', iris2='#7FE0FF', pupil=.38, iris_r=.66)
    lid = skin('#F2701E', rough=.35, coat=.5)
    eyes = eye((-.28, -.26, 1.0), .27, (-.10, -1, -.05), em, lid, top=50, bottom=65) + eye((.28, -.26, 1.0), .27, (.12, -1, .02), em, lid, top=38, bottom=65)
    m1 = mouth(body, (0, -.76, .42), .42, .19, .28, teeth=(6, 0, False), smile=.42, tooth_h=.42)
    m2 = mouth(body, (-.05, -.86, -.10), .30, .30, .28, teeth=(3, 2, False), smile=-.10, tooth_h=.22)
    m3 = mouth(body, (.08, -.84, -.66), .46, .13, .26, (0, 8, 0), teeth=(5, 0, True), smile=.30, tooth_h=.5)
    hm = mat('hs', color='#17203A', rough=.3, coat=.6)
    band = tube([(-.84, .0, .72, .06), (-.74, .05, 1.22, .055), (0, .08, 1.52, .06), (.74, .05, 1.22, .055), (.84, .0, .72, .06)], m=hm)
    cups = [cyl((s * .88, -.02, .60), .23, .18, hm, (0, 90, 0), bevel=.05) for s in (-1, 1)] + [torus((s * .98, -.02, .60), .13, .025, mat('rd', color='#FFD23F', rough=.3), (0, 90, 0), seg=40) for s in (-1, 1)]
    arm = tube([(.88, -.14, .52, .028), (.80, -.70, .36, .024), (.50, -1.02, .22, .024)], m=hm); foam = ball((.42, -1.06, .20), .10, mat('fo', color='#E8323F', rough=.95), (1.2, 1, 1))
    tie = mat('tie', color='#2B1E6E', rough=.5, coat=.2)
    bow = [ball((s * .22, -.92, -1.10), 1, tie, (.22, .08, .15), (0, s * 14, 0)) for s in (-1, 1)] + [ball((0, -.97, -1.10), .08, tie)]
    return dict(body=body, all=[body, band, arm, foam] + eyes + m1 + m2 + m3 + cups + bow)


def fib():
    """Fib: a gremlin with enormous ears and no impulse control."""
    sk = skin('#FF7FC8', '#E23F9E', rough=.36, sss=.5, coat=.45, belly='#FFE0F2', bump=.10, spots='#FF5FB4', spot_scale=4.2)
    inn = skin('#3FE0D0', rough=.45, sss=.5)
    parts = [ball((0, 0, .05), .78, scale=(1.08, .92, .92)), ball((0, .05, -.95), .62, scale=(1, .85, .95)), ball((0, -.62, .02), .10)]
    for s in (-1, 1):
        parts += [tube([(s * .60, .05, .30, .16), (s * 1.02, .02, .55, .28), (s * 1.42, .02, .84, .20), (s * 1.70, .02, 1.12, .04)]), tube([(s * .5, -.1, -.85, .13), (s * .78, -.42, -.70, .10), (s * .72, -.72, -.42, .12)])]
        parts += [ball((s * .72 + dx, -.80, -.33 + dz), .055) for dx, dz in ((-.08, .06), (0, .10), (.08, .06))]
    body = fuse(parts, sk, voxel=.034, smooth=7)
    for v in body.data.vertices:   # squash the ears front to back so they read as ears
        if abs(v.co.x) > .82 and v.co.z > .25:
            k = min(1, (abs(v.co.x) - .82) / .25)
            v.co.y = v.co.y * (1 - .55 * k) - .02 * k
    ears = [ball((s * 1.14, -.135, .66), 1, inn, (.36, .05, .14), (0, s * -34, 0)) for s in (-1, 1)]
    em = eye_mat(iris='#FFE23F', iris2='#FF9A1E', pupil=.42, iris_r=.80, slit=True, white='#FFFBE8')
    lid = skin('#F25FB4', rough=.36, coat=.45)
    eyes = eye((-.33, -.56, .24), .30, (.06, -1, .05), em, lid, top=70, bottom=70, tilt=-6) + eye((.33, -.56, .24), .30, (-.06, -1, .05), em, lid, top=56, bottom=70, tilt=10)
    mo = mouth(body, (0, -.66, -.24), .47, .22, .30, teeth=(8, 7, True), smile=.55, inner='#4A0F3A', tooth_h=.34)
    hair = fur(ball((0, .02, .74), .16, None, (1, 1, .5)), 900, .62, lambda p: lerpcol('#3FE0D0', '#B9FF6B', np.random.default_rng(2).random(len(p))), gravity=.25, wild=.55, clump=.9, root=.008, tip=.001, seed=4)
    gold = mat('gold', color='#FFC54A', metal=1, rough=.18)
    ring = [torus((1.30, -.10, .60), .10, .018, gold, (90, 0, 30), seg=40), torus((1.42, -.10, .74), .08, .016, gold, (90, 0, 30), seg=40)]
    fr = [ball((s * x, -.70, z), .024, mat('fr', color='#D42F8A', rough=.5), seg=12) for s in (-1, 1) for x, z in ((.52, -.02), (.60, .05), (.60, -.08))]
    return dict(body=body, all=[body, hair] + eyes + mo + ears + ring + fr)


def doug():
    """Flat Doug: a two-dimensional man who does not believe in depth."""
    def sheet(pts, y, th, col, smooth_n=0):
        vs = [(x, 0, z) for x, z in pts]
        ob = mesh_ob('sheet', vs, [tuple(range(len(vs)))], mat('fl', color=col, rough=.85, spec=.1), False)
        sd = ob.modifiers.new('s', 'SOLIDIFY'); sd.thickness = th; sd.offset = 0
        ob.location = (0, y, 0)
        return ob

    def oval(cx, cz, rx, rz, k=48, p=2.0):
        return [(cx + rx * math.copysign(abs(math.cos(a)) ** (2 / p), math.cos(a)), cz + rz * math.copysign(abs(math.sin(a)) ** (2 / p), math.sin(a))) for a in [TAU * i / k for i in range(k)]]
    root = empty()
    L = []
    L.append(sheet(oval(0, -1.38, .98, .62, p=2.6), .0, .03, '#16182B')); L.append(sheet(oval(0, -1.38, .92, .56, p=2.6), -.022, .015, '#FFD23F'))
    L.append(sheet(oval(0, .12, .86, .98, p=2.5), -.03, .03, '#16182B')); L.append(sheet(oval(0, .12, .80, .92, p=2.5), -.052, .015, '#2FD3C4'))
    L.append(sheet(oval(-.84, .02, .17, .22), -.028, .03, '#16182B')); L.append(sheet(oval(.84, .02, .17, .22), -.028, .03, '#16182B'))
    L.append(sheet(oval(-.84, .02, .115, .165), -.050, .015, '#2FD3C4')); L.append(sheet(oval(.84, .02, .115, .165), -.050, .015, '#2FD3C4'))
    for x, w in ((-.30, 0), (.32, 0)):
        L.append(sheet(oval(x, .30, .235, .27), -.066, .012, '#16182B')); L.append(sheet(oval(x, .30, .19, .225), -.076, .012, '#FFFFFF')); L.append(sheet(oval(x + .05, .24, .085, .10), -.086, .012, '#16182B'))
    lid1 = sheet([(-.54, .32), (-.06, .32), (-.06, .56), (-.54, .56)], -.092, .012, '#2FD3C4'); L.append(lid1)
    L.append(sheet([(-.55, .30), (-.05, .30), (-.05, .345), (-.55, .345)], -.10, .012, '#16182B'))
    L.append(sheet([(.06, .66), (.58, .80), (.60, .90), (.05, .76)], -.092, .014, '#16182B')); L.append(sheet([(-.60, .60), (-.08, .60), (-.08, .70), (-.60, .70)], -.092, .014, '#16182B'))
    L.append(sheet(oval(.02, -.02, .13, .17), -.086, .012, '#16182B')); L.append(sheet(oval(.02, -.015, .085, .125), -.096, .012, '#FF8FB0'))
    L.append(sheet([(-.34, -.42), (.30, -.30), (.32, -.38), (-.32, -.50)], -.086, .014, '#16182B'))
    L.append(sheet([(-.62, .95), (-.45, 1.32), (-.30, 1.02), (-.12, 1.42), (.06, 1.06), (.28, 1.40), (.38, 1.04), (.62, 1.24), (.64, .88), (.0, 1.02)], -.058, .03, '#7A2BE8'))
    L.append(sheet([(-.10, -.86), (.10, -.86), (.16, -1.40), (0, -1.62), (-.16, -1.40)], -.048, .02, '#FF3D81'))
    bpy.context.view_layer.update()
    for o in L:
        o.parent = root
    root.rotation_euler = (0, 0, rad(-30))
    wall = None
    return dict(body=root, root=root, all=[root] + L)


def jar():
    """Professor Jar: a brain in a jar, with spectacles, a mortarboard and tenure."""
    gl = thin('#F4FFFB', 1.1, .25)
    jarp = [(.001, -.98), (.60, -.98), (.70, -.92), (.72, -.80), (.72, .55), (.66, .74), (.52, .84), (.50, .96), (.46, .96), (.48, .82), (.61, .71), (.665, .54), (.665, -.80), (.64, -.88), (.56, -.92), (.001, -.92)]
    j = lathe(jarp, gl, seg=128)
    liq = lathe([(.001, -.90), (.55, -.90), (.63, -.86), (.655, -.78), (.655, .50), (.60, .62), (.001, .62)], thin('#F0FFF8', .10, .3, '#C8F8E0'), seg=128)

    def brainm(n):
        co = n.coord('Object')
        h = n.noise(co, 3.1, 2, .5, 1.6)
        r = n.math('ABSOLUTE', n.math('SUBTRACT', h, .5))
        g = n.maprange(r, 0, .055, 0, 1, True)
        return {'color': n.mix(g, '#C2385E', '#FF9DB4'), 'normal': n.bump(g, .9, .06)}
    br = fuse([ball((-.225, .0, .0), .36, scale=(.82, 1.12, .92)), ball((.225, .0, .0), .36, scale=(.82, 1.12, .92)), ball((0, .18, -.28), .20), tube([(0, .12, -.30, .10), (0, .12, -.55, .07), (.02, .10, -.74, .03)])], mat('brain', brainm, rough=.28, sss=.6, sscale=.10, coat=.9), voxel=.02, smooth=3, subsurf=1)
    br.location = (0, 0, .02)

    def folds(P, M):            # real folds, not only shading
        d = np.empty(len(P))
        for i, p in enumerate(P * 3.1):
            p = Vector(p)
            q = noise.noise(p + Vector((noise.noise(p) * 1.4, noise.noise(p + Vector((3, 1, 2))) * 1.4, 0)))
            d[i] = min(1, abs(q) / .11)
        off = -.050 * (1 - d) ** 1.5 - .075 * np.exp(-(P[:, 0] / .045) ** 2) * np.where(P[:, 2] > -.2, 1, .2)
        return P + M * off[:, None]
    displace(br, folds)
    brass = mat('brass', color='#D9A03F', metal=1, rough=.24)
    base = lathe([(.001, -1.42), (.86, -1.42), (.90, -1.36), (.90, -1.24), (.84, -1.18), (.80, -1.02), (.76, -.98), (.001, -.98)], brass, seg=96)
    cap = lathe([(.001, 1.16), (.44, 1.16), (.54, 1.12), (.56, 1.0), (.54, .94), (.001, .94)], brass, seg=96)
    lights = [ball((.86 * math.sin(a), -.86 * math.cos(a), -1.30), .045, glow(c, 8), seg=16) for a, c in zip([rad(x) for x in (-44, -26, 26, 44)], ('#FF5A5A', '#FFD23F', '#5AFF9A', '#5AC8FF'))]
    dial = [cyl((0, -.90, -1.30), .12, .05, mat('dw', color='#FFFBEF', rough=.4), (90, 0, 0), bevel=.01), torus((0, -.92, -1.30), .12, .018, brass, (90, 0, 0), seg=40), tube([(0, -.935, -1.30, .008), (.06, -.935, -1.235, .006)], m=mat('nd', color='#E8323F'))]
    dk = mat('mb', color='#1B1E33', rough=.6, sheen=.4)
    mb = [box((0, .02, 1.42), (1.02, 1.02, .05), dk, .012, (6, -8, 24)), lathe([(.001, 1.38), (.36, 1.36), (.40, 1.16), (.001, 1.16)], dk, rot=(4, -6, 0)), ball((0, .0, 1.46), .04, mat('bt', color='#FFC23A', rough=.4)), tube([(0, 0, 1.47, .014), (-.36, -.30, 1.42, .014), (-.50, -.52, 1.28, .014), (-.50, -.55, 1.02, .014)], m=mat('ts', color='#FFC23A', rough=.6)), ball((-.50, -.55, .95), .055, mat('ts2', color='#FFC23A', rough=.8), (.8, .8, 1.6))]
    gold = mat('gl', color='#2A2440', rough=.25, coat=.8)
    sp = []
    for s in (-1, 1):
        sp += [torus((s * .215, -.80, -.02), .165, .022, gold, (90, 0, 0), seg=56), ball((s * .215, -.80, -.02), .155, eye_mat(iris='#4FC8A0', iris2='#C8FFD8', pupil=.36, iris_r=.56), (1, .28, 1))]
    sp.append(tube([(-.06, -.82, .02, .018), (0, -.83, .05, .018), (.06, -.82, .02, .018)], m=gold))
    bw = mat('bow', color='#E8323F', rough=.45, coat=.3)
    bow = [ball((s * .17, -.78, -.62), 1, bw, (.17, .06, .12), (0, s * 14, 0)) for s in (-1, 1)] + [ball((0, -.81, -.62), .06, bw)]
    rg = random.Random(3)
    bub = [ball((rg.uniform(-.5, .5), rg.uniform(-.35, .35), rg.uniform(-.8, .5)), rg.uniform(.014, .045), thin('#FFFFFF', 1.2, .4), seg=16) for _ in range(34)]
    point((-.25, -.62, .45), 26, '#FFF1E0', .12); point((.35, .45, -.55), 16, '#7FFFD0', .15)
    return dict(body=j, all=[j, liq, br, base, cap] + lights + dial + mb + sp + bow + bub, brain=br)


def hayley():
    """Hayley Comet: always running, back every 76 years."""
    def ice(n):
        co = n.coord('Object')
        c = n.voronoi(co, 2.3)
        h = n.maprange(c, .10, .34, 0, 1, True)
        f = n.noise(co, 6, 8, .6)
        return {'color': n.mix(n.math('MULTIPLY', f, .8), '#C8F6FF', '#58C8F2'), 'normal': n.bump(n.math('ADD', h, n.math('MULTIPLY', f, .35)), .45, .06)}
    body = fuse([ball((0, 0, 0), .84), ball((-.52, .1, .34), .34), ball((.45, .15, .40), .36), ball((.42, 0, -.40), .38), ball((-.40, .05, -.42), .40)], mat('ice', ice, rough=.16, sss=.6, sscale=.25, coat=1, coatr=.05), voxel=.04, smooth=6)
    em = eye_mat(iris='#1F6FE8', iris2='#5FE0FF', pupil=.40, iris_r=.70)
    lid = mat('hl', color='#8FE4FA', rough=.2, sss=.5, sscale=.2, coat=1)
    eyes = eye((-.29, -.66, .10), .235, (-.05, -1, .06), em, lid, top=48, bottom=58, tilt=8) + eye((.29, -.66, .10), .235, (-.05, -1, .06), em, lid, top=48, bottom=58, tilt=-8)
    mo = mouth(body, (0, -.74, -.30), .32, .22, .28, teeth=(5, 0, False), smile=.55, tooth_h=.36)
    terry = mat('terry', color='#FF4F6A', rough=.95, sheen=.8)
    band = torus((0, .02, .42), .74, .105, terry, (-10, 0, 0), scale=(1.04, 1.0, 1.25)); st = torus((0, .02, .425), .80, .055, mat('ws', color='#FFFFFF', rough=.95), (-10, 0, 0), scale=(1.05, 1.0, .6))
    ck = [ball((s * .54, -.62, -.16), 1, mat('ch', color='#FF8FB0', rough=.6, sss=.5), (.12, .05, .075)) for s in (-1, 1)]
    # the tail, streaming back to the upper right
    P, M = surface_points(body, 15000, 3, keep=lambda p, m: (m[:, 1] > -.25))
    rg = np.random.default_rng(8); k = len(P); S_ = 10
    W = np.array([.80, .70, .62]); W = W / np.linalg.norm(W)
    L = rg.uniform(.8, 3.6, k) * (.5 + .7 * np.clip(M @ W, 0, 1))
    pts = np.empty((k, S_, 3)); ph = rg.uniform(0, 6, k)
    for s in range(S_):
        t = s / (S_ - 1)
        wob = np.stack([np.sin(ph + t * 5), np.cos(ph * 1.3 + t * 4), np.sin(ph * .7 + t * 6)], 1) * (.05 * t)
        pts[:, s] = P + M * (.16 * min(1, t * 4) * (1 - t * .6)) + W * (L * t)[:, None] + wob
    cu = bpy.data.hair_curves.new('tail'); cu.add_curves([S_] * k)
    cu.attributes['position'].data.foreach_set('vector', pts.reshape(-1).astype(np.float32))
    ra = cu.attributes.get('radius') or cu.attributes.new('radius', 'FLOAT', 'POINT')
    ra.data.foreach_set('value', np.tile(np.linspace(.013, .002, S_), k).astype(np.float32))
    m = bpy.data.materials.new('tail'); m.use_nodes = True
    n = N(m.node_tree)
    for x in list(n.nodes):
        n.nodes.remove(x)
    hi = n.new('ShaderNodeHairInfo'); e = n.new('ShaderNodeEmission')
    n.links.new(n.ramp(hi.outputs['Intercept'], [(0, '#FFFFFF'), (.2, '#9FF4FF'), (.55, '#3FA8FF'), (1, '#8A5CFF')]), e.inputs[0]); n.links.new(n.maprange(hi.outputs['Intercept'], 0, 1, 1.7, .5), e.inputs[1])
    tr = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader')
    n.links.new(n.maprange(hi.outputs['Intercept'], 0, 1, .55, 1.0), mx.inputs[0]); n.links.new(e.outputs[0], mx.inputs[1]); n.links.new(tr.outputs[0], mx.inputs[2])
    o = n.new('ShaderNodeOutputMaterial'); n.links.new(mx.outputs[0], o.inputs[0]); cu.materials.append(m)
    tail = link(bpy.data.objects.new('tail', cu))
    dr = [ball((x, y, z), r, glass('#E8FCFF', 0, 1.33), (1, 1, 1.3), seg=20) for x, y, z, r in ((-.72, -.55, .55, .05), (-.86, -.42, .30, .035), (.84, -.50, .10, .04))]
    return dict(body=body, all=[body, tail, band, st] + eyes + mo + ck + dr, tail=tail)


def nebula_iris(n, seed=0.0):
    """An iris that is a nebula: used for Iris and for the staring channel."""
    co = n.coord('Object')
    d = n.vmath('NORMALIZE', co)
    x, y, z = n.sep(d)
    r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', z, z)))
    a = n.math('ARCTAN2', z, x)
    sw = n.math('ADD', a, n.math('MULTIPLY', r, 2.6))
    v = n.comb(n.math('MULTIPLY', n.math('COSINE', sw), n.math('ADD', r, .35)), n.math('MULTIPLY', n.math('SINE', sw), n.math('ADD', r, .35)), n.math('ADD', n.math('MULTIPLY', r, .8), seed))
    f1 = n.noise(v, 3.0, 11, .64, .9)
    f2 = n.noise(n.mapping(v, (1, 1, 1), (3, 7, 2)), 5.2, 10, .62, .6)
    fib = n.noise(n.comb(n.math('MULTIPLY', a, 9.0), n.math('MULTIPLY', r, 1.0), 2.0), 2.0, 5, .65)
    t = n.math('ADD', n.math('MULTIPLY', f1, .75), n.math('MULTIPLY', fib, .32))
    col = n.ramp(t, [(.30, '#08142E'), (.42, '#0E6E8C'), (.52, '#2FE0C8'), (.62, '#FFD27A'), (.74, '#FF6A3C'), (.88, '#E83F8C')])
    glowr = n.maprange(r, .26, .46, 1, 0, True)
    col = n.mix(n.math('MULTIPLY', glowr, .85), col, '#FFF0B8')
    return x, y, z, r, a, col, f2


def iris():
    """Iris Vast: one enormous eye, and a nebula where the iris should be."""
    def em(n):
        x, y, z, r, a, col, f2 = nebula_iris(n)
        co = n.coord('Object')
        v = n.voronoi(co, 24); c = n.sep(n.voronoi(co, 24, out='Color'))
        st = n.math('MULTIPLY', n.math('LESS_THAN', v, n.math('ADD', .035, n.math('MULTIPLY', n.math('POWER', c[0], 6.0), .14))), n.math('GREATER_THAN', c[1], .35))
        R = .66
        inside = n.maprange(r, R - .012, R + .012, 1, 0, True)
        ring = n.maprange(r, R * .86, R, 0, .85, True)
        pup = n.maprange(r, .235, .262, 1, 0, True)
        icol = n.mix(ring, col, '#04030C')
        vein = n.noise(co, 5, 10, .7, 2.0)
        vm = n.math('MULTIPLY', n.maprange(n.math('ABSOLUTE', n.math('SUBTRACT', vein, .5)), 0, .012, 1, 0, True), n.maprange(r, .72, .98, 0, .55, True))
        white = n.mix(vm, '#FFFDF8', '#FF9A9A')
        front = n.math('LESS_THAN', y, 0.0)
        ins = n.math('MULTIPLY', inside, front)
        c0 = n.mix(ins, white, icol)
        c0 = n.mix(n.math('MULTIPLY', pup, front), c0, '#020106')
        e = n.mix(ins, '#000000', icol)
        e = n.mix(n.math('MULTIPLY', pup, front), e, n.mix(st, '#010108', '#FFFFFF'))
        return {'color': c0, 'emit': e, 'estr': n.math('ADD', .55, n.math('MULTIPLY', n.math('MULTIPLY', st, pup), 2.0))}
    ball_ = ball((0, 0, 0), .98, mat('neb', em, rough=.10, coat=1, coatr=.0, spec=.5, sss=.08, sscale=.05), seg=128)
    cornea = ball((0, -.43, 0), .64, thin('#FFFFFF', .8, .3), (1, .92, 1), seg=96)
    cornea.visible_shadow = False
    sk = skin('#1FB8A8', '#0E6E8C', rough=.36, sss=.45, coat=.5, spots='#5FF0D0', spot_scale=2.6, bump=.12)
    lids = eye((0, 0, 0), .985, (0, -1, 0), None, sk, top=40, bottom=50, thick=.13, iris='#ffffff')
    bpy.data.objects.remove(lids[0]); lids = lids[1:]
    lash = []
    lm = mat('la', color='#0A0F2E', rough=.35, coat=.5)
    for i in range(9):
        th = rad(28 + 124 * i / 8)
        ph = rad(40)
        R = 1.10
        p = Vector((R * math.cos(th), -R * math.sin(th) * math.cos(ph), R * math.sin(th) * math.sin(ph)))
        o = Vector((math.cos(th) * .55, -.62, .95)).normalized()
        lash.append(tube([tuple(p) + (.036,), tuple(p + o * .20 + Vector((0, 0, .02))) + (.026,), tuple(p + o * .36 + Vector((math.cos(th) * .06, .04, .14))) + (.004,)], m=lm, k=8, seg=10))
    strap = mat('strap', color='#FF7A45', rough=.6)
    cam_b = box((.72, -.98, -.92), (.62, .30, .42), mat('camb', color='#15182B', rough=.4, coat=.4), .07, (0, 0, 14)); cam_t = box((.70, -.98, -.68), (.26, .24, .14), mat('camt', color='#C9D3DE', metal=1, rough=.3), .04, (0, 0, 14))
    ln = [cyl((.68, -1.18, -.92), .155, .18, mat('camb2', color='#23273F', rough=.3, coat=.5), (90, 0, 14), bevel=.02), ball((.655, -1.27, -.92), .115, mat('lens', color='#3A1E8C', rough=.02, coat=1, film=460), (1, .35, 1))]
    return dict(body=ball_, all=[ball_, cornea, cam_b, cam_t] + lids + lash + ln, lids=lids)


def soup():
    """Judge Soup: presiding. The eyes are eggs, the brows are noodles, the wig is horsehair."""
    cer = mat('cer', lambda n: (lambda z: {'color': n.mix(n.math('MULTIPLY', n.math('GREATER_THAN', z, .02), n.math('LESS_THAN', z, .13)), '#FFFCF4', '#D9382F')})(n.sep(n.coord('Object'))[2]), rough=.12, coat=1, sss=.15, sscale=.05)
    bowl = lathe([(.001, -.80), (.46, -.80), (.50, -.74), (.50, -.64), (.82, -.42), (1.12, -.05), (1.22, .28), (1.24, .33), (1.18, .34), (1.14, .27), (1.04, -.04), (.76, -.36), (.001, -.52)], cer, seg=160)

    def broth(n):
        co = n.coord('Object')
        f = n.noise(co, 3.2, 6, .6, .6)
        o = n.voronoi(n.vmath('ADD', co, n.vmath('MULTIPLY', n.noise(co, 2, 3, out=1), (.25, .25, .25))), 4.6)
        ring = n.maprange(n.math('ABSOLUTE', n.math('SUBTRACT', o, .20)), 0, .035, 1, 0, True)
        return {'color': n.mix(n.math('MULTIPLY', ring, .5), n.ramp(f, [(.35, '#E8701E'), (.7, '#FFB03F')]), '#FFE08A'), 'normal': n.bump(n.noise(co, 5, 3), .12, .03)}
    su = ball((0, 0, .15), 1, mat('broth', broth, rough=.05, coat=1, sss=.35, sscale=.12), (1.10, 1.10, .055), seg=96)
    wm, ym = mat('eggw', color='#FFFFFF', rough=.22, sss=.5, sscale=.08, coat=.6), mat('eggy', color='#FFB01E', rough=.25, sss=.5, coat=.6)
    pm = mat('pu', color='#120A1E', rough=.1, coat=1)
    eg = []
    for s in (-1, 1):
        eg += [ball((s * .42, -.10, .23), 1, wm, (.36, .37, .13), (0, 0, s * -8)), ball((s * .41, -.12, .30), 1, ym, (.215, .215, .12)), ball((s * .385, -.20, .385), 1, pm, (.105, .105, .06))]
        eg += [ball((s * .385 + .035, -.17, .44), .026, glow('#FFFFFF', 6), seg=12)]
    nm = mat('noodle', color='#FFE9A8', rough=.25, sss=.5, coat=.6)
    nood = [tube([(-.80, .34, .30, .045), (-.46, .40, .42, .06), (-.10, .20, .40, .05)], m=nm), tube([(.80, .34, .30, .045), (.46, .40, .42, .06), (.10, .20, .40, .05)], m=nm),
            tube([(-.36, -.76, .24, .035), (-.18, -.66, .28, .05), (0, -.635, .29, .055), (.18, -.66, .28, .05), (.36, -.76, .24, .035)], m=nm)]
    rg = random.Random(5)
    for i in range(7):
        a = rg.uniform(0, TAU); r = rg.uniform(.80, .96)
        pts = [(r * math.cos(a + k * .22), r * math.sin(a + k * .22), .20 + .03 * math.sin(k * 2 + i), .032) for k in range(6)]
        nood.append(tube(pts, m=nm))
    gm = mat('gr', color='#4FC23F', rough=.4, sss=.3); cm = mat('car', color='#FF6A1E', rough=.35, sss=.4, coat=.4)
    veg = [torus((x, y, .24), .055, .018, gm, (rg.uniform(-15, 15), rg.uniform(-15, 15), 0), seg=24, rseg=10) for x, y in ((-.10, .42), (.18, .52), (-.80, -.32), (.82, -.28), (.55, -.62), (-.58, -.66), (.02, -.88))] + [cyl((x, y, .225), .11, .05, cm, (rg.uniform(-12, 12), rg.uniform(-12, 12), 0), bevel=.015, seg=32) for x, y in ((-.86, .12), (.88, .14), (.30, -.86), (-.30, -.90))]
    # the wig: rolls of white curls over the back of the bowl
    wig_m = mat('wig', color='#FFFDF5', rough=.75, sss=.4, sscale=.1, sheen=.5)
    wig = []
    for row, (rr, z, cnt, sz) in enumerate(((1.16, .42, 13, .17), (1.06, .66, 12, .17), (.86, .86, 10, .16), (.58, 1.0, 7, .16), (.25, 1.08, 4, .16))):
        for i in range(cnt):
            a = rad(8 + 164 * (i + .5 * (row % 2)) / (cnt - (0 if row % 2 else 1)))
            if a > rad(174):
                continue
            wig.append(torus((rr * math.cos(a), rr * math.sin(a) * .95 + .02, z), sz * .60, sz * .48, wig_m, (90, 0, math.degrees(a) + 90), seg=28, rseg=14))
    for s in (-1, 1):
        for k in range(4):
            wig.append(torus((s * (1.22 + .02 * k), .08 - .10 * k, .30 - .235 * k), .105, .082, wig_m, (90, 0, 90 + s * 18), seg=28, rseg=14))
    wood = mat('wood', lambda n: {'color': n.ramp(n.noise(n.mapping(n.coord('Object'), (6, 6, .8)), 3, 6), [(.3, '#6B3416'), (.7, '#B5682F')])}, rough=.3, coat=.7)
    gav = [cyl((1.02, -1.02, -.28), .19, .46, wood, (0, 90, 28), bevel=.04), cyl((1.02, -1.02, -.28), .20, .07, mat('gb', color='#FFC54A', metal=1, rough=.2), (0, 90, 28), bevel=.01), tube([(1.02, -1.02, -.30, .045), (1.12, -1.18, -.62, .04), (1.22, -1.34, -.96, .055)], m=wood)]
    return dict(body=bowl, all=[bowl, su] + eg + nood + veg + wig + gav, eggs=eg)
