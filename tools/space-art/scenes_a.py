# Post pictures, part one. Every function builds a whole scene, its light and its camera.
from scenelib import *
import cast_a, cast_b, cast_c, players


def ex(v):
    bpy.context.scene.view_settings.exposure = v


def diner():
    """The Event Horizon Diner: open until the end of time, which is close."""
    world_space('#152A6E', '#5A1E7A', '#FF8A5A', base='#03040C', strength=.9, stars=1.2, seed=3.1, scale=1.1, light=.5)
    bh = blackhole((2.7, 13, 4.3), 3.1, (12, -13, 0), .8, outer=3.2)
    rock = boulder((0, .4, -2.45), 3.4, rockmat('#2A2140', '#6E5A8C', top='#8C7AB8'), (1.45, .95, .72), 4, .20, flat=.62)
    bpy.context.view_layer.update()
    top = -.62
    fl = box((0, .1, top + .03), (6.1, 3.2, .08), checks('#F4F0FF', '#D9305A', 2.2), .03)
    steel = metal('#E6EEF8', .18, 26)
    b = box((0, .5, top + .72), (4.5, 1.7, 1.28), steel, .34, seg=6)
    glowin = mat('win', lambda n: {'emit': n.ramp(n.maprange(n.sep(n.coord('Object'))[2], -.3, .3), [(0, '#FF8A3C'), (1, '#FFE3A8')]), 'estr': 2.6, 'color': '#000000'})
    parts = []
    for s in (-1, 1):
        parts.append(box((s * 1.36, -.33, top + .80), (1.55, .12, .60), glowin, .10))
        for k in range(3):
            parts.append(box((s * 1.36 - .52 + k * .52, -.41, top + .80), (.035, .04, .62), metal(), .008))
        for k in range(3):       # stools and lamps seen through the glass
            x = s * 1.36 - .45 + k * .45
            parts.append(cyl((x, -.40, top + .60), .085, .04, mat('d', color='#5A1024', rough=.4), bevel=.01, seg=24)); parts.append(cyl((x, -.40, top + .54), .015, .14, mat('d', color='#2A0A14'), bevel=0, seg=12))
            parts.append(ball((x + .16, -.41, top + 1.0), .05, glow('#FFFFFF', 7), (1, .5, .7), seg=16))
    parts.append(box((0, -.36, top + .62), (.72, .12, 1.06), mat('door', color='#D9305A', rough=.2, coat=1), .06)); parts.append(ball((0, -.41, top + .82), 1, glowin, (.20, .04, .20)))
    parts.append(torus((0, -.43, top + .82), .20, .025, metal(), (90, 0, 0), seg=40))
    red = mat('red', color='#E8203F', rough=.18, coat=1)
    parts += [box((0, .5, top + .30), (4.56, 1.76, .16), red, .05), box((0, .45, top + 1.42), (4.75, 1.95, .16), red, .07), box((0, .5, top + 1.56), (4.1, 1.4, .18), steel, .08)]
    z = top + 1.42
    parts += [neon([(-2.36, -.55, z + .02), (0, -.57, z + .02), (2.36, -.55, z + .02)], '#FF4FA0', .022, 12), neon([(-2.36, -.55, z - .07), (0, -.57, z - .07), (2.36, -.55, z - .07)], '#4FF0FF', .016, 12)]
    # the sign
    parts += [box((-.1, .3, top + 2.36), (2.95, .16, .86), mat('sg', color='#1B1140', rough=.3, coat=.8), .10), neon_text('EVENT HORIZON', (-.1, .19, top + 2.53), .33, '#FFE27A', 7), neon_text('D I N E R', (-.1, .19, top + 2.17), .27, '#FF4FA0', 9)]
    parts += [neon([(-1.52, .2, top + 1.98), (-1.52, .2, top + 2.76), (-1.42, .2, top + 2.83), (1.22, .2, top + 2.83), (1.34, .2, top + 2.76), (1.34, .2, top + 1.98)], '#4FF0FF', .02, 10)]
    parts += [cyl((x, .32, top + 1.8), .05, .5, metal()) for x in (-1.0, .8)]
    # a saucer in the parking space, a ringed planet mailbox
    sau = lathe([(.001, .10), (.30, .10), (.60, 0), (.62, -.03), (.35, -.11), (.001, -.12)], mat('sau', color='#7CF5D8', metal=.7, rough=.18, coat=.6), (-2.62, -1.05, top + .30), rot=(0, 7, 0))
    sd = ball((-2.60, -1.05, top + .40), .27, mat('sd', color='#D8F8FF', rough=0, trans=.8, ior=1.2, coat=1), (1, 1, .9)); sl = [ball((-2.62 + .55 * math.cos(a), -1.05 + .55 * math.sin(a), top + .29), .035, glow('#FFD23F', 8), seg=12) for a in [TAU * i / 9 for i in range(9)]]
    lp = [tube([(2.55, -.95, top, .035), (2.55, -.95, top + 1.15, .03)], m=metal()), ball((2.55, -.95, top + 1.30), .17, glow('#FFE9B8', 7))]
    point((2.55, -1.1, top + 1.3), 60, '#FFD9A0', .15)
    r = random.Random(3)
    for i in range(15):
        a = r.uniform(0, TAU); d = r.uniform(4.6, 7)
        boulder((d * math.cos(a), r.uniform(-1, 5), r.uniform(-3.4, 3.0)), r.uniform(.08, .30), rockmat('#2A2140', '#6E5A8C'), seed=i + 9, sub=3)
    area((0, -1.6, top + .9), (0, .4, top + .7), 2.4, 40, '#FFB870')
    area((-6, -6, 5), (0, 0, 0), 3, 620, '#8FB0FF'); area((4.5, 6, 3.5), (0, 0, 0), 3, 1900, '#FF8A4F'); area((-5, 3, 1.5), (0, 0, 0), 2, 500, '#7A5CFF')
    camera((-2.5, -10.6, .95), (.25, 0, .62), 42)


