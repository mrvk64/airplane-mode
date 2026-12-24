# Twelve aliens the player can be. Small, simple, very huggable.
from amlib import *

LOOK = {
    'p_blip':   (0.10, 0.05, 70, '#FFC27A', '#F2701E', '#FFF08A', '#7FF0FF', '#FFF6E8', 0.0),
    'p_noodle': (0.05, 0.10, 70, '#7FF0E0', '#1E8CA8', '#FFE27A', '#FFFFFF', '#FFF6EE', 0.0),
    'p_moss':   (0.10, 0.05, 72, '#FFB6D0', '#D9467C', '#FFF08A', '#8FF4FF', '#FFF6E8', 0.0),
    'p_lava':   (0.10, 0.02, 72, '#5A2B6E', '#120A28', '#FF8A3C', '#5CE1FF', '#FFE9D0', 0.1),
    'p_astro':  (0.10, 0.08, 72, '#4F7BFF', '#141E6E', '#FFB35A', '#8FF4FF', '#FFFFFF', 0.0),
    'p_ghost':  (0.05, 0.02, 72, '#7A5CFF', '#1E1258', '#FF8FD8', '#7FF0FF', '#FFFFFF', 0.0),
    'p_cubo':   (0.15, 0.02, 72, '#FF8A8A', '#C22A5E', '#FFF08A', '#7FF0FF', '#FFFFFF', 0.0),
    'p_octo':   (0.10, 0.02, 70, '#A8F0C8', '#1FA08C', '#FFE27A', '#FFFFFF', '#FFF6E8', 0.0),
    'p_cactus': (0.05, 0.05, 70, '#FFE08A', '#F29A2B', '#FFFFFF', '#8FF4FF', '#FFF6E8', 0.0),
    'p_moon':   (0.05, 0.02, 68, '#3A3F9E', '#0C0F3A', '#FFD27A', '#8FC8FF', '#FFF6E8', 0.05),
    'p_frog':   (0.10, 0.08, 72, '#FFA8E0', '#8C3FD0', '#FFF08A', '#7FF0FF', '#FFFFFF', 0.0),
    'p_tricat': (0.10, 0.08, 72, '#8FE8FF', '#2B6EE8', '#FFE27A', '#FFB6E0', '#FFF6E8', 0.0),
}


def p_blip():
    sk = skin('#28CFC0', '#0E8CA8', rough=.32, sss=.45, coat=.6, belly='#D8FFF0', spots='#5FF0D8', spot_scale=3, bump=.08)
    b = fuse([ball((0, 0, -.25), .95, scale=(1.05, .92, .95)), tube([(0, 0, .55, .12), (.06, -.02, .85, .10), (.02, -.06, 1.12, .12)]), ball((-.95, -.1, -.45), .22), ball((.95, -.1, -.45), .22), ball((-.4, -.1, -1.12), .27), ball((.4, -.1, -1.12), .27)], sk, voxel=.04, smooth=9)
    tip = ball((.02, -.08, 1.28), .20, mat('tp', color='#FFD23F', rough=.2, coat=1, emit='#FFB01E', estr=.5))
    e = eye_mat(iris='#7A3FE8', iris2='#E0B0FF', pupil=.44, iris_r=.76); l = skin('#1FBDB0', coat=.6)
    ey = eye((-.32, -.68, .02), .27, (.03, -1, .08), e, l, top=60, bottom=66) + eye((.32, -.68, .02), .27, (-.03, -1, .08), e, l, top=60, bottom=66)
    mo = mouth(b, (0, -.82, -.40), .24, .17, .22, smile=.5)
    ck = [ball((s * .62, -.70, -.26), 1, mat('c', color='#FF8FB0', rough=.6, sss=.5), (.12, .05, .07)) for s in (-1, 1)]
    return dict(body=b, all=[b, tip] + ey + mo + ck)