def sofa():
    """Sunday evening, somewhere."""
    world_space('#0E5A7A', '#B0407A', '#FFC27A', base='#04060F', strength=1.0, stars=1.3, seed=7.4, scale=1.2, light=.55, density=.50)
    planet((5.4, 17, 2.0), 4.4, ('#3F8FD8', '#3FA86A', '#C8D88A'), 'rock', '#8FD0FF', (15, 20, 0), seed=2.3, sun_dir=(-.8, -.3, .4), emit=.10)
    sun((.80, .42, -.40), 2.4, '#E8F0FF', 1)
    rock = boulder((0, .2, -1.55), 2.0, rockmat('#4A3A5A', '#A88AA8', top='#B8A0C8'), (1.5, 1.0, .72), 8, .20, flat=.60)
    top = -.70
    rug = cyl((-.05, -.45, top + .05), 1.45, .05, mat('rug', lambda n: {'color': n.ramp(n.math('FRACT', n.math('MULTIPLY', n.vmath('LENGTH', n.coord('Object'), out='Value'), 2.4)), [(0, '#FF7A5A'), (.48, '#FF7A5A'), (.52, '#FFE9C8'), (1, '#FFE9C8')])}, rough=1, sheen=1), bevel=.02)
    sm = mat('sofa', lambda n: {'normal': n.bump(n.noise(n.coord('Object'), 60, 3), .15, .01)}, color='#F2A01E', rough=.75, sheen=.8, sss=.1)
    S = []
    S += [box((0, .1, .30), (2.0, .85, .34), sm, .13, seg=6), box((0, .47, .72), (2.0, .30, .86), sm, .14, (-9, 0, 0), 6)]
    S += [box((s * 1.02, .08, .46), (.30, .92, .66), sm, .14, seg=6) for s in (-1, 1)]
    S += [box((s * .47, .02, .52), (.90, .74, .22), sm, .10, seg=6) for s in (-1, 1)]
    S += [cyl((sx * .9, sy, .07), .045, .16, mat('leg', color='#5A2E16', rough=.4, coat=.5)) for sx in (-1, 1) for sy in (-.22, .42)]
    S += [box((-.72, .10, .80), (.46, .18, .46), mat('cu', color='#2FC8B8', rough=.8, sheen=.8), .12, (-14, 24, 8), 6), box((.70, .12, .78), (.44, .18, .44), mat('cu2', color='#FF5F8A', rough=.8, sheen=.8), .12, (-12, -18, -10), 6)]
    group(S, (-.35, .35, top + .05), (0, 0, 24))
    # who is watching: two small people under one blanket
    tv = []
    wd = mat('wood', lambda n: {'color': n.ramp(n.noise(n.mapping(n.coord('Object'), (1, 6, 6)), 2.4, 6), [(.3, '#6B3416'), (.7, '#C87F42')])}, rough=.35, coat=.7)
    tv += [box((0, 0, .52), (1.10, .72, .86), wd, .10, seg=5), box((-.13, -.33, .55), (.74, .12, .62), mat('bz', color='#15121F', rough=.3, coat=.6), .10, seg=5)]
    def scr(n):
        x, y, z = n.sep(n.coord('Object'))
        bars = n.math('FLOOR', n.math('MULTIPLY', n.math('ADD', x, .32), 10.6))
        c = n.ramp(n.math('DIVIDE', bars, 6.6), [(0, '#FFFFFF'), (.15, '#FFE23F'), (.3, '#3FF0E8'), (.45, '#4FF05A'), (.6, '#FF4FE0'), (.75, '#FF3F3F'), (.9, '#4F5AFF')], 'CONSTANT')
        ln = n.math('ADD', .82, n.math('MULTIPLY', n.math('SINE', n.math('MULTIPLY', z, 300.0)), .18))
        return {'color': '#000000', 'emit': c, 'estr': n.math('MULTIPLY', ln, 3.0)}
    tv += [ball((-.13, -.355, .55), 1, mat('scr', scr, rough=.05, coat=1), (.325, .07, .265), seg=64), cyl((.40, -.37, .74), .06, .05, metal('#E8C15A'), (90, 0, 0)), cyl((.40, -.37, .57), .06, .05, metal('#E8C15A'), (90, 0, 0)), box((.40, -.365, .34), (.18, .03, .18), mat('sp', color='#2A2030', rough=.8), .02)]
    tv += [tube([(0, 0, .95, .014), (-.32, .02, 1.52, .010)], m=metal()), tube([(0, 0, .95, .014), (.28, .02, 1.60, .010)], m=metal()), ball((-.32, .02, 1.52), .03, metal()), ball((.28, .02, 1.60), .03, metal())]
    tv += [cyl((sx * .42, .18 * sy, .05), .03, .16, wd) for sx in (-1, 1) for sy in (-1, 1)]
    group(tv, (1.62, -.30, top + .04), (0, 0, -40), 1.05)
    point((.95, -1.0, top + .75), 46, '#9FD0FF', .25)
    lamp = [cyl((-1.75, .55, top + .06), .18, .04, metal('#E8C15A')), tube([(-1.75, .55, top + .06, .02), (-1.75, .55, top + 1.75, .02)], m=metal('#E8C15A')), lathe([(.17, .34), (.36, 0), (.35, -.005), (.16, .335)], mat('shade', color='#FFE9C0', rough=.7, sss=.4, emit='#FFC878', estr=1.7), (-1.75, .55, top + 1.55))]
    point((-1.75, .5, top + 1.62), 75, '#FFC27A', .12)
    pl = [lathe([(.001, 0), (.13, 0), (.18, .26), (.001, .24)], mat('pt', color='#FFFFFF', rough=.3, coat=.8), (.98, .62, top + .04))] + [tube([(.98, .62, top + .28, .02), (.98 + .22 * math.cos(a), .62 + .22 * math.sin(a), top + .62 + .12 * (i % 3), .03), (.98 + .42 * math.cos(a), .62 + .42 * math.sin(a), top + .60 + .1 * (i % 2), .004)], m=mat('lf', color='#3FC86A', rough=.4, sss=.3)) for i, a in enumerate([TAU * k / 9 for k in range(9)])]
    r = random.Random(5)
    for i in range(12):
        boulder((r.uniform(-6, 6), r.uniform(0, 7), r.uniform(-3.2, 3.4)), r.uniform(.05, .22), rockmat('#4A3A5A', '#A88AA8'), seed=i + 3, sub=3)
    area((-5, -5, 5), (0, 0, 0), 3, 420, '#C8B8FF'); area((5, 4, 4), (0, 0, 0), 3, 900, '#7FC8FF'); area((-5, 4, 2), (0, 0, 0), 3, 650, '#FF7A9E')
    camera((.55, -8.2, 1.5), (.05, 0, -.10), 52)


def whale():
    """A whale made of the night, on its way somewhere."""
    sky([(0, '#FF9A7A'), (.16, '#E8608C'), (.38, '#5A3A9E'), (.65, '#1B1E5A'), (1, '#070A24')], stars=1.2, strength=1.0, light=.9)
    planet((-7.6, 24, 5.4), 3.0, ('#FFD9A0', '#F2906A', '#FFF1D8'), 'gas', '#FFC8A0', (18, 24, 0), seed=1.7, sun_dir=(.7, -.5, -.1), ring=dict(rot=(72, 16, 0), cols=('#FFD9B0', '#C88A9E', '#FFF6E8')))

    def star_skin(n):
        co = n.coord('Object')
        f = n.noise(co, .75, 11, .64, 1.0); g = n.noise(n.mapping(co, (1, 1, 1), (5, 2, 1)), 1.3, 10, .62)
        col = n.ramp(f, [(.30, '#060A2E'), (.44, '#16309E'), (.55, '#5A3FE0'), (.64, '#E85FC0'), (.76, '#FFC88A')])
        x, y, z = n.sep(co)
        gro = n.math('SINE', n.math('MULTIPLY', y, 34.0))
        bel = n.maprange(n.math('ADD', n.math('MULTIPLY', z, -1.0), n.math('MULTIPLY', x, -.10)), .16, .42, 0, 1, True)
        belc = n.mix(n.maprange(gro, -.4, .6, 0, 1, True), '#7FB0FF', '#E8F4FF')
        cells_ = [n.math('MULTIPLY', n.math('LESS_THAN', n.voronoi(co, sc), n.math('ADD', .03, n.math('MULTIPLY', n.math('POWER', n.sep(n.voronoi(co, sc, out='Color'))[0], 6.0), .22))), n.math('GREATER_THAN', n.sep(n.voronoi(co, sc, out='Color'))[1], .42)) for sc in (6.5, 15.0)]
        s = n.math('MAXIMUM', cells_[0], cells_[1])
        fr = n.facing(.35)
        em = n.mix(n.math('MULTIPLY', s, n.math('SUBTRACT', 1.0, bel)), n.mix(n.math('MULTIPLY', bel, .75), col, belc), '#FFFFFF')
        return {'color': n.mix(bel, '#0A1040', '#8FB8F0'), 'emit': em, 'estr': n.math('ADD', n.math('ADD', n.maprange(g, .35, .7, .35, .95), n.math('MULTIPLY', s, 5.0)), n.math('MULTIPLY', n.math('POWER', fr, 2.5), 1.1)), 'normal': n.bump(n.math('MULTIPLY', gro, bel), .5, .05)}
    m = mat('whale', star_skin, rough=.35, coat=.7, coatr=.1)
    # head at -x, tail at +x
    spine = [(-2.9, 0, -.02, .50), (-2.2, 0, .04, .92), (-1.2, 0, .10, 1.08), (0, 0, .10, .98), (1.2, 0, .16, .72), (2.3, 0, .32, .44), (3.2, 0, .55, .24), (3.7, 0, .74, .15)]
    bits = [tube(spine, seg=44), ball((-2.55, 0, -.12), .74, scale=(1.05, 1.02, .72))]
    for s in (-1, 1):
        bits.append(tube([(3.7, 0, .76, .15), (3.98, s * .45, .92, .16), (4.02, s * .95, 1.02, .10), (4.28, s * 1.28, 1.06, .02)]))
        bits.append(tube([(-1.35, s * .80, -.35, .30), (-.95, s * 1.45, -.72, .24), (-.35, s * 2.05, -.95, .15), (.25, s * 2.35, -.98, .02)]))
    bits.append(tube([(1.05, 0, .82, .16), (1.35, 0, 1.06, .10), (1.62, 0, 1.12, .02)]))
    b = fuse(bits, None, voxel=.055, smooth=9)
    for v in b.data.vertices:      # flatten fins and flukes
        if v.co.x > 3.55:
            v.co.z = .80 + (v.co.z - .80) * .55
    b.data.materials.append(m)
    em = eye_mat(iris='#FFC27A', iris2='#FFF0C8', pupil=.40, iris_r=.75)
    ey = eye((-2.42, -.86, -.06), .115, (-.25, -1, .05), em, mat('wl', color='#1B2466', rough=.4, coat=.5), top=46, bottom=52)
    sm = tube([(-3.28, -.32, -.22, .010), (-2.95, -.70, -.33, .016), (-2.50, -.90, -.34, .014), (-2.15, -.99, -.22, .004)], m=mat('sm', color='#050820', rough=.5))
    g = group([b, sm] + ey, (.15, 0, .80), (30, -8, -20), 1.0)
    # a calf, following
    b2 = copy(b, (3.4, 2.4, -1.05), .30, (4, -14, -20)); b2.parent = None
    # cloud sea
    cm = mat('cl', lambda n: {'color': n.ramp(n.maprange(n.sep(n.new('ShaderNodeNewGeometry').outputs['Normal'])[2], -.4, .9), [(0, '#8A4FA8'), (.5, '#FF9AB0'), (1, '#FFE9D8')]), 'emit': '#FF8AA8', 'estr': .10}, rough=1, sss=.6, sscale=.4)
    r = random.Random(8)
    base = [cloud(cm, i + 1, 18, 1.7, .8, .055, .16) for i in range(4)]
    for i in range(120):
        y = r.uniform(-3, 26)
        copy(base[i % 4], (r.uniform(-1, 1) * (5 + y * .62), y, -3.1 + r.uniform(-.3, .3) - .012 * y), r.uniform(.9, 2.1), (0, 0, r.uniform(0, 360)))
    for o in base:
        o.location = (0, 0, -60)
    # a small ship for scale
    sh = [tube([(-.24, 0, 0, .03), (0, 0, 0, .075), (.22, 0, 0, .05)], m=mat('sh', color='#FFFFFF', rough=.3, coat=.6)), ball((-.10, -.05, .04), .04, glow('#FFE27A', 6)), ball((.27, 0, 0), .045, glow('#7FE8FF', 10), (2.2, 1, 1))]
    group(sh, (-3.15, -1.1, 1.72), (0, -10, -12), 1.0)
    dust(130, ((-4.5, 5), (-1.5, 2), (-1.5, 2.4)), '#FFF1C8', .014, 9)
    sun((.5, .75, -.28), 3.4, '#FFB08A', 3); area((-3, -7, 4), (0, 0, 0), 4, 520, '#A8B8FF'); area((4, 3, -3), (0, 0, 0), 4, 420, '#FF7AB0')
    camera((-.9, -10.8, .25), (.15, 0, .22), 40)
    return dict(body=b, g=g, calf=b2, eyes=ey)