def p_noodle():
    sk = skin('#FF7FB0', '#D93A8E', rough=.32, sss=.45, coat=.6, spots='#FFC0D8', spot_scale=4, bump=.08)
    b = fuse([tube([(0, .05, -1.5, .62), (0, 0, -.7, .50), (0, 0, .1, .48), (0, 0, .8, .50)]), tube([(-.42, -.05, -.55, .12), (-.85, -.30, -.40, .10), (-.95, -.42, -.02, .12)]), tube([(.42, -.05, -.55, .12), (.85, -.30, -.72, .10), (.92, -.50, -1.0, .12)])], sk, voxel=.04, smooth=9)
    e = eye_mat(iris='#1F9E6A', iris2='#C8FF8A', pupil=.42, iris_r=.74); l = skin('#F06AA0', coat=.6)
    ey = []
    for x, z, r in ((-.25, .55, .22), (.25, .55, .22), (0, .96, .20)):
        ey += eye((x, -.40, z), r, (x * .1, -1, .02), e, l, top=54, bottom=62)
    mo = mouth(b, (0, -.44, .12), .24, .20, .24, teeth=(2, 0, False), smile=.4)
    h = [tube([(x * .4, 0, 1.2, .035), (x * 1.0, -.02, 1.45, .03), (x * 1.7, -.04, 1.52, .045)], m=mat('h', color='#FFD23F', rough=.3, coat=.6)) for x in (-.28, 0.02, .28)]
    return dict(body=b, all=[b] + ey + mo + h)


def p_moss():
    b = fuse([ball((0, 0, -.15), .95, scale=(1, .92, 1.1)), ball((-.45, 0, .72), .30), ball((.45, 0, .72), .30)], mat('ms', color='#4FB83F', rough=.8), voxel=.05, smooth=8)
    face = lambda p: np.exp(-((p[:, 0] / .52) ** 2 + ((p[:, 2] - .02) / .42) ** 2)) * (p[:, 1] < -.3)
    F = fur(b, 100000, .26, lambda p: lerpcol('#4FC83F', '#DFFF7A', (p[:, 2] + 1.0) / 2.0 + .25 * np.sin(p[:, 0] * 7) * .5), gravity=.35, wild=.4, clump=.7, lenfn=lambda p: 1 - .72 * face(p), seed=6)
    e = eye_mat(iris='#E8702B', iris2='#FFD27A', pupil=.46, iris_r=.80); l = skin('#7FCC4F', coat=.3)
    ey = eye((-.28, -.74, .12), .25, (.02, -1, .05), e, l, top=60, bottom=62) + eye((.28, -.74, .12), .25, (-.02, -1, .05), e, l, top=60, bottom=62)
    n_ = ball((0, -.98, -.06), 1, mat('n', color='#FF7A9E', rough=.25, coat=1), (.10, .07, .075))
    mo = tube([(-.17, -.95, -.23, .014), (-.08, -.98, -.29, .02), (0, -.985, -.25, .02), (.08, -.98, -.29, .02), (.17, -.95, -.23, .014)], m=mat('m', color='#1E5A2B', rough=.5))
    fl = [ball((.42 + .13 * math.cos(a), -.52, .98 + .13 * math.sin(a)), .085, mat('p', color='#FFFFFF', rough=.5, sss=.4), (1, .5, 1)) for a in [TAU * i / 6 for i in range(6)]] + [ball((.42, -.58, .98), .075, mat('pc', color='#FFC21F', rough=.5))]
    return dict(body=b, all=[b, F, n_, mo] + ey + fl)