def market():
    """The night market on Fourth Moon. Bring exact change, or exact anything."""
    sky([(0, '#FF5F8A'), (.12, '#7A2BA8'), (.40, '#1E1458'), (1, '#070518')], stars=1.0, light=.6)
    planet((-6, 40, 15), 9.5, ('#FF9AB0', '#C84F9E', '#FFD9C8'), 'gas', '#FFB0D8', (20, 14, 0), seed=5.1, sun_dir=(.6, -.6, .3), ring=dict(rot=(74, 20, 0), cols=('#FFD0E0', '#B06AC0', '#FFFFFF')))
    fl = terrain(16, 44, 260, lambda x, y: .02 * fbm(x * 1.4, y * 1.4, 4, 3), mat('wet', lambda n: (lambda h: {'color': n.ramp(h, [(.35, '#140E24'), (.7, '#2B2140')]), 'rough': n.maprange(n.noise(n.coord('Object'), .9, 6, .6), .40, .60, .03, .38, True), 'normal': n.bump(n.noise(n.coord('Object'), 9, 6, .6), .10, .03)})(n.noise(n.coord('Object'), 2.0, 8)), coat=1, coatr=.03), (0, 16, 0))
    r = random.Random(12)
    neonc = ['#FF3D81', '#4FF0FF', '#FFD23F', '#7CFF8A', '#B77BFF', '#FF8A3C']
    glyphs = ['<>o', '^v^', '8|8', '(@)', '%%', '=O=', '/|\\', '*:*', '{o}', 'ooo']
    aw = [('#E8325A', '#FFF1E0'), ('#1FA8A0', '#FFF6D8'), ('#F2A01E', '#FFF6E8'), ('#7A4FE8', '#FFE0F4')]
    for side in (-1, 1):
        for i in range(9):
            y = 1.6 + i * 3.5 + r.uniform(-.2, .2)
            x = side * (3.45 + r.uniform(-.15, .25))
            hgt = r.uniform(3.2, 6.2)
            c = neonc[r.randrange(6)]
            box((x + side * 1.5, y, hgt / 2), (2.8, 3.1, hgt), mat('w', color=r.choice(['#2A1E4A', '#1B2A52', '#3A1E40']), rough=.7), .08)
            # stall: counter, warm light, awning
            wood = mat('wd', color='#7A3F22', rough=.5, coat=.4)
            box((x - side * .10, y, .45), (.7, 2.4, .9), wood, .05)
            box((x + side * .12, y, 1.35), (.06, 2.3, 1.0), glow('#FFB45A', 1.7), .02)
            a1, a2 = aw[r.randrange(4)]
            am = mat('aw', lambda n, a1=a1, a2=a2: {'color': n.mix(n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', n.sep(n.coord('Object'))[1], 2.0)), .5), a1, a2)}, rough=.6, sss=.2)
            box((x - side * .42, y, 2.18), (1.25, 2.7, .07), am, .02, (0, side * -20, 0))
            for k in range(7):     # goods
                gx, gy = x - side * .12 + r.uniform(-.2, .2), y - 1.0 + k * .33
                q = r.randrange(4)
                gm = mat('gd', color=r.choice(['#FF5F5A', '#FFC21F', '#4FD88A', '#5CC8FF', '#FF8FD8', '#C8A0FF']), rough=.25, coat=.8, sss=.2)
                if q == 0:
                    ball((gx, gy, 1.02), .13, gm, seg=24)
                elif q == 1:
                    lathe([(.001, 0), (.10, 0), (.12, .15), (.05, .24), (.05, .32), (.001, .32)], gm, (gx, gy, .90), seg=24)
                elif q == 2:
                    torus((gx, gy, .97), .11, .05, gm, seg=28, rseg=12)
                else:
                    ball((gx, gy, 1.06), .12, glow(r.choice(neonc), 3), (1, 1, 1.3), seg=20)
            # signs sticking out into the street
            z = r.uniform(2.9, hgt - .15) if hgt > 3.4 else 3.0
            g = r.choice(glyphs)
            box((x - side * .75, y - .9, z), (1.15, .10, .62), mat('sb', color='#120A26', rough=.3, coat=.6), .06)
            neon_text(g, (x - side * .75, y - .97, z), .44, c, 11)
            tube([(x - side * 1.33, y - .97, z - .31, .016), (x - side * .17, y - .97, z - .31, .016)], m=glow(neonc[(r.randrange(6))], 10), k=3, seg=8)
            if r.random() < .6:
                vz = max(1.6, hgt * .55)
                tube([(x - side * .02, y + 1.2, vz, .03), (x - side * .02, y + 1.2, vz + 1.3, .03)], m=glow(neonc[r.randrange(6)], 9), k=3, seg=8)
    # paper lanterns across the street
    lm = [mat('ln', color=c, rough=.7, emit=c, estr=3.2) for c in ('#FF6A4F', '#FFC24F', '#FF5FA8', '#5CE8FF', '#8AFF9A')]
    base = [ball((0, 0, -50), 1, m, (1, 1, .82), seg=28) for m in lm]
    for i in range(13):
        y0 = 2.2 + i * 2.2
        z0 = 4.2 + .5 * math.sin(i * 1.7)
        pts = [(-3.6 + 7.2 * k / 8, y0 + .3 * math.sin(k), z0 - .95 * math.sin(math.pi * k / 8), .010) for k in range(9)]
        tube(pts, m=mat('wire', color='#0A0612'), k=3, seg=6)
        for k in range(1, 8):
            p = pts[k]
            copy(base[(i + k * 2) % 5], (p[0], p[1], p[2] - .22), (.19, .19, .16))
    # shoppers
    world_people = [('p_octo', -1.15, 3.5, .62, 200), ('p_noodle', 1.05, 5.2, .72, -14), ('p_blip', .15, 7.6, .60, 185), ('p_ghost', -1.5, 9.0, .66, 12)]
    for nm, px, py, s, rz in world_people:
        d = getattr(players, nm)()
        group([o for o in d['all'] if o], (px, py, 1.55 * s), (0, 0, rz), s)
    area((0, 9, 6.5), (0, 9, 0), 7, 260, '#C88AFF'); area((0, -3, 3.5), (0, 6, 1), 3, 180, '#FFB890')
    point((0, 4, 3.0), 90, '#FF7AB0', .5); point((0, 12, 3.2), 200, '#5CE8FF', .5); point((0, 20, 3), 260, '#FFB45A', .5)
    area((-2.6, 1.2, 3.2), (0, 5, .9), 1.6, 330, '#FFC8E8', shine=False); area((2.8, 1.6, 2.4), (0, 5.5, .9), 1.4, 240, '#8FE8FF', shine=False)
    haze(26, '#A83F9E', .40, 0, 6, 60, 30); haze(15, '#5A2B9E', .16, 0, 5, 60, 30)
    camera((.35, -4.6, 1.45), (-.05, 9, 2.0), 30, 5.6, (0, 5, 1.2))


def mushrooms():
    """The Quiet Forest. It hums, but quietly."""
    sky([(0, '#0E4A5A'), (.3, '#0A1E4A'), (1, '#050824')], stars=.8, light=.45)
    planet((3.6, 34, 13.5), 4.2, ('#C8F0FF', '#7AA8E8', '#FFFFFF'), 'rock', '#A8E8FF', (10, 30, 0), seed=9.2, sun_dir=(-.5, -.8, .2), emit=.25)
    gm = mat('moss', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 1.4, 10, .65), [(.35, '#0A3A3A'), (.55, '#1E7A5A'), (.72, '#6FE08A')]), 'normal': n.bump(n.noise(n.coord('Object'), 26, 8, .7), .9, .05)}, rough=1, sheen=.7)
    H = lambda x, y: .55 * fbm(x * .35, y * .35, 5, 5) + .05 * np.clip(np.abs(x) - 1.0, 0, 9) - .3
    terrain(30, 34, 420, H, gm, (0, 12, 0))
    hz = lambda x, y: float(H(np.array([[x]], float), np.array([[y]], float))[0, 0])
    r = random.Random(21)
    pal = [('#FF5FA8', '#FFE27A', '#7FF0FF'), ('#6A5CFF', '#7FF0FF', '#FF9AF0'), ('#FF8A3C', '#FFF08A', '#9AFFD0'), ('#2FD8C8', '#D8FFB0', '#FFE27A')]
    big = [(-2.35, 2.2, 2.9, 1.25, 0), (2.55, 3.6, 3.9, 1.65, 1), (-.75, 7.2, 4.6, 1.75, 2), (-4.9, 6.2, 5.6, 2.2, 3), (4.9, 8.6, 6.0, 2.3, 0), (1.5, 12.5, 6.6, 2.4, 1), (-3.4, 14, 7.6, 2.7, 0), (7.6, 15, 8.4, 2.9, 3), (-8.4, 13, 8.2, 2.8, 1)]
    for i, (x, y, h, R, p) in enumerate(big):
        a, b, c = pal[p]
        group(mushroom((0, 0, 0), h, R, a, b, c, 1.0, .06, i + 1), (x, y, hz(x, y) - .1))
    for i in range(70):
        y = r.uniform(-1.2, 9); x = r.uniform(-1, 1) * (2.4 + y * .7)
        if abs(x) < .55 and y < 5:
            continue
        a, b, c = pal[r.randrange(4)]
        h = r.uniform(.14, .62)
        group(mushroom((0, 0, 0), h, h * r.uniform(.38, .62), a, b, c, 1.25, .15, i + 40), (x, y, hz(x, y) - .02))
    for y, a in ((6, .10), (10.5, .20), (17, .34)):
        haze(y, '#1F8CA8', a, 0, 6.5, 70, 30)
    dust(260, ((-5, 5), (-1.5, 11), (.1, 4.4)), '#D8FFB0', .020, 10, 3)
    dust(90, ((-4, 4), (-2, 5), (.2, 3)), '#FF9AF0', .018, 10, 4)
    # Edna, out looking for the cat, with a lantern
    d = cast_a.edna()
    g = group([o for o in d['all'] if o], (.30, 3.1, hz(.3, 3.1) + .62), (0, 0, 24), .36)
    ln = ball((-.28, 2.55, hz(-.28, 2.6) + .52), .07, glow('#FFD27A', 22)); point((-.28, 2.5, hz(-.28, 2.6) + .54), 26, '#FFC878', .06)
    area((-1.6, .2, 2.4), (.3, 3.1, .5), 1.0, 150, '#FFE0B8', shine=False)
    t2 = terrain(12, 10, 160, H, gm, (0, 3, .0)); fur(t2, 70000, .15, lambda p: lerpcol('#0E5A5A', '#7FF0B0', np.clip(fbm(p[:, 0] * 1.3, p[:, 1] * 1.3, 4, 5) * 1.5 - .3, 0, 1)), gravity=.25, wild=.6, clump=.4, root=.005, tip=.001, seed=3, steps=4)
    area((-6, -3, 7), (0, 5, 0), 5, 420, '#7FB8FF'); area((5, 14, 6), (0, 4, 1), 4, 800, '#FF8FE0'); area((-5, 14, 4), (0, 4, 1), 4, 600, '#5CF0E0')
    camera((.1, -4.3, 1.15), (.05, 6, 1.95), 30, 4.0, (.3, 3.1, .8))