def p_lava():
    def rock(n):
        co = n.coord('Object')
        w = n.vmath('ADD', co, n.vmath('MULTIPLY', n.noise(co, 2.2, 4, out=1), (.35, .35, .35)))
        nd = n.new('ShaderNodeTexVoronoi', feature='DISTANCE_TO_EDGE'); n.links.new(w, nd.inputs['Vector']); nd.inputs['Scale'].default_value = 2.6
        d = nd.outputs[0]
        cr = n.maprange(d, .015, .07, 1, 0, True)
        return {'color': n.ramp(n.noise(co, 7, 8, .6), [(.3, '#1E1624'), (.7, '#4A3648')]), 'normal': n.bump(n.math('ADD', n.maprange(d, 0, .12, 0, 1, True), n.math('MULTIPLY', n.noise(co, 9, 9, .65), .4)), .9, .09),
                'emit': n.ramp(n.maprange(d, 0, .06), [(0, '#FFE27A'), (.5, '#FF7A1E'), (1, '#D9240F')]), 'estr': n.math('MULTIPLY', cr, 5.0)}
    b = fuse([ball((0, 0, -.1), .92, scale=(1.05, .95, 1)), box((-.6, .1, .35), (.5, .5, .5), rot=(20, 30, 10)), box((.62, .1, .25), (.55, .5, .55), rot=(10, -25, 30)), box((0, .1, .75), (.6, .6, .4), rot=(5, 12, 40)), ball((-1.0, -.1, -.5), .28), ball((1.0, -.1, -.5), .28), ball((-.42, -.05, -1.05), .3), ball((.42, -.05, -1.05), .3)], mat('rock', rock, rough=.7), voxel=.045, smooth=3)
    e = eye_mat(iris='#FF8A1E', iris2='#FFF08A', pupil=.36, iris_r=.80, glow_s=1.6); l = mat('rl', color='#3A2A3A', rough=.6)
    ey = eye((-.31, -.76, .10), .24, (.03, -1, .05), e, l, top=44, bottom=56, tilt=-9) + eye((.31, -.76, .10), .24, (-.03, -1, .05), e, l, top=44, bottom=56, tilt=9)
    mo = mouth(b, (0, -.82, -.34), .26, .14, .2, inner='#FF6A1E', tongue=None, teeth=(2, 0, False), smile=.4)
    fl = []
    rg = random.Random(3)
    for i in range(7):
        x = -.36 + i * .12
        fl.append(tube([(x, .05, .92, .10), (x + rg.uniform(-.08, .08), .03, 1.12, .085), (x + rg.uniform(-.12, .12), 0, 1.25 + .22 * math.sin(i / 6 * math.pi) + rg.uniform(0, .12), .01)], m=mat('fl', lambda n: {'color': '#000000', 'emit': n.ramp(n.maprange(n.sep(n.coord('Object'))[2], .9, 1.5), [(0, '#FFF0A0'), (.5, '#FF9A2B'), (1, '#F23A1E')]), 'estr': 2.6})))
    return dict(body=b, all=[b] + ey + mo + fl)


def p_astro():
    wh = mat('w', color='#FFFFFF', rough=.3, coat=.7)
    hel = ball((0, 0, .18), .98, wh, (1.05, 1, .98), seg=96)
    def vis(n):
        co = n.coord('Object')
        f = n.noise(co, 1.3, 9, .62, 1.0); g = n.noise(n.mapping(co, (1, 1, 1), (5, 2, 1)), 2.0, 9, .6)
        col = n.ramp(f, [(.30, '#0A0628'), (.45, '#2B1F9E'), (.56, '#D93FA8'), (.68, '#FFB35A'), (.8, '#FFF0C0')])
        v = n.voronoi(co, 14); c = n.sep(n.voronoi(co, 14, out='Color'))
        s = n.math('MULTIPLY', n.math('LESS_THAN', v, n.math('ADD', .04, n.math('MULTIPLY', n.math('POWER', c[0], 5.0), .16))), n.math('GREATER_THAN', c[1], .45))
        return {'color': '#05030F', 'emit': n.mix(s, col, '#FFFFFF'), 'estr': n.math('ADD', n.maprange(g, .35, .7, .4, 1.3), n.math('MULTIPLY', s, 4.0))}
    v = ball((0, -.36, .16), .80, mat('vis', vis, rough=.03, coat=1), (1.0, .86, .80), seg=96)
    rim = torus((0, -.62, .16), .72, .09, mat('rm', color='#FF7A45', rough=.3, coat=.7), (90, 0, 0), scale=(1.03, .84, 1))
    ears = [cyl((s * 1.02, 0, .18), .24, .18, mat('er', color='#FF7A45', rough=.3, coat=.7), (0, 90, 0), bevel=.05) for s in (-1, 1)]
    ant = [tube([(1.06, 0, .3, .03), (1.18, 0, .95, .02)], m=mat('a', color='#D5DEE8', metal=1, rough=.2)), ball((1.18, 0, 1.0), .07, glow('#5CF4FF', 7))]
    suit = fuse([ball((0, .1, -1.45), .85, scale=(1.35, .85, .75))], wh, voxel=.05, smooth=5)
    col = torus((0, .04, -.82), .62, .13, mat('cl', color='#C9D3E8', metal=.8, rough=.25))
    pt = [box((s * .42, -.62, -1.42), (.42, .08, .26), mat('pp', color='#2B3F9E', rough=.4, coat=.4), .05, (-18, 0, s * 18)) for s in (-1, 1)] + [ball((-.52 + i * .13, -.70, -1.38), .038, glow(c, 4), seg=12) for i, c in enumerate(('#FF5A5A', '#FFD23F', '#5AFF9A'))]
    # two star eyes shine through
    st = [ball((s * .27, -1.03 + .02, .20), 1, glow('#FFFFFF', 5), (.075, .02, .12)) for s in (-1, 1)]
    sm = tube([(-.12, -1.045, -.02, .010), (0, -1.05, -.065, .018), (.12, -1.045, -.02, .010)], m=glow('#FFFFFF', 5))
    return dict(body=hel, all=[hel, v, rim, suit, col, sm] + ears + ant + pt + st)


def p_ghost():
    def g(n):
        f = n.facing(.35)
        z = n.sep(n.coord('Object'))[2]
        c = n.ramp(n.maprange(z, -1.3, 1.0), [(0, '#FF8FE8'), (.5, '#B8A8FF'), (1, '#E8FFFF')])
        return {'color': c, 'emit': c, 'estr': n.math('ADD', .10, n.math('MULTIPLY', n.math('POWER', f, 1.6), .95))}
    pts = [ball((0, 0, .15), .85, scale=(1, .9, 1.05)), cyl((0, 0, -.45), .84, 1.0, r2=.80, bevel=0)] + [ball((.66 * math.cos(a), .55 * math.sin(a), -1.02 + .06 * math.sin(a * 3)), .27) for a in [TAU * i / 7 for i in range(7)]] + [ball((-.95, -.12, -.2), .2), ball((.95, -.12, .0), .2), ball((-.8, -.05, -.18), .2), ball((.8, -.05, -.05), .2)]
    b = fuse(pts, mat('gh', g, rough=.05, trans=.85, ior=1.10, coat=1), voxel=.04, smooth=9)
    dk = mat('dk', color='#1E1258', rough=.1, coat=1)
    ey = [ball((s * .28, -.78, .24), 1, dk, (.145, .07, .20)) for s in (-1, 1)] + [ball((s * .28 + .045, -.855, .32), .045, glow('#FFFFFF', 5), seg=16) for s in (-1, 1)]
    mo = ball((0, -.82, -.10), 1, dk, (.075, .05, .085))
    ck = [ball((s * .52, -.72, .04), 1, glow('#FF7AB8', 1.4), (.11, .04, .06)) for s in (-1, 1)]
    cr = lathe([(.30, 0), (.32, .02), (.34, .16), (.33, .17), (.31, .16), (.29, .02)], mat('cr', color='#FFC54A', metal=1, rough=.15), (.08, 0, 1.0), rot=(-4, 10, 0))
    sp = [ball((.08 + .33 * math.cos(a), .33 * math.sin(a), 1.20 - .06 * math.cos(a)), .05, mat('sp', color='#FFC54A', metal=1, rough=.15), seg=16) for a in [TAU * i / 7 for i in range(7)]]
    core = [ball((0, .1, .0), .22, glow('#FFD0F8', 1.5))]
    return dict(body=b, all=[b, mo, cr] + ey + ck + sp + core)