def islands():
    """Real estate, mostly air."""
    sky([(0, '#FFC8A0'), (.16, '#FF9FB0'), (.38, '#7FB0F0'), (.7, '#3F78D8'), (1, '#1E4AB0')], strength=.85, light=.8, sun=((.55, .8, .32), '#FFF0C8', 90))
    planet((-9, 46, 17), 7.5, ('#D8C8F8', '#A890E8', '#FFFFFF'), 'gas', None, (22, 20, 0), seed=3.3, ring=dict(rot=(75, 18, 0), cols=('#FFFFFF', '#C8B0F0', '#FFE9F4'), dens=.8), emit=.55)
    grass = '#7FD85F'
    rm = rockmat('#8A5A4A', '#D8A07A', top=grass, bump=.7, scale=1.6)

    def island(loc, s, seed, tree=3, fall=True, house=False):
        r = random.Random(seed)
        b = boulder((0, 0, 0), 1.0, rm, (1.5, 1.15, 1.55), seed, .24, flat=.16, sub=6)
        for v in b.data.vertices:
            if v.co.z < .1:
                k = min(1, (.1 - v.co.z) / 1.1)
                v.co.x *= 1 - .72 * k ** .8; v.co.y *= 1 - .72 * k ** .8
                v.co.z *= 1.15
        obs = [b]
        for i in range(tree):
            a = r.uniform(0, TAU); d = r.uniform(.3, 1.0)
            obs.append(puff_tree((d * 1.1 * math.cos(a), d * .7 * math.sin(a), .26), r.uniform(.45, .8), r.uniform(.26, .40), *r.choice([('#FF7FB0', '#FFD0E4'), ('#FFB04F', '#FFE9A8'), ('#FF8F6A', '#FFD8B8')]), seed=seed * 9 + i))
        if fall:
            wm = mat('fall', lambda n: {'color': '#FFFFFF', 'emit': '#8FD8FF', 'estr': .10, 'alpha': n.math('MULTIPLY', n.maprange(n.noise(n.mapping(n.coord('Object'), (16, 16, 1.0)), 1.4, 5), .36, .66, .05, .85, True), n.maprange(n.sep(n.coord('Object'))[2], -3.6, -1.6, 0, 1, True))}, rough=.3)
            obs.append(tube([(.25, -.55, .27, .20), (.30, -1.12, .24, .20), (.32, -1.32, -.2, .20), (.33, -1.40, -1.4, .24), (.34, -1.42, -3.6, .34)], m=wm, seg=24))
        if house:
            wl = mat('hw', color='#FFFBF0', rough=.6)
            obs += [box((-.45, -.15, .52), (.52, .44, .50), wl, .03), lathe([(.001, .42), (.46, 0), (.44, -.03), (.001, -.03)], mat('rf', color='#E8524F', rough=.5), (-.45, -.15, .77), seg=4, rot=(0, 0, 45), smooth=False), box((-.45, -.38, .44), (.12, .03, .26), mat('dr', color='#2B6EE8', rough=.4), .02), box((-.28, -.38, .56), (.10, .03, .10), glow('#FFD98A', 3), .01), box((-.62, -.38, .56), (.10, .03, .10), glow('#FFD98A', 3), .01), cyl((-.28, -.05, 1.05), .05, .30, mat('ch', color='#C87F5A', rough=.8))]
        return group(obs, loc, (0, 0, r.uniform(-20, 20)), s)
    island((-1.0, 0, -.5), 1.45, 2, 4, True, True)
    island((3.3, 5.0, 1.3), 1.15, 5, 3, True)
    island((-5.3, 7.5, 2.3), 1.35, 7, 3, True)
    island((1.4, 12.5, 4.3), 1.3, 11, 3, True)
    island((8.0, 14, -.4), 1.7, 14, 4, True)
    island((-9.5, 18, -.8), 1.9, 17, 4, False)
    # a rope bridge
    P0, P1 = Vector((.95, .1, -.12)), Vector((2.1, 4.5, 1.45))
    pl = mat('plk', color='#A8683F', rough=.8)
    for i in range(24):
        t = i / 23
        p = P0.lerp(P1, t) - Vector((0, 0, .55 * math.sin(math.pi * t)))
        o = box(tuple(p), (.42, .10, .03), pl, .008); o.rotation_euler = (0, 0, math.atan2(P1.y - P0.y, P1.x - P0.x) - math.pi / 2)
    r = random.Random(4)
    cm = mat('cl', color='#FFFFFF', rough=1, sss=.7, sscale=.4, emit='#FFD0D8', estr=.10)
    base = [cloud(cm, i + 11, 18, 1.7, .7, .055, .15) for i in range(3)]
    for i in range(60):
        y = r.uniform(3, 40)
        copy(base[i % 3], (r.uniform(-1, 1) * (4 + y * .6), y, r.uniform(-6.5, -3.0) + (.16 * y if i % 7 == 0 else 0)), r.uniform(.8, 2.4), (0, 0, r.uniform(0, 360)))
    for o in base:
        o.location = (0, 0, -80)
    # balloons
    for x, y, z, c in ((-3.2, 2.6, 2.9, '#FF5F6E'), (4.9, 3.5, 3.6, '#FFC21F'), (.9, 6, 4.0, '#5C8CFF')):
        bm_ = mat('bal', lambda n, c=c: {'color': n.mix(n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', n.math('ADD', n.math('DIVIDE', n.math('ARCTAN2', n.sep(n.coord('Object'))[1], n.sep(n.coord('Object'))[0]), TAU), .5), 8.0)), .5), c, '#FFFFFF')}, rough=.4, sss=.3)
        group([lathe([(.001, .62), (.30, .56), (.50, .34), (.52, .08), (.36, -.28), (.14, -.52), (.12, -.55)], bm_, seg=64), box((0, 0, -.80), (.20, .20, .16), mat('bk', color='#A8683F', rough=.8), .03)] + [tube([(sx * .10, sy * .10, -.72, .006), (sx * .11, sy * .11, -.52, .006)], m=mat('rp', color='#5A3A2A'), k=2, seg=6) for sx in (-1, 1) for sy in (-1, 1)], (x, y, z), (0, 4, 0), .78)
    sun((-.55, -.35, -.62), .5, '#BFD8FF', 6); sun((-.5, .55, -.55), 3.0, '#FFE4C0', 1.2)
    camera((.2, -9.4, 1.5), (.35, 0, .55), 35)


def desert():
    """Crystal desert, second sunset."""
    sky([(0, '#FFD98A'), (.10, '#FF9A6A'), (.26, '#E8608C'), (.5, '#7A3FA8'), (1, '#1E1A5A')], stars=.5, light=.9, sun=((.22, .95, .10), '#FFF6D8', 260))
    sunm = glow('#FFF3C8', 7)
    ball((8.5, 60, 6.0), 3.6, sunm); ball((-3.5, 60, 9.6), 1.5, glow('#FFB8A0', 6))
    dune = mat('sand', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), .6, 9), [(.35, '#D9744F'), (.7, '#FFB88A')]), 'normal': n.bump(n.math('SINE', n.math('ADD', n.math('MULTIPLY', n.sep(n.coord('Object'))[1], 16.0), n.math('MULTIPLY', n.noise(n.coord('Object'), .8, 5), 16.0))), .28, .05)}, rough=.85, sheen=.4, spec=.2)
    H = lambda x, y: 1.5 * fbm(x * .13, y * .17, 4, 8) + .55 * np.abs(np.sin(y * .33 + 2 * fbm(x * .15, y * .1, 3, 2))) - 1.4 + .012 * np.clip(y, 0, 60)
    terrain(60, 60, 560, H, dune, (0, 24, 0))
    hz = lambda x, y: float(H(np.array([[x]], float), np.array([[y]], float))[0, 0])
    r = random.Random(5)
    cms = [mat('cr', lambda n, a=a, b=b: (lambda z: {'color': n.ramp(z, [(0, a), (1, b)]), 'emit': n.ramp(z, [(0, b), (1, a)]), 'estr': n.maprange(z, 0, 1, .55, .10)})(n.maprange(n.sep(n.coord('Object'))[2], 0, 2.2)), rough=.03, trans=.75, ior=1.35, coat=1) for a, b in (('#5CF0FF', '#E8FFFF'), ('#FF5FC8', '#FFE0F8'), ('#8A6BFF', '#E8E0FF'))]
    for cx, cy, k, s in ((-2.35, 2.6, 0, 1.35), (2.7, 4.6, 1, 1.75), (-5.4, 9.5, 2, 2.6), (6.8, 12, 0, 2.9), (.4, 15, 1, 2.7), (-11, 20, 0, 3.6), (13, 24, 2, 4.0)):
        for i in range(10):
            a = r.uniform(0, TAU); d = r.uniform(0, .75) * s
            lean = d / s * 34
            h = s * r.uniform(.6, 1.6) * (1.25 - .5 * d / s)
            x, y = cx + d * math.cos(a) * .8, cy + d * math.sin(a) * .8
            crystal((x, y, hz(x, y) - .1), h, h * r.uniform(.10, .16), cms[k], (-lean * math.sin(a), lean * math.cos(a), r.uniform(0, 60)), r.choice([5, 6, 6]))
        point((cx, cy - .2, hz(cx, cy) + .5 * s), 60 * s * s, ('#5CF0FF', '#FF5FC8', '#8A6BFF')[k], .4)
    # a lone traveller on a snail
    sh = skin('#7FD8C8', '#3F9E9E', coat=.5)
    sn = [fuse([tube([(-1.1, 0, .12, .05), (-.4, 0, .16, .20), (.6, 0, .18, .22), (1.0, 0, .42, .20), (1.12, 0, .80, .20)]), tube([(1.08, -.09, .92, .05), (1.20, -.16, 1.30, .04)]), tube([(1.08, .09, .92, .05), (1.20, .16, 1.30, .04)])], sh, voxel=.04, smooth=5), ball((1.20, -.16, 1.36), .09, mat('se', color='#0A0710', rough=.1, coat=1)), ball((1.20, .16, 1.36), .09, mat('se', color='#0A0710', rough=.1, coat=1))]
    shell = [torus((-.10, 0, .70), .44 - .0 * i, .30 - i * .07, mat('shl', color=c, rough=.3, coat=.8), (90, 0, 0), seg=48, scale=(1 - .28 * i, 1 - .28 * i, 1 + .1 * i)) for i, c in enumerate(('#FF8A5A', '#FFC27A', '#FFE9C8'))]
    rd = [ball((-.05, 0, 1.52), .24, mat('robe', color='#5A3FC8', rough=.8, sheen=.8), (.9, 1, 1.35)), ball((.02, 0, 1.92), .17, mat('hd', color='#B8F0A8', rough=.4, coat=.4)), lathe([(.001, .20), (.10, .10), (.40, 0), (.38, -.02), (.001, .02)], mat('ht', color='#FFE9A8', rough=.7), (.0, 0, 2.0), seg=40)]
    g = group(sn + shell + rd, (.35, 4.7, hz(.35, 4.7) + .02), (0, 0, 14), .50)
    sun((-.22, -.95, -.22), 4.2, '#FFC08A', 1.6); area((-6, -6, 6), (0, 4, 0), 5, 700, '#B89AFF')
    camera((.1, -3.6, .75), (.25, 6, .95), 32)