def p_cubo():
    y = mat('y', color='#FFC21F', rough=.25, coat=.9)
    dk = mat('dk', color='#23263F', rough=.35, coat=.5)
    b = box((0, 0, .1), (1.55, 1.25, 1.35), y, .24, seg=6)
    f = box((0, -.56, .12), (1.22, .20, .92), mat('sc', color='#0A1030', rough=.05, coat=1), .12, seg=5)
    g = glow('#7CFFB0', 5)
    ey = [box((s * .30, -.675, .22), (.20, .03, .26), g, .06) for s in (-1, 1)]
    mo = [box((x, -.675, z), (.085, .03, .06), g, .01) for x, z in ((-.21, -.12), (-.12, -.19), (-.02, -.21), (.08, -.21), (.17, -.19), (.26, -.12))]
    ear = [cyl((s * .85, 0, .15), .20, .20, dk, (0, 90, 0), bevel=.04) for s in (-1, 1)]
    ant = [tube([(-.25, 0, .75, .035), (-.32, 0, 1.12, .03)], m=dk), ball((-.32, 0, 1.18), .11, glow('#FF5A8A', 5)), tube([(.25, 0, .75, .035), (.30, 0, .98, .03)], m=dk), ball((.30, 0, 1.03), .08, glow('#5CE1FF', 5))]
    low = box((0, .05, -1.02), (1.05, .85, .62), y, .18, seg=5); nk = cyl((0, .02, -.62), .28, .25, dk)
    arms = [tube([(s * .55, .0, -.92, .09), (s * .98, -.15, -1.02, .08), (s * 1.12, -.42, -.70, .08)], m=dk) for s in (-1, 1)] + [torus((s * 1.13, -.48, -.58), .12, .05, y, (90, 0, 0), seg=32) for s in (-1, 1)]
    ht = ball((0, -.40, -1.0), 1, glow('#FF5A8A', 2.5), (.10, .06, .10))
    st = [box((-.52, -.632, .60), (.30, .02, .07), mat('w', color='#FFFFFF', rough=.4), .01, (0, 0, 0))]
    return dict(body=b, all=[b, f, low, nk, ht] + ey + mo + ear + ant + arms + st)


def p_octo():
    sk = skin('#9A5CFF', '#5A2BD0', rough=.28, sss=.5, coat=.8, spots='#C8A0FF', spot_scale=3.2, bump=.08)
    pts = [ball((0, .05, .35), .86, scale=(1.02, .95, 1.0)), ball((0, 0, -.35), .62, scale=(1.05, .95, .7))]
    for i in range(8):
        a = TAU * (i + .5) / 8
        c, s = math.cos(a), math.sin(a)
        L = 1.45 if s < .3 else 1.2
        pts.append(tube([(.40 * c, .36 * s, -.45, .22), (.80 * c, .72 * s, -.92, .18), (L * c, L * .85 * s, -1.05, .13), ((L + .25) * c, (L + .1) * .8 * s, -.72 + .12 * math.sin(i * 2), .06)]))
    b = fuse(pts, sk, voxel=.04, smooth=7)
    e = eye_mat(iris='#FFB01E', iris2='#FFF08A', pupil=.46, iris_r=.76); l = skin('#8A4CF0', coat=.8)
    ey = eye((-.30, -.66, .28), .235, (.02, -1, 0), e, l, top=56, bottom=64) + eye((.30, -.66, .28), .235, (-.02, -1, 0), e, l, top=56, bottom=64)
    gm = mat('gm', color='#FFFFFF', rough=.2, coat=1)
    gl = [torus((s * .31, -.90, .27), .275, .035, gm, (90, 0, 0), seg=64) for s in (-1, 1)] + [tube([(-.05, -.91, .30, .028), (.05, -.91, .30, .028)], m=gm, k=4)]
    mo = tube([(-.12, -.80, -.12, .014), (0, -.82, -.17, .024), (.12, -.80, -.12, .014)], m=mat('m', color='#2B0F6E', rough=.4))
    bw = mat('bw', color='#FF5F7A', rough=.35, coat=.5)
    bow = [ball((s * .20 + .30, -.35, 1.12), 1, bw, (.20, .08, .14), (0, s * 16 + 14, 0)) for s in (-1, 1)] + [ball((.30, -.40, 1.12), .08, bw)]
    return dict(body=b, all=[b, mo] + ey + gl + bow)