def beach():
    """Bioluminescent bay. The water remembers where you stepped."""
    sky([(0, '#3FA8B8'), (.10, '#2B5FA8'), (.35, '#1E2270'), (1, '#060822')], stars=1.5, light=.55)
    planet((-5.4, 52, 14), 6.2, ('#FFE0C0', '#E8A08A', '#FFFFFF'), 'rock', '#FFD8B8', (10, 10, 0), seed=4.4, sun_dir=(.7, -.6, .1), emit=.35)
    planet((8.5, 60, 20), 2.6, ('#A8E0FF', '#5C9AE0', '#FFFFFF'), 'rock', '#B8F0FF', (10, 40, 0), seed=6.4, sun_dir=(-.7, -.6, .1), emit=.35)
    planet((2.5, 60, 9.5), 1.2, ('#FFC8F0', '#C87FD0', '#FFFFFF'), 'rock', '#FFC8F8', (10, 40, 0), seed=1.4, sun_dir=(-.7, -.6, .1), emit=.4)
    shore = lambda y: -1.0 + .22 * y + .9 * np.sin(y * .33) + .35 * np.sin(y * .9 + 1)
    sandH = lambda x, y: np.clip((x - shore(y)) * .16, -1.5, 1.2) + .05 * fbm(x * 1.5, y * 1.5, 4, 3) - .02
    sm = mat('sand', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 3, 9), [(.35, '#3A3A6E'), (.7, '#7A6A9E')]), 'normal': n.bump(n.noise(n.coord('Object'), 40, 6, .7), .5, .02)}, rough=.75, sheen=.3)
    terrain(46, 50, 460, sandH, sm, (3, 18, 0))
    # sea with glowing wave lines that follow the shore
    X = 46
    nx, ny = 700, 620
    xs, ys = np.meshgrid(np.linspace(-26, 9, nx), np.linspace(-5, 55, ny))
    d = shore(ys) - xs           # distance out from the shore
    wv = np.sin(d * 1.9 - .9 * fbm(xs * .3, ys * .3, 4, 9) * 6)
    crest = np.clip((wv - .72) / .28, 0, 1) ** 1.6
    broken = np.clip((fbm(xs * 1.1, ys * 1.1, 5, 4) - .40) * 5, 0, 1)
    near = np.exp(-np.clip(d, 0, 99) / 7.5) * (d > -.35)
    foam = np.exp(-((d + .02 - .16 * np.sin(ys * 2.3) - .2 * fbm(ys * 1.4, ys * 0, 3, 2)) / .16) ** 2)
    gl = np.clip(crest * broken * near * 1.7 + foam * 1.3 + .20 * np.clip((fbm(xs * 2.6, ys * 2.6, 4, 7) - .62) * 6, 0, 1) * near, 0, 1.6)
    Z = -.03 + .07 * wv * np.clip(d / 3, 0, 1) + .05 * fbm(xs * .8, ys * .8, 4, 6)
    co = np.stack([xs, ys, Z], -1).reshape(-1, 3).astype(np.float32)
    i = np.arange((ny - 1) * nx).reshape(ny - 1, nx)[:, :-1].reshape(-1)
    q = np.stack([i, i + 1, i + nx + 1, i + nx], 1).astype(np.int32)
    me = bpy.data.meshes.new('sea'); me.vertices.add(len(co)); me.vertices.foreach_set('co', co.reshape(-1)); me.loops.add(q.size); me.loops.foreach_set('vertex_index', q.reshape(-1)); me.polygons.add(len(q)); me.polygons.foreach_set('loop_start', np.arange(0, q.size, 4, dtype=np.int32)); me.polygons.foreach_set('use_smooth', [True] * len(q)); me.update(calc_edges=True)
    at = me.attributes.new('gl', 'FLOAT', 'POINT'); at.data.foreach_set('value', gl.reshape(-1).astype(np.float32))

    def sea(n):
        a = n.new('ShaderNodeAttribute'); a.attribute_name = 'gl'
        g = a.outputs['Fac']
        co = n.coord('Object')
        sp = n.noise(co, 14, 5, .7)
        k = n.math('MULTIPLY', g, n.maprange(sp, .32, .66, .35, 1.5))
        return {'color': '#06204A', 'emit': n.ramp(k, [(0, '#0A3A9E'), (.35, '#1E9EFF'), (.8, '#5CFFF0'), (1, '#E8FFFF')]), 'estr': n.math('MULTIPLY', k, 4.2), 'normal': n.bump(n.noise(co, 3.2, 8, .62, .5), .35, .10)}
    me.materials.append(mat('sea', sea, rough=.05, coat=1, spec=.8)); link(bpy.data.objects.new('sea', me))
    # glowing footprints from the water to a pair of small friends
    r = random.Random(2)
    fp = glow('#5CFFF0', 3.0)
    for k in range(8):
        y = .1 + k * .46; x = 1.02 + .30 * math.sin(k * .5) + (.13 if k % 2 else -.13)
        zf = float(sandH(np.array([[x]]), np.array([[y]]))[0, 0])
        ball((x, y, zf + .012), 1, fp, (.055, .10, .012), (0, 0, -12), 20)
    for nm, x, y, s, rz in (('p_blip', .95, 3.9, .36, 14), ('p_moss', 1.80, 4.2, .36, -8)):
        dd = getattr(players, nm)(); zf = float(sandH(np.array([[x]]), np.array([[y]]))[0, 0])
        group([o for o in dd['all'] if o], (x, y, zf + 1.25 * s), (0, 0, rz), s)
    # palms of a sort
    for px, py, h, ln in ((4.7, 5.0, 4.0, -.9), (6.0, 9.5, 5.2, -1.2), (3.9, 13.5, 4.4, -.6)):
        zf = float(sandH(np.array([[px]]), np.array([[py]]))[0, 0])
        tube([(px, py, zf - .1, .17), (px + ln * .3, py, zf + h * .5, .12), (px + ln, py - .1, zf + h, .09)], m=mat('tr', color='#2B1E4A', rough=.8))
        for i in range(10):
            a = TAU * i / 10 + .2
            c = (px + ln, py - .1, zf + h)
            tube([c + (.05,), (c[0] + .8 * math.cos(a), c[1] + .8 * math.sin(a), c[2] + .35, .075), (c[0] + 1.6 * math.cos(a), c[1] + 1.6 * math.sin(a), c[2] - .15, .05), (c[0] + 2.0 * math.cos(a), c[1] + 2.0 * math.sin(a), c[2] - .75, .008)], m=mat('lf', color='#1E6E7A', rough=.5, emit='#1FD8C8', estr=.16))
        for i in range(3):
            ball((px + ln + .16 * math.cos(i * 2.1), py - .1 + .16 * math.sin(i * 2.1), zf + h - .18), .12, glow('#FFB45A', 4))
    dust(60, ((-3, 4), (0, 9), (.2, 2.6)), '#BFFFF0', .012, 9, 8)
    area((.2, .8, 2.2), (1.4, 4.1, .4), 1.0, 90, '#D8E8FF', shine=False); point((.35, 3.2, .35), 16, '#5CFFF0', .2)
    area((-5, 10, 8), (0, 6, 0), 6, 900, '#8FB8FF'); area((5, -4, 4), (1, 5, 0), 4, 160, '#C8A8FF'); point((4.0, 4.6, 3.6), 60, '#FFB45A', .3)
    camera((1.9, -4.4, 1.35), (-.2, 9, 1.35), 28)


def donut():
    """Planet Glaze-9. Habitable for up to eleven minutes."""
    world_space('#5A2B9E', '#1E6EA8', '#FF9AD0', base='#070518', strength=1.0, stars=1.4, seed=11.2, scale=1.2, light=.5)
    dough = mat('dough', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 2.6, 10, .6), [(.3, '#C87F3F'), (.7, '#F2BE78')]), 'normal': n.bump(n.noise(n.coord('Object'), 12, 9, .7), .5, .05)}, rough=.7, sss=.35, sscale=.15)
    t = torus((0, 0, 0), 1.45, .78, dough, seg=160, rseg=64)

    def glz(n):
        co = n.coord('Object')
        return {'color': n.ramp(n.noise(co, 1.2, 6), [(.35, '#FF5FA8'), (.65, '#FF9AD0')]), 'normal': n.bump(n.noise(co, 2.4, 4), .10, .1)}
    gm = mat('glz', glz, rough=.10, coat=1, coatr=.02, sss=.4, sscale=.12)
    # glaze: a slightly bigger torus top with a dripping edge
    S, K = 260, 34
    vs, fs = [], []
    for i in range(S):
        a = TAU * i / S
        ext = 16 + 20 * float(fbm(np.array([3.2 * math.cos(a) + 5]), np.array([3.2 * math.sin(a) + 5]), 4, 3)[0]) + 15 * max(0, math.sin(a * 9 + 1.3 * math.sin(a * 2))) ** 3
        for j in range(K + 1):
            b = rad(-ext) + (math.pi + 2 * rad(ext)) * j / K
            e = min(j, K - j) / 3
            rr = .78 + .075 * min(1, e) ** .5
            d = 1.45 + rr * math.cos(b)
            vs.append((d * math.cos(a), d * math.sin(a), rr * math.sin(b)))
    for i in range(S):
        for j in range(K):
            p = i * (K + 1) + j; q = ((i + 1) % S) * (K + 1) + j
            fs.append((p, q, q + 1, p + 1))
    g = mesh_ob('glaze', vs, fs, gm)
    r = random.Random(7)
    cols = ['#FFFFFF', '#5CE1FF', '#FFD23F', '#7CF08A', '#B79BFF', '#FF7A45']
    sm = [mat('spr', color=c, rough=.25, coat=.9) for c in cols]
    base = [tube([(-.06, 0, 0, .021), (.06, 0, 0, .021)], m=m, k=3, seg=12) for m in sm]
    P, M = surface_points(g, 560, 4, keep=lambda p, m: p[:, 2] > -.05)
    for p, m_ in zip(P, M):
        c_ = np.array([p[0], p[1], 0.0]); c_ = c_ / np.linalg.norm(c_) * 1.45
        m_ = (p - c_) / np.linalg.norm(p - c_)
        o = copy(base[r.randrange(6)], tuple(p + m_ * .010))
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = Vector(m_).to_track_quat('Z', 'Y') @ Quaternion((0, 0, 1), r.uniform(0, TAU))
        o.scale = (1, 1, 1)
    for o in base:
        o.location = (0, 0, -90)
    # a small town between the sprinkles
    P, M = surface_points(g, 60, 14, keep=lambda p, m: (p[:, 2] > .55) & (p[:, 1] < .5)); P, M = P[:8], M[:8]
    for i, (p, m_) in enumerate(zip(P, M)):
        c_ = np.array([p[0], p[1], 0.0]); c_ = c_ / np.linalg.norm(c_) * 1.45
        m_ = (p - c_) / np.linalg.norm(p - c_)
        w = mat('hs', color=r.choice(['#FFFFFF', '#FFF1C8', '#D8F4FF']), rough=.5); rf = mat('hr', color=r.choice(['#E8524F', '#5C5CFF', '#1FA88A']), rough=.4)
        h = group([box((0, 0, .06), (.13, .11, .12), w, .01), lathe([(.001, .11), (.115, 0), (.001, 0)], rf, (0, 0, .12), seg=4, rot=(0, 0, 45), smooth=False), box((0, -.057, .06), (.03, .01, .04), glow('#FFE27A', 5), .002)])
        h.location = tuple(p); h.rotation_mode = 'QUATERNION'; h.rotation_quaternion = Vector(m_).to_track_quat('Z', 'Y'); h.scale = (1.7,) * 3
    G = empty()
    bpy.context.view_layer.update()
    for o in list(bpy.context.collection.objects):
        if o is not G and o.parent is None and o.location.z > -50:
            o.parent = G
    G.rotation_euler = (rad(38), rad(-13), rad(20))
    # a chocolate moon and a sugar moon, a holed shadow of an atmosphere
    mm = mat('choc', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 3, 8), [(.3, '#3A1A0E'), (.7, '#7A3F22')]), 'normal': n.bump(n.voronoi(n.coord('Object'), 3.2), .8, .08)}, rough=.3, coat=.7)
    ball((-2.75, -.7, 1.55), .30, mm); ball((2.75, 1.1, -1.35), .22, mat('sug', lambda n: {'normal': n.bump(n.voronoi(n.coord('Object'), 26), .8, .03)}, color='#FFFFFF', rough=.5, sss=.4))
    ringdisk((0, 0, 0), 2.75, 3.45, ('#FFFFFF', '#FFB0D8', '#FFE9F6'), rot=(74, -13, 20), seed=3, dens=.55, lines=20)
    area((-4, -5, 5), (0, 0, 0), 3, 1000, '#FFF1E0'); area((5, 4, 2), (0, 0, 0), 2.5, 1500, '#5CE1FF'); area((-5, 3, -2), (0, 0, 0), 2.5, 1000, '#FF6FD0')
    camera((0, -8.4, .7), (0, 0, .02), 46)