def p_cactus():
    def cac(n):
        x, y, z = n.sep(n.coord('Object'))
        a = n.math('ARCTAN2', y, x)
        s = n.math('SINE', n.math('MULTIPLY', a, 14.0))
        return {'color': n.mix(n.maprange(s, -1, 1, 0, 1, True), '#1F9E5F', '#6FE08A'), 'normal': n.bump(s, .5, .06)}
    cm = mat('cac', cac, rough=.4, sss=.35, coat=.35)
    b = fuse([ball((0, 0, .45), .66, scale=(1, .95, 1.05)), cyl((0, 0, -.25), .66, 1.3, bevel=0), tube([(-.55, 0, -.25, .20), (-1.02, 0, -.15, .19), (-1.08, 0, .32, .20)]), tube([(.55, 0, -.05, .19), (.98, 0, .05, .18), (1.04, 0, .48, .19)])], cm, voxel=.035, smooth=5)
    P, M = surface_points(b, 260, 5, keep=lambda p, m: ~((np.abs(p[:, 0]) < .48) & (p[:, 1] < 0) & (p[:, 2] > -.25) & (p[:, 2] < .75)) & (p[:, 2] > -.75))
    sp = fur(b, 380, .16, lambda p: np.tile(np.array(lin('#FFF6D8')[:3]), (len(p), 1)), gravity=0, wild=.4, clump=0, root=.010, tip=.001, seed=5, keep=lambda p, m: ~((np.abs(p[:, 0]) < .50) & (p[:, 1] < 0) & (p[:, 2] > -.30) & (p[:, 2] < .85)) & (p[:, 2] > -.8))
    e = eye_mat(iris='#3A1E1E', iris2='#8C5A3A', pupil=.6, iris_r=.9); 
    ey = eye((-.24, -.54, .34), .17, (0, -1, .05), e, None) + eye((.24, -.54, .34), .17, (0, -1, .05), e, None)
    mo = tube([(-.10, -.66, .08, .012), (0, -.675, .03, .022), (.10, -.66, .08, .012)], m=mat('m', color='#0E4A2B', rough=.5))
    ck = [ball((s * .40, -.565, .14), 1, mat('c', color='#FF7F9E', rough=.6, sss=.5), (.10, .04, .06)) for s in (-1, 1)]
    fl = [ball((-.12 + .17 * math.cos(a), -.08 + .10 * math.sin(a), 1.22 + .05 * math.sin(a)), 1, mat('p', color='#FF5FA8', rough=.45, sss=.5), (.15, .12, .06), (0, 0, math.degrees(a))) for a in [TAU * i / 6 for i in range(6)]] + [ball((-.12, -.10, 1.27), .09, mat('pc', color='#FFD23F', rough=.5))]
    pot = lathe([(.001, -1.65), (.62, -1.65), (.78, -.98), (.88, -.98), (.90, -.76), (.76, -.76), (.74, -.86), (.001, -.86)], mat('pot', color='#FF7A45', rough=.55, coat=.25), seg=96)
    return dict(body=b, all=[b, sp, mo, pot] + ey + ck + fl)


def p_moon():
    def mo_(n):
        co = n.coord('Object')
        v = n.voronoi(n.vmath('ADD', co, n.vmath('MULTIPLY', n.noise(co, 2, 3, out=1), (.15, .15, .15))), 2.7)
        cr = n.maprange(v, .12, .24, 0, 1, True)
        return {'color': n.mix(cr, '#E8B45A', '#FFE9A8'), 'normal': n.bump(n.math('ADD', cr, n.math('MULTIPLY', n.noise(co, 9, 8, .6), .25)), .6, .07)}
    b = ball((0, 0, 0), .92, mat('moon', mo_, rough=.6, sss=.35, coat=.15), seg=96)
    e = eye_mat(iris='#2B4FE8', iris2='#A8E0FF', pupil=.44, iris_r=.78); l = skin('#FFDD90', coat=.2)
    ey = eye((-.30, -.76, .10), .21, (.02, -1, .05), e, l, top=40, bottom=60, tilt=4) + eye((.30, -.76, .10), .21, (-.02, -1, .05), e, l, top=40, bottom=60, tilt=-4)
    sm = mouth(b, (0, -.88, -.27), .20, .13, .16, smile=.5)
    ck = [ball((s * .53, -.73, -.13), 1, mat('c', color='#FF9A8A', rough=.6, sss=.5), (.11, .05, .065)) for s in (-1, 1)]
    def ring(n):
        x, y, z = n.sep(n.coord('Object'))
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
        s = n.noise(n.comb(n.math('MULTIPLY', r, 9.0), 0.0, 0.0), 2.2, 4, .7)
        return {'color': n.ramp(s, [(.3, '#FF7FB0'), (.5, '#FFD27A'), (.7, '#7FE8FF')]), 'alpha': n.math('MULTIPLY', n.maprange(s, .30, .48, .15, 1, True), n.math('MULTIPLY', n.maprange(r, 1.18, 1.24, 0, 1, True), n.maprange(r, 1.86, 1.95, 1, 0, True))), 'emit': n.ramp(s, [(.3, '#FF7FB0'), (.5, '#FFD27A'), (.7, '#7FE8FF')]), 'estr': .25}
    vs, fs = [], []
    for i in range(9):
        r = 1.15 + .82 * i / 8
        for j in range(160):
            a = TAU * j / 160
            vs.append((r * math.cos(a), r * math.sin(a), 0))
    for i in range(8):
        for j in range(160):
            fs.append((i * 160 + j, i * 160 + (j + 1) % 160, (i + 1) * 160 + (j + 1) % 160, (i + 1) * 160 + j))
    rg_ = mesh_ob('ring', vs, fs, mat('ring', ring, rough=.6)); rg_.rotation_euler = (rad(20), rad(-17), 0)
    cap = fuse([tube([(-.05, .05, .78, .52), (.12, .03, 1.12, .33), (.52, .0, 1.38, .17), (.92, -.04, 1.28, .06)])], mat('cap', color='#5A6BFF', rough=.8, sheen=.8), voxel=.03, smooth=5)
    cb = torus((-.05, .03, .70), .56, .11, mat('cb', color='#FFFFFF', rough=.95, sheen=.8), (-6, -12, 0)); pm = ball((.99, -.05, 1.20), .13, mat('pm', color='#FFFFFF', rough=.95, sheen=1))
    return dict(body=b, all=[b, rg_, cap, cb, pm] + ey + sm + ck)


def p_frog():
    sk = skin('#6FE03F', '#1FA85F', rough=.25, sss=.45, coat=.9, belly='#FFF6B0', spots='#2FA83F', spot_scale=3.0, bump=.07)
    b = fuse([ball((0, 0, .05), .82, scale=(1.18, .92, .78)), ball((-.42, -.12, .62), .28), ball((.42, -.12, .62), .28), ball((0, .08, -.72), .66, scale=(1.1, .85, .8)), ball((-.72, -.30, -1.05), .22), ball((.72, -.30, -1.05), .22)], sk, voxel=.04, smooth=8)
    e = eye_mat(iris='#FF6A1E', iris2='#FFE27A', pupil=.40, iris_r=.78); l = skin('#5FD02F', coat=.9)
    ey = eye((-.42, -.24, .68), .25, (-.06, -1, .02), e, l, top=54, bottom=62) + eye((.42, -.24, .68), .25, (.06, -1, .02), e, l, top=54, bottom=62)
    mo = tube([(-.62, -.56, .08, .012), (-.32, -.76, -.06, .022), (0, -.80, -.09, .024), (.32, -.76, -.06, .022), (.62, -.56, .08, .012)], m=mat('m', color='#0E5A2B', rough=.4))
    nos = [ball((s * .09, -.80, .16), .022, mat('no', color='#1F6A2B', rough=.5), seg=12) for s in (-1, 1)]
    hel = ball((0, 0, .22), 1.28, thin('#FFFFFF', .9, .2), seg=128); hel.visible_shadow = False
    rim = torus((0, .02, -.86), .88, .11, mat('r', color='#F4F6FA', metal=.9, rough=.2)); bs = lathe([(.80, -.92), (.98, -1.0), (1.22, -1.55), (.001, -1.6)], mat('st', color='#FF7A45', rough=.35, coat=.6), seg=96)
    bt = [ball((-.30 + .30 * i, -1.02, -1.20), .065, glow(c, 4), (1, .5, 1), seg=16) for i, c in enumerate(('#5CF4FF', '#FFD23F', '#FF5A8A'))]
    return dict(body=b, all=[b, mo, hel, rim, bs] + ey + nos + bt)