def coffee():
    """Morning. The coffee is very strong."""
    world_color('#FFE4C8', .55)
    wd = mat('tbl', lambda n: {'color': n.ramp(n.noise(n.mapping(n.coord('Object'), (.6, 7, 1)), 2.2, 9, .62), [(.3, '#4A2A1A'), (.55, '#7A4C30'), (.8, '#B08258')]), 'normal': n.bump(n.noise(n.mapping(n.coord('Object'), (.6, 9, 1)), 3, 8), .15, .02)}, rough=.35, coat=.35)
    box((0, 2, -.06), (18, 12, .12), wd, .02)
    cm = mat('mug', color='#FFF8EE', rough=.18, coat=1, sss=.2, sscale=.05)
    prof = [(.001, .0), (.62, .0), (.72, .04), (.90, .30), (1.0, .75), (1.02, 1.18), (1.0, 1.21), (.965, 1.18), (.945, .76), (.85, .34), (.68, .10), (.001, .08)]
    mug = lathe(prof, cm, (0, 0, .10), seg=160)
    hd = tube([(.94, 0, 1.06, .085), (1.36, 0, 1.08, .095), (1.52, 0, .74, .10), (1.28, 0, .42, .09), (.88, 0, .40, .08)], m=cm, seg=28); hd.rotation_euler = (0, 0, rad(-24)); hd.location = (0, 0, .10)
    sau = lathe([(.001, .02), (.70, .02), (1.1, .07), (1.55, .20), (1.62, .22), (1.60, .17), (1.1, .02), (.6, -.02), (.001, -.02)], cm, (0, 0, .04), seg=160)

    def gal(n):
        co = n.coord('Object')
        x, y, z = n.sep(co)
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
        a = n.math('ADD', n.math('ARCTAN2', y, x), n.math('MULTIPLY', n.math('LOGARITHM', n.math('ADD', r, .05), 2.718), 2.9))
        arm = n.math('ADD', .5, n.math('MULTIPLY', n.math('COSINE', n.math('MULTIPLY', a, 2.0)), .5))
        v = n.comb(n.math('MULTIPLY', n.math('COSINE', a), 1.6), n.math('MULTIPLY', n.math('SINE', a), 1.6), n.math('MULTIPLY', r, 4.0))
        s = n.noise(v, 2.0, 11, .68, .3)
        t = n.math('ADD', n.math('MULTIPLY', n.math('POWER', arm, 1.6), n.maprange(s, .25, .75, .35, 1.15)), n.maprange(r, 0, .30, .9, 0, True))
        t = n.math('MULTIPLY', t, n.maprange(r, .55, .95, 1, .25, True))
        col = n.ramp(t, [(0, '#1A0A08'), (.22, '#3A1A3A'), (.42, '#6A3FC8'), (.60, '#E86FB0'), (.80, '#FFD29A'), (1, '#FFFBEA')])
        st = [n.math('MULTIPLY', n.math('LESS_THAN', n.voronoi(co, k), n.math('ADD', .04, n.math('MULTIPLY', n.math('POWER', n.sep(n.voronoi(co, k, out='Color'))[0], 6.0), .18))), n.math('GREATER_THAN', n.sep(n.voronoi(co, k, out='Color'))[1], .45)) for k in (16.0, 34.0)]
        ss = n.math('MAXIMUM', st[0], st[1])
        return {'color': '#120604', 'emit': n.mix(ss, col, '#FFFFFF'), 'estr': n.math('ADD', n.maprange(t, 0, 1, .10, 1.9), n.math('MULTIPLY', ss, 3.0))}
    cof = disk_ob(.965, mat('gal', gal, rough=.03, coat=1)); cof.location = (0, 0, 1.13)
    # steam that remembers being a nebula
    for i, (x, y, c) in enumerate(((-.25, .1, '#C8A8FF'), (.12, .0, '#FFB8E0'), (.42, .15, '#A8E8FF'))):
        tube([(x, y, 1.16, .02), (x - .16, y, 1.55, .10), (x + .16, y, 2.0, .15), (x - .10, y, 2.5, .13), (x + .10, y, 3.0, .02)], m=mat('stm', lambda n, c=c: {'emit': c, 'estr': 1.0, 'color': '#000000', 'alpha': n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1.0, n.facing(.5)), 2.2), n.maprange(n.sep(n.coord('Object'))[2], 1.1, 2.9, .22, .0))}, rough=1, spec=0), k=16)
    ball((.02, .0, 1.62), .055, mat('pl', color='#FF8A5A', rough=.5)); torus((.02, 0, 1.62), .10, .008, mat('pr', color='#FFE9C8', rough=.5), (70, 14, 0), seg=40)
    # spoon, biscuit with a bite, a folded note
    sp = metal('#E6ECF4', .12)
    group([ball((0, 0, 0), 1, sp, (.24, .15, .04)), tube([(.2, 0, .01, .03), (.8, 0, .05, .025), (1.35, 0, .03, .045)], m=sp)], (-2.35, -1.35, .06), (0, 0, 62))
    ck = mat('ck', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 4, 8), [(.3, '#C8843F'), (.7, '#EDBB72')]), 'normal': n.bump(n.noise(n.coord('Object'), 10, 8), .6, .05)}, rough=.8, sss=.2)
    b = boulder((1.75, -1.05, .13), .46, ck, (1, 1, .24), 3, .10, sub=5)
    for i in range(9):
        a = i * 2.4; ball((1.75 + .30 * math.cos(a) * (i % 3) / 2, -1.05 + .30 * math.sin(a) * (i % 3) / 2, .235), .055, mat('cc', color='#3A1A0E', rough=.3, coat=.6), (1, 1, .6), seg=16)
    area((-5.5, 2.5, 6), (0, 0, .6), 2.2, 1500, '#FFE0B0', 'SQUARE'); area((4, -5, 4), (0, 0, .6), 3, 260, '#C8D8FF'); area((3, 5, 3), (0, 0, .8), 2, 420, '#FF9AB8')
    camera((.55, -4.7, 3.75), (.05, 0, .92), 48, 3.4, (0, -.3, 1.1))


def cocktail():
    """One Slow Sunset, with a planet in it."""
    world_color('#0A0618', 1.0)
    bar = mat('bar', color='#1A0E26', rough=.06, coat=1)
    box((0, 1, -.1), (20, 9, .2), bar, .02)
    gl = glass('#FFFFFF', 0, 1.42)
    prof = [(.001, .0), (.66, .0), (.70, .03), (.50, .07), (.10, .12), (.055, .30), (.05, 1.15), (.10, 1.28), (.55, 1.62), (1.05, 2.18), (1.24, 2.62), (1.255, 2.66), (1.235, 2.67), (1.21, 2.63), (1.02, 2.22), (.53, 1.68), (.08, 1.36), (.001, 1.33)]
    g = lathe(prof, gl, seg=200)

    def drink(n):
        z = n.sep(n.coord('Object'))[2]
        c = n.ramp(n.maprange(z, 1.35, 2.42), [(0, '#7A1FD0'), (.35, '#FF2F8E'), (.7, '#FF9A2B'), (1, '#FFF08A')])
        return {'color': c, 'emit': c, 'estr': .55}
    d = lathe([(.001, 1.345), (.075, 1.365), (.525, 1.69), (1.012, 2.225), (1.10, 2.40), (.001, 2.40)], mat('drink', drink, rough=.0, trans=.75, ior=1.33, coat=1), seg=160)
    p = planet((-.28, -.18, 2.40), .30, ('#5CE8D8', '#2FA0C8', '#E8FFF8'), 'gas', '#B8FFF4', (24, 18, 0), seed=2.2, ring=dict(a=1.35, b=2.1, rot=(66, 18, 0), cols=('#FFE9A8', '#FF9AB0', '#FFFFFF')), sun_dir=(-.5, -.8, .5))
    pick = tube([(-.95, -.45, 2.98, .018), (.72, .32, 1.62, .018)], m=metal('#FFC54A', .15)); ball((-1.0, -.47, 3.02), .075, mat('pk', color='#FF3D81', rough=.1, coat=1))
    ball((.10, .02, 2.13), .15, mat('ch', color='#E8123F', rough=.08, coat=1, sss=.2))
    mt = [tube([(1.08, .1, 2.60, .01), (1.18, .05, 2.85, .012), (1.10 + .1 * k, -.05, 3.10 + .05 * k, .004)], m=mat('mt', color='#3FC86A', rough=.4)) for k in range(3)]
    r = random.Random(6)
    for i in range(30):
        a = r.uniform(0, TAU); q = r.uniform(.1, .85); z = r.uniform(1.75, 2.36)
        rr = min(q, (z - 1.4) * .95)
        ball((rr * math.cos(a), rr * math.sin(a), z), r.uniform(.010, .028), glass(ior=1 / 1.33), seg=12)
    torus((0, 0, 2.655), 1.245, .030, mat('sug', lambda n: {'normal': n.bump(n.voronoi(n.coord('Object'), 40), .9, .03), 'emit': '#FFC8F0', 'estr': .35}, color='#FFE0F6', rough=.6), seg=200, rseg=14)
    # the bar behind, out of focus
    cols = ['#FF3D81', '#4FF0FF', '#FFC24F', '#B77BFF', '#FF7A45', '#5CFFA8']
    for i in range(60):
        ball((r.uniform(-9, 9), r.uniform(7, 13), r.uniform(.3, 7)), r.uniform(.07, .22), glow(cols[r.randrange(6)], r.uniform(3, 9)), seg=16)
    for i in range(9):
        x = -5.4 + i * 1.35
        h = r.uniform(1.0, 1.9)
        lathe([(.001, 0), (.30, 0), (.32, h * .55), (.12, h * .75), (.11, h), (.001, h)], mat('bt', color=cols[i % 6], rough=.05, trans=.7, coat=1, emit=cols[i % 6], estr=.35), (x, 6.0, 0), seg=40)
    area((-4, -3, 5), (0, 0, 2), 1.6, 480, '#FFFFFF'); area((4, 3.5, 3.5), (0, 0, 1.8), 1.6, 900, '#4FF0FF'); area((-4, 3.5, 2), (0, 0, 1.8), 1.6, 900, '#FF4FA0'); area((0, 3, .5), (0, 0, 2), 1.2, 200, '#FFC24F', shine=False)
    camera((.35, -8.2, 2.75), (.05, 0, 1.58), 62, 1.6, (0, -.3, 2.3))


def pancakes():
    """A short stack of moons."""
    world_color('#FFD9C0', .5)
    box((0, 3, -.06), (20, 14, .12), mat('t', color='#2FB8B0', rough=.25, coat=.7), .02)
    pl = lathe([(.001, .03), (1.6, .03), (2.1, .10), (2.45, .24), (2.50, .26), (2.46, .20), (2.0, .03), (.001, 0)], mat('pl', color='#FFFFFF', rough=.15, coat=1), seg=160)
    torus((0, 0, .205), 2.33, .022, mat('rm', color='#FF7A45', rough=.3, coat=1), seg=160, rseg=10)

    def moon(n, a='#D8A05A', b='#F8DCA0', s=0.0):
        co = n.mapping(n.coord('Object'), (1, 1, 1), (s, s * 2, 0))
        v = n.voronoi(n.vmath('ADD', co, n.vmath('MULTIPLY', n.noise(co, 2, 3, out=1), (.2, .2, .2))), 2.4)
        c = n.maprange(v, .12, .26, 0, 1, True)
        z = n.sep(n.coord('Object'))[2]
        col = n.mix(c, a, b)
        side = n.maprange(n.math('ABSOLUTE', z), .02, .15, 1, 0, True)
        return {'color': n.mix(n.math('MULTIPLY', side, .8), col, '#FFF1C8'), 'normal': n.bump(n.math('ADD', c, n.math('MULTIPLY', n.noise(co, 12, 7), .25)), .7, .06)}
    r = random.Random(3)
    z = .16
    for i in range(6):
        R = 1.62 - .05 * i + r.uniform(-.06, .06)
        m = mat('moon', lambda n, i=i: moon(n, s=i * 1.7), rough=.6, sss=.35, sscale=.1)
        o = lathe([(.001, -.14), (R * .90, -.14), (R * .985, -.08), (R, 0), (R * .985, .08), (R * .90, .14), (.001, .15)], m, (r.uniform(-.09, .09), r.uniform(-.09, .09), z + .14), seg=128, rot=(r.uniform(-1.6, 1.6), r.uniform(-1.6, 1.6), r.uniform(0, 360)))
        z += .285
    top = z + .01
    # syrup: liquid starlight
    sy = mat('sy', lambda n: {'color': '#C8620A', 'emit': n.ramp(n.noise(n.coord('Object'), 2.6, 7), [(.35, '#7A2A00'), (.6, '#D9740A'), (.8, '#FFC23A')]), 'estr': .34}, rough=.03, trans=.15, ior=1.4, coat=1)
    bits = [ball((0, 0, top), 1, None, (1.12, 1.05, .10))]
    for i in range(11):
        a = TAU * i / 11 + r.uniform(-.15, .15)
        L = r.uniform(.45, 1.55); R = 1.50
        c, s = math.cos(a), math.sin(a)
        bits.append(tube([(.7 * c, .7 * s, top + .0, .13), (1.30 * c, 1.30 * s, top + .0, .11), (R * 1.0 * c, R * 1.0 * s, top - .14, .085), (R * 1.055 * c, R * 1.055 * s, top - .16 - L * .6, .07), (R * 1.06 * c, R * 1.06 * s, top - .16 - L, .105)]))
    fuse(bits, sy, voxel=.035, smooth=6)
    box((.05, -.05, top + .24), (.55, .52, .24), mat('but', color='#FFF08A', rough=.25, sss=.5, coat=.5), .07, (3, 5, 24), 5)
    for i in range(13):
        a = r.uniform(0, TAU); q = r.uniform(1.75, 2.2)
        ball((q * math.cos(a), q * math.sin(a), .22), r.uniform(.09, .15), mat('bb', color=r.choice(['#4F3FD8', '#FF2F6E', '#7A2BC8']), rough=.25, coat=.8, sss=.3), seg=24)
    fk = metal('#EEF2F8', .1)
    group([tube([(0, -1.5, 0, .05), (0, -.4, .06, .035), (0, .1, .02, .07)], m=fk)] + [tube([(dx, .1, .02, .022), (dx, .62, .06, .016)], m=fk) for dx in (-.09, -.03, .03, .09)], (2.95, -.4, .10), (0, 0, -8))
    lathe([(.001, 0), (.40, 0), (.50, .5), (.44, .95), (.50, 1.05), (.46, 1.05), (.40, .95), (.001, .9)], mat('jug', color='#FFFFFF', rough=.15, coat=1), (-3.1, 1.5, 0), seg=80)
    st = [ball((r.uniform(-7, 7), r.uniform(6, 9), r.uniform(.4, 5)), r.uniform(.06, .16), glow(r.choice(['#FFFFFF', '#FFE27A', '#FF9AB0']), 5), seg=16) for _ in range(34)]
    backdrop('#FFB08A', '#B03F8E', y=10, size=16, center=(0, .16), radius=.5, strength=.95, seed=3)
    area((-4, -4, 6), (0, 0, 1), 2.4, 900, '#FFF1DC'); area((5, 3, 4), (0, 0, 1), 2, 1000, '#FF7AB0'); area((-5, 3, 2.5), (0, 0, 1), 2, 700, '#7FE8FF')
    camera((.3, -7.0, 4.3), (.05, 0, .98), 50, 4.0, (0, -1.2, 1.5))