def p_tricat():
    b = fuse([ball((0, 0, .22), .76, scale=(1.12, .92, .92)), ball((0, .08, -.80), .72, scale=(1, .85, .95)), ball((-.17, -.62, .02), .17), ball((.17, -.62, .02), .17),
              tube([(-.52, .02, .62, .24), (-.66, .0, .95, .15), (-.72, 0, 1.18, .03)]), tube([(.52, .02, .62, .24), (.66, .0, .95, .15), (.72, 0, 1.18, .03)])], mat('ct', color='#FF9A5A', rough=.8), voxel=.04, smooth=6)

    def col(p):
        st = (np.sin(p[:, 2] * 13 + np.abs(p[:, 0]) * 6) > .35) & (np.abs(p[:, 0]) > .24)
        c = lerpcol('#FF9A4F', '#FFC58A', (p[:, 2] + 1) / 2)
        c = np.where(st[:, None], np.array(lin('#E8602B')[:3]), c)
        wh = np.exp(-((p[:, 0] / .36) ** 2 + ((p[:, 2] + .02) / .26) ** 2)) * (p[:, 1] < -.2) + (np.exp(-((p[:, 0] / .42) ** 2 + ((p[:, 2] + .85) / .5) ** 2)) * (p[:, 1] < 0))
        w = np.clip(wh, 0, 1)[:, None]
        return c * (1 - w) + np.array(lin('#FFF6E8')[:3]) * w
    F = fur(b, 105000, .13, col, gravity=.25, wild=.28, clump=.6, seed=12, lenfn=lambda p: 1 - .55 * np.exp(-((p[:, 0] / .5) ** 2 + ((p[:, 2] - .15) / .4) ** 2)) * (p[:, 1] < -.2))
    e = eye_mat(iris='#1FC89A', iris2='#D8FFB0', pupil=.36, iris_r=.86, slit=True); l = skin('#F2955A', coat=.2)
    ey = eye((-.34, -.56, .28), .19, (-.04, -1, 0), e, l, top=52, bottom=60, tilt=-10) + eye((.34, -.56, .28), .19, (.04, -1, 0), e, l, top=52, bottom=60, tilt=10) + eye((0, -.60, .64), .17, (0, -1, .08), e, l, top=56, bottom=60)
    n_ = ball((0, -.80, .11), 1, mat('n', color='#FF6F8A', rough=.25, coat=1), (.075, .05, .055))
    mo = tube([(-.16, -.79, -.05, .012), (-.08, -.81, -.10, .016), (0, -.80, -.03, .016), (.08, -.81, -.10, .016), (.16, -.79, -.05, .012)], m=mat('m', color='#7A2E1E', rough=.5))
    wk = [tube([(s * .24, -.72, .02 + dz, .007), (s * .62, -.78, .05 + dz * 2.0, .005), (s * .95, -.72, .02 + dz * 3.4, .001)], m=mat('w', color='#FFFFFF', rough=.4)) for s in (-1, 1) for dz in (-.05, 0, .05)]
    cl = [torus((0, .03, -.38), .50, .06, mat('cl', color='#2B4FE8', rough=.4, coat=.5), (8, 0, 0), scale=(1.05, .95, 1)), ball((0, -.52, -.50), .12, mat('bell', color='#FFC54A', metal=1, rough=.15))]
    return dict(body=b, all=[b, F, n_, mo] + ey + wk + cl)
