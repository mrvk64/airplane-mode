# Post pictures, part two.
from scenelib import *
import cast_a, cast_b, cast_c, players


def every(d):
    return [o for o in d['all'] if o]


def person(mod, name, loc, rz=0, s=1.0, rx=0):
    d = getattr(mod, name)()
    g = group([o for o in every(d) if o.parent is None], loc, (rx, 0, rz), s)
    d['g'] = g
    return d


def wood(a='#6B3416', b='#C87F42', rough=.45, coat=.4, k=(1, 7, 7)):
    return mat('wood', lambda n: {'color': n.ramp(n.noise(n.mapping(n.coord('Object'), k), 2.4, 7, .6), [(.3, a), (.7, b)]), 'normal': n.bump(n.noise(n.mapping(n.coord('Object'), k), 4, 7), .2, .02)}, rough=rough, coat=coat)


def hats(ad=True):
    """A Hat For Your Other Hat. The recommended number is all of them."""
    world_color('#101A3E', .5)
    d = person(players, 'p_blip', (0, 0, -2.75), 0, .78)
    z = -1.66
    felt = lambda c, sh=.8: mat('felt', color=c, rough=.75, sheen=sh, coat=.05)
    H = []

    def add(objs, h, dx, lean):
        nonlocal z
        g = group(objs, (dx, 0, z), (0, lean, 0))
        H.append(g)
        z += h
    add([lathe([(.001, .62), (.30, .60), (.40, .52), (.42, .10), (.44, .05), (.80, .02), (.84, .04), (.82, -.02), (.42, -.03), (.001, -.03)], felt('#1E2140')), torus((0, 0, .12), .425, .05, felt('#FF3D81'), scale=(1, 1, 1.2))], .60, .03, 3)
    add([lathe([(.001, .40), (.22, .39), (.40, .26), (.46, .05), (.47, 0), (.001, 0)], mat('ch', color='#FFFDF6', rough=.7, sss=.3)), fuse([ball((.24 * math.cos(a), .24 * math.sin(a), .48), .23) for a in [TAU * i / 6 for i in range(6)]] + [ball((0, 0, .58), .27)], mat('ch', color='#FFFDF6', rough=.7, sss=.3), voxel=.03, smooth=4)], .70, -.04, -4)
    straw = mat('straw', lambda n: {'normal': n.bump(n.math('SINE', n.math('MULTIPLY', n.vmath('LENGTH', n.coord('Object'), out='Value'), 90.0)), .4, .02)}, color='#F2CF7A', rough=.7)
    add([lathe([(.001, .36), (.24, .35), (.33, .24), (.36, .04), (.78, -.02), (.80, -.04), (.36, -.03), (.001, -.03)], straw), torus((0, 0, .06), .355, .035, felt('#2FC8A8'))] + [ball((.36 * math.cos(a), .36 * math.sin(a), .10), .075, mat('fl', color=c, rough=.5)) for a, c in ((-1.9, '#FF5F7A'), (-1.5, '#FFD23F'), (-1.1, '#B77BFF'))], .36, .05, 5)
    add([lathe([(.001, 1.15), (.05, 1.10), (.42, .02), (.40, 0), (.001, 0)], mat('pty', lambda n: {'color': n.mix(n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', n.math('ADD', n.sep(n.coord('Object'))[2], n.math('DIVIDE', n.math('ARCTAN2', n.sep(n.coord('Object'))[1], n.sep(n.coord('Object'))[0]), 9.0)), 3.2)), .5), '#5CE1FF', '#FF5FA8')}, rough=.35, coat=.6)), ball((0, 0, 1.18), .11, felt('#FFE27A', 1))], .52, -.05, -3)
    gold = metal('#FFC54A', .15)
    cr = [lathe([(.33, 0), (.36, .02), (.37, .22), (.35, .22), (.32, .02)], gold), torus((0, 0, .02), .35, .035, mat('erm', color='#FFFFFF', rough=.95, sheen=1))]
    for i in range(8):
        a = TAU * i / 8
        cr += [cyl((.36 * math.cos(a), .36 * math.sin(a), .32), .06, .22, gold, r2=.005, bevel=0, seg=20), ball((.36 * math.cos(a), .36 * math.sin(a), .45), .035, mat('gem', color=['#FF2F5E', '#3FD8FF', '#7CFF8A', '#B77BFF'][i % 4], rough=.05, trans=.6, coat=1, emit=['#FF2F5E', '#3FD8FF', '#7CFF8A', '#B77BFF'][i % 4], estr=.5), seg=16)]
    add(cr, .30, .06, 6)
    add([lathe([(.001, .34), (.20, .32), (.36, .18), (.40, 0), (.001, 0)], felt('#E8323F')), ball((0, 0, .36), .05, felt('#E8323F'))], .30, -.02, -5)
    add([lathe([(.001, .28), (.18, .26), (.29, .14), (.31, 0), (.001, 0)], mat('hd', color='#FFC21F', rough=.2, coat=1)), ball((0, -.28, .02), 1, mat('hd', color='#FFC21F', rough=.2, coat=1), (.24, .16, .02)), ball((0, -.29, .17), .06, glow('#FFFBE0', 10), (1, .5, 1))], .27, .03, 4)
    add([lathe([(.001, .52), (.16, .51), (.21, .46), (.22, .05), (.40, .02), (.41, 0), (.001, 0)], felt('#5A2BC8')), torus((0, 0, .08), .222, .028, felt('#FFD23F'))], .50, -.03, -5)
    add([lathe([(.001, .20), (.10, .19), (.16, .10), (.17, 0), (.001, 0)], felt('#1FA8A0')), ball((0, 0, .22), .035, felt('#FFFFFF'))], .20, .02, 6)
    add([lathe([(.001, .13), (.055, .125), (.065, .01), (.12, 0), (.001, 0)], felt('#1E2140'))], .1, .0, 2)
    # a price tag, because Gleeb
    tag = [plate([(-.34, .2), (.24, .2), (.40, 0), (.24, -.2), (-.34, -.2)], .03, mat('tg', color='#FFFFFF', rough=.4)), text('1 HAT', (-.03, -.03, .06), .15, mat('tx', color='#1E2140', rough=.5), (90, 0, 0), .004), text('(x11)', (-.03, -.03, -.09), .13, mat('tx', color='#E8123F', rough=.5), (90, 0, 0), .004)]
    group(tag, (1.42, -.45, -.62), (0, -14, 8), 1.0); tube([(.75, -.25, -.45, .008), (1.1, -.42, -.36, .008), (1.62, -.45, -.62, .008)], m=mat('s', color='#FFFFFF', rough=.6))
    backdrop('#FF9A6B', '#5A1E8C', y=6, size=16, center=(0, .06), radius=.42, seed=2)
    area((-3.4, -5, 4.5), (0, 0, 0), 2.4, 800, '#FFF4E4'); area((3.8, 3, 3), (0, 0, 0), 2, 1300, '#FFB35A'); area((-4, 3, 0), (0, 0, -.5), 2, 1000, '#5CE1FF'); area((3, -5, -2), (0, 0, -1), 3, 160, '#C8A8FF')
    if ad:      # the still is an advert, the channel is not
        w_ = mat('ad', color='#FFFFFF', rough=.25, coat=.8, emit='#FFFFFF', estr=.25); y_ = mat('ad2', color='#FFD23F', rough=.25, coat=.8, emit='#FFC21F', estr=.35)
        for t_, x_, z_, s_, m_ in (('A HAT', -2.55, 1.15, .78, w_), ('FOR YOUR', -2.55, .42, .52, w_), ('OTHER', -2.55, -.32, .80, y_), ('HAT', -2.55, -1.10, .80, y_)):
            text(t_, (x_, -.2, z_), s_, m_, (90, 0, 9), .07, bevel=.014)
        camera((.0, -12.0, -.35), (-.55, 0, -.22), 48)
    else:
        camera((.2, -12.6, -.35), (.05, 0, -.20), 46)
    return d, H


def spoon():
    """The Everything Spoon. It is a fork."""
    world_color('#080512', .6)
    vel = mat('vel', color='#7A0E2E', rough=.9, sheen=1.0, sheenr=.3, sheent=lin('#FF8AA8'))
    box((0, 0, -1.75), (1.7, 1.7, 1.3), mat('ped', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 1.6, 10, .65, 2.4), [(.40, '#F6F0E8'), (.5, '#B8A8A0'), (.54, '#FFFDF8')])}, rough=.12, coat=1), .05)
    fuse([box((0, 0, -1.02), (1.35, 1.05, .20), bevel=.09)], vel, voxel=.04, smooth=6)
    fk = metal('#EAF0FA', .20)
    bits = [tube([(0, 0, -.92, .10), (0, 0, -.35, .07), (0, 0, .35, .055), (0, -.02, .75, .10)]), ball((0, -.02, .95), .30, scale=(1.05, .22, .75))]
    for i in range(4):
        x = -.225 + .15 * i
        bits.append(tube([(x, -.03, 1.05, .055), (x * 1.04, -.10, 1.45, .045), (x * 1.06, -.05, 1.86, .018)]))
    group([fuse(bits, fk, voxel=.018, smooth=5)], (0, 0, .0), (0, 7, 0), 1.0)
    # a small brass plate that disagrees with the evidence
    br = metal('#E8B45A', .22)
    box((0, -.875, -1.52), (1.16, .04, .42), mat('pq', color='#FFD98A', rough=.35, coat=.6), .02); text('SPOON', (0, -.90, -1.52), .31, mat('en', color='#3A1408', rough=.5), (90, 0, 0), .006)
    # rope and visitors
    for x in (-2.5, 2.5):
        cyl((x, -.9, -1.75), .05, 1.35, br); ball((x, -.9, -1.03), .10, br); cyl((x, -.9, -2.38), .24, .06, br)
    for a, b in ((-2.5, -5.2), (2.5, 5.2)):
        tube([(a, -.9, -1.12, .05), ((a + b) / 2, -.9, -1.5, .05), (b, -.9, -1.12, .05)], m=vel)
    fl = box((0, 2, -2.44), (22, 14, .08), checks('#2B1E3A', '#120A1E', .9, .10), .01)
    for i in range(7):      # paintings of other spoons, blurred behind
        x = -7.2 + i * 2.4
        box((x, 5.2, .5), (1.5, .1, 1.9), metal('#C8923F', .3), .05); box((x, 5.12, .5), (1.2, .06, 1.6), mat('pt', color=['#2B6EE8', '#E85F8A', '#1FA88A', '#F2A01E', '#7A4FE8', '#E8524F', '#3FB8D8'][i], rough=.5, emit=['#2B6EE8', '#E85F8A', '#1FA88A', '#F2A01E', '#7A4FE8', '#E8524F', '#3FB8D8'][i], estr=.10), .02)
    box((0, 5.6, 1), (24, .2, 8), mat('wl', color='#2A1238', rough=.8), .01)
    sp = bpy.data.lights.new('sp', 'SPOT'); sp.energy = 1500; sp.spot_size = rad(34); sp.spot_blend = .5; sp.shadow_soft_size = .2; sp.color = lin('#FFF1D8')[:3]
    o = link(bpy.data.objects.new('sp', sp)); o.location = (0, -2.0, 6.4); o.rotation_euler = (Vector((0, 0, -.6)) - o.location).to_track_quat('-Z', 'Y').to_euler()
    cone = cyl((0, -.9, 2.4), .15, 6.6, mat('cone', lambda n: {'color': '#000000', 'emit': '#FFE9C8', 'estr': 1.0, 'alpha': n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1.0, n.facing(.5)), 2.0), n.maprange(n.sep(n.coord('Object'))[2], -3.3, 3.3, .10, .0))}, rough=1, spec=0), r2=None, bevel=0, cap=False); cone.scale = (1, 1, 1)
    for v in cone.data.vertices:
        k = .5 - v.co.z / 6.6
        v.co.x *= 1 + 12 * k; v.co.y *= 1 + 12 * k
    dust(70, ((-1.3, 1.3), (-1.3, 1), (-.8, 3)), '#FFE9C8', .008, 7, 5)
    area((-3.5, -3, 1.5), (0, 0, .3), 1.2, 260, '#5CE1FF'); area((3.5, -2.5, 1.0), (0, 0, .3), 1.2, 260, '#FF5FA8'); area((0, 3.4, 3), (0, 0, .4), 2, 500, '#FFC27A'); area((-1.2, -6.5, 3.2), (0, 0, -.3), 3.2, 260, '#FFF4E4')
    camera((.75, -7.4, .45), (.0, 0, .02), 48, 2.2, (0, -.1, .6))


def tuesday():
    """Bottled Tuesday. Keep cool. Do not open on a Monday."""
    world_color('#1A0E1E', .5)
    shelf = wood('#3A1A0E', '#8C4F2B', .4, .5, (.7, 8, 8))
    box((0, .6, -1.42), (14, 3.4, .22), shelf, .04); box((0, 2.6, 0), (14, .2, 8), wood('#2A1210', '#6B3A26', .6, .2, (8, 1, .7)), .02); box((0, .6, 3.0), (14, 3.4, .22), shelf, .04)
    prof = [(.001, -1.30), (1.00, -1.30), (1.14, -1.24), (1.18, -1.10), (1.18, .75), (1.08, 1.08), (.78, 1.28), (.72, 1.38), (.72, 1.50), (.76, 1.54), (.70, 1.55), (.67, 1.50), (.67, 1.38), (.73, 1.25), (1.03, 1.05), (1.13, .75), (1.13, -1.10), (1.09, -1.19), (.98, -1.24), (.001, -1.24)]
    lathe(prof, thin('#FAFFFF', 1.2, .25), seg=160)
    ck = mat('cork', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 9, 8, .7), [(.35, '#8C5A30'), (.65, '#DDAE74')]), 'normal': n.bump(n.noise(n.coord('Object'), 14, 8, .7), .7, .04)}, rough=.9)
    cyl((0, 0, 1.66), .70, .46, ck, r2=.76, bevel=.04)
    # inside: a small wet office
    fl = cyl((0, 0, -1.17), 1.08, .10, mat('cp', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 26, 4, .7), [(.3, '#4A5A7A'), (.7, '#7A8AA8')])}, rough=1), bevel=.02)
    dw = wood('#7A4F2B', '#D9A56A', .5, .3)
    ds = [box((0, 0, 0), (1.05, .52, .05), dw, .012)] + [box((sx * .47, sy * .21, -.24), (.05, .05, .46), dw, .01) for sx in (-1, 1) for sy in (-1, 1)] + [box((.30, .02, -.13), (.34, .44, .20), dw, .01)]
    pc = mat('pc', color='#E8E0D0', rough=.45)
    ds += [box((-.12, .08, .20), (.36, .26, .32), pc, .04), box((-.12, -.06, .21), (.27, .03, .21), glow('#7FD8FF', 2.6), .02), box((-.12, -.17, .035), (.34, .13, .03), pc, .008), cyl((.36, -.10, .08), .045, .11, mat('mg', color='#FF7A45', rough=.3, coat=.8), bevel=.008, seg=28)]
    ds += [box((.36, .12, .035 + i * .022), (.22, .28, .02), mat('pp', color='#FFFFFF', rough=.8), .002, (0, 0, (i * 37) % 11 - 5)) for i in range(7)]
    group(ds, (.05, .05, -.66), (0, 0, -14))
    chm = mat('chr', color='#2FA89A', rough=.6, sheen=.5)
    group([box((0, 0, 0), (.36, .34, .07), chm, .03), box((0, .17, .28), (.34, .06, .36), chm, .03), cyl((0, 0, -.16), .025, .26, metal()), cyl((0, 0, -.29), .16, .03, metal(), bevel=.01)], (-.05, -.52, -.80), (0, 0, 158))
    # the calendar, and the weather
    cal = [box((0, 0, 0), (.40, .025, .46), mat('cl', color='#FFFFFF', rough=.6), .01), box((0, -.012, .17), (.40, .025, .12), mat('cr', color='#E8323F', rough=.5), .006), text('TUE', (0, -.028, -.04), .17, mat('ct', color='#16182B', rough=.6), (90, 0, 0), .003)]
    group(cal, (.52, .55, .02), (0, 0, -24)); group([box((0, 0, 0), (.3, .02, .3), mat('cl', color='#FFF6E0', rough=.6), .01)], (-.55, .60, -.02), (0, 6, 22))
    cl = mat('cloud', color='#C8D4EC', rough=1, sss=.7, sscale=.25, emit='#9FB4E0', estr=.22)
    fuse([ball((-.45, .05, .62), .30), ball((-.08, -.12, .72), .36), ball((.35, .05, .66), .32), ball((.10, .30, .60), .30), ball((-.25, .32, .58), .27), ball((.60, .18, .58), .22), ball((-.66, -.10, .56), .20)], cl, voxel=.028, smooth=4)
    r = random.Random(4)
    rm = mat('rain', color='#A8E0FF', rough=0, emit='#8FD0FF', estr=1.1)
    base = ball((0, 0, -60), 1, rm, seg=10)
    for _ in range(170):
        a = r.uniform(0, TAU); q = .98 * math.sqrt(r.random())
        copy(base, (q * math.cos(a), q * math.sin(a), r.uniform(-1.05, .45)), (.006, .006, .045))
    lp = lathe([(.05, .16), (.19, 0), (.18, 0), (.045, .155)], mat('sh', color='#FFD98A', rough=.5, emit='#FFC24F', estr=3), (.42, .0, -.36), rot=(0, -18, 0)); tube([(.62, .06, -.63, .012), (.66, .05, -.35, .012), (.47, .0, -.20, .012)], m=metal('#E8C15A'))
    point((.40, 0, -.42), 7, '#FFC878', .05); point((-.05, -.35, -.30), 5, '#8FD8FF', .08); point((0, -.7, .15), 11, '#C8DCFF', .2)
    # the label
    vs, fs = [], []
    for i in range(41):
        a = rad(-36 + 72 * i / 40)
        for z in (-.30, .32):
            vs.append((1.195 * math.sin(a), -1.195 * math.cos(a), z - .62 - .02))
    for i in range(40):
        fs.append((i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1))
    # small tag on a string instead of covering the scene
    tg = mat('tg', color='#F6E3BC', rough=.7)
    group([plate([(-.40, .20), (.40, .20), (.40, -.20), (-.40, -.20), (-.52, 0)], .02, tg), text('Tuesday', (.0, -.02, .04), .19, mat('tk', color='#4A2412', rough=.6), (90, 0, 0), .003), text('best before Weds', (.0, -.02, -.11), .075, mat('tk', color='#8C4F2B', rough=.6), (90, 0, 0), .002)], (.62, -1.02, .78), (4, 9, 16), 1.0)
    torus((0, 0, 1.33), .745, .022, mat('tw', color='#C8965A', rough=.9), rot=(3, 2, 0), seg=100, rseg=10); tube([(.30, -.68, 1.32, .014), (.24, -1.0, 1.10, .012), (.12, -.98, .80, .012)], m=mat('tw', color='#C8965A', rough=.9))
    # neighbours on the shelf
    for x, y, c, s in ((-2.7, .55, '#FFB04F', .82), (2.75, .5, '#FF6FB0', .88), (-4.7, .9, '#5CE8C8', 1.0), (4.8, .9, '#8F7AFF', .95)):
        lathe([(a * s, b * s) for a, b in prof], thin('#FAFFFF', 1.1, .25), (x, y, -1.30 * (1 - s)), seg=96); cyl((x, y, 1.66 * s - 1.30 * (1 - s)), .70 * s, .46 * s, ck, r2=.76 * s)
        ball((x, y, -.15), .52 * s, glow(c, 1.8)); fuse([ball((x + r.uniform(-.4, .4) * s, y + r.uniform(-.3, .3) * s, -.75 + r.uniform(-.1, .1)), .38 * s) for _ in range(6)], mat('fg', color=c, rough=1, sss=.6, emit=c, estr=.25), voxel=.05, smooth=4); point((x, y, 0), 14, c, .3)
    area((-4, -5, 4), (0, 0, 0), 2.2, 430, '#FFE9D0'); area((4.5, -2.5, 1), (0, 0, 0), 1.5, 260, '#7FB8FF'); area((0, 1.6, 2.6), (0, 0, 0), 1.6, 120, '#FFB87A')
    camera((.25, -6.7, .55), (.05, 0, .12), 47, 2.6, (0, -.5, -.1))


def picnic():
    """Lunch, with a view of everything else."""
    world_space('#1E3A9E', '#8C2F9E', '#FFB08A', base='#04050F', strength=.95, stars=1.3, seed=5.7, scale=1.1, light=.5)
    planet((3.6, 22, 3.6), 5.6, ('#FFD9A0', '#D98A5A', '#FFF1D0'), 'gas', '#FFD0A0', (24, 16, 0), seed=1.1, ring=dict(a=1.3, b=2.25, rot=(76, 16, 0), cols=('#FFE0B0', '#B07A6A', '#FFF6E4')), sun_dir=(-.8, -.4, .3))
    boulder((0, .5, -3.05), 3.2, rockmat('#3A4A6E', '#7A8CB0', top='#8FA4CC', scale=1.5), (1.4, 1.1, .85), 6, .14, flat=.72, sub=6)
    top = -.78
    bl = mat('bl', lambda n: (lambda s: {'color': n.mix(n.math('MULTIPLY', n.math('ADD', n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', s[0], 2.6)), .5), n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', s[1], 2.6)), .5)), .5), '#FFF6EE', '#E8203F')})(n.sep(n.coord('Object'))), rough=.85, sheen=.5)
    H = lambda x, y: .035 * fbm(x * 1.8, y * 1.8, 3, 4) + .02 * np.sin(x * 5) * np.sin(y * 4)
    b = terrain(2.9, 2.2, 90, H, bl, (0, 0, 0)); b.location = (.05, -.35, top + .03); b.rotation_euler = (0, 0, rad(-11)); sd = b.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .025
    # basket
    wk = mat('wk', lambda n: (lambda s: {'color': n.ramp(n.noise(n.coord('Object'), 8, 5), [(.3, '#A8683A'), (.7, '#E0A868')]), 'normal': n.bump(n.math('MULTIPLY', n.math('SINE', n.math('MULTIPLY', s[2], 60.0)), n.math('SINE', n.math('MULTIPLY', n.math('ARCTAN2', s[1], s[0]), 40.0))), .8, .04)})(n.sep(n.coord('Object'))), rough=.7)
    group([lathe([(.001, 0), (.40, 0), (.50, .40), (.53, .42), (.50, .44), (.46, .40), (.37, .04), (.001, .04)], wk, seg=96), tube([(-.50, 0, .40, .035), (-.36, 0, .82, .035), (.36, 0, .82, .035), (.50, 0, .40, .035)], m=wk), ball((-.12, -.05, .44), .22, mat('bn', color='#D98A3F', rough=.5, coat=.4), (1.3, .8, .7), (0, 0, 20)), ball((.20, .05, .45), .15, mat('ap', color='#5CE05A', rough=.2, coat=1)), ball((.05, -.20, .45), .13, mat('ap2', color='#8F5CFF', rough=.2, coat=1)), lathe([(.06, 0), (.08, .5), (.03, .66), (.03, .84), (.001, .84)], mat('bt', color='#1FA87A', rough=.05, trans=.7, coat=1), (-.22, .14, .30), rot=(0, -16, 0), seg=40)], (-.75, .15, top + .06), (0, 0, 14), .95)
    wh = mat('wh', color='#FFFFFF', rough=.15, coat=1)
    for x, y in ((.35, -.72), (1.0, .10)):
        lathe([(.001, .01), (.20, .01), (.30, .05), (.31, .06), (.20, .0), (.001, 0)], wh, (x, y, top + .09), seg=64)
    # a sandwich, cut into moons
    br = mat('br', lambda n: {'normal': n.bump(n.noise(n.coord('Object'), 30, 6, .7), .6, .02)}, color='#FFE3B0', rough=.8, sss=.3)
    for k, (c, z, s) in enumerate((('b', .10, 1), ('#6FD84F', .135, 1.05), ('#FF8FA8', .155, 1.0), ('#FFD23F', .175, 1.06), ('b', .21, 1))):
        cyl((.35, -.72, top + z + .02), .17 * s, .045 if c == 'b' else .02, br if c == 'b' else mat('f', color=c, rough=.4, sss=.3), bevel=.012, seg=40)
    ball((1.0, .10, top + .20), .11, mat('dn', color='#7FE8D8', rough=.3, coat=.8), seg=32); torus((1.0, .10, top + .20), .17, .02, mat('dr', color='#FFB0D0', rough=.4), (64, 16, 0), seg=60)
    th = [cyl((1.45, -.55, top + .32), .13, .48, mat('th', color='#2FA8E8', rough=.25, coat=.8), bevel=.03), cyl((1.45, -.55, top + .60), .10, .12, wh, bevel=.02), lathe([(.001, 0), (.08, 0), (.10, .14), (.09, .14), (.07, .02), (.001, .02)], wh, (1.15, -.85, top + .09), seg=40)]
    tube([(1.15, -.85, top + .22, .01), (1.10, -.85, top + .38, .022), (1.19, -.85, top + .54, .018), (1.13, -.85, top + .72, .002)], m=mat('sm', color='#FFFFFF', rough=1, alpha=.25, emit='#FFFFFF', estr=.4))
    # two friends
    person(players, 'p_octo', (-1.75, .85, top + .80), 34, .58); person(players, 'p_cactus', (1.95, .95, top + .92), -30, .56)
    pt = [tube([(2.62, .8, top - .3, .03), (2.62, .8, top + 1.5, .03)], m=metal()), plate([(0, .28), (.72, .18), (.58, 0), (.72, -.18), (0, -.12)], .02, mat('fg', color='#FF7A45', rough=.7, sheen=.4), (2.64, .8, top + 1.2), (0, 0, 14))]
    dust(40, ((-3, 3), (-2, 2), (-.6, 1.8)), '#FFE9C8', .010, 8, 6)
    area((-5, -4, 5), (0, 0, 0), 2.6, 700, '#FFF1E0'); area((5, 5, 4), (0, 0, 0), 3, 1000, '#FFB07A'); area((-6, 4, 2), (0, 0, 0), 3, 700, '#7A9CFF')
    camera((-.2, -7.6, 1.25), (.08, 0, -.05), 44)


def snowglobe():
    """Please do not shake the universe."""
    world_color('#1E1436', .5)
    box((0, 1.0, -1.72), (14, 5, .25), wood('#5A2E1A', '#B5743F', .35, .5, (.6, 7, 7)), .03)
    base = [lathe([(.001, -1.60), (1.30, -1.60), (1.36, -1.52), (1.30, -1.36), (1.14, -1.22), (1.12, -1.02), (1.05, -.92), (.001, -.92)], wood('#3A1A10', '#7A3A20', .2, 1, (3, 3, 1)), seg=128), torus((0, 0, -.96), 1.08, .05, metal('#FFC54A', .15)), torus((0, 0, -1.42), 1.33, .03, metal('#FFC54A', .15))]
    plq = box((0, -1.33, -1.47), (.95, .05, .17), metal('#FFC54A', .2), .02, (-8, 0, 0)); text('UNIVERSE  4 of 9', (0, -1.365, -1.47), .095, mat('en', color='#3A1A08', rough=.5), (82, 0, 0), .003)
    # the galaxy inside
    def gal(n):
        co = n.coord('Object'); x, y, z = n.sep(co)
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
        a = n.math('ADD', n.math('ARCTAN2', y, x), n.math('MULTIPLY', n.math('LOGARITHM', n.math('ADD', r, .04), 2.718), 3.0))
        arm = n.math('ADD', .5, n.math('MULTIPLY', n.math('COSINE', n.math('MULTIPLY', a, 2.0)), .5))
        s = n.noise(n.comb(n.math('MULTIPLY', n.math('COSINE', a), 1.6), n.math('MULTIPLY', n.math('SINE', a), 1.6), n.math('MULTIPLY', r, 4.0)), 2.2, 11, .68, .3)
        t = n.math('MULTIPLY', n.math('POWER', arm, 1.5), n.maprange(s, .28, .72, .2, 1.2))
        t = n.math('ADD', t, n.maprange(r, 0, .28, 1.0, 0, True))
        t = n.math('MULTIPLY', t, n.maprange(r, .45, 1.02, 1, 0, True))
        return {'color': '#000000', 'emit': n.ramp(t, [(.05, '#3A2BC8'), (.30, '#C84FE0'), (.55, '#FF9A8A'), (.85, '#FFF1C8')]), 'estr': n.math('MULTIPLY', t, 3.4), 'alpha': n.maprange(t, .03, .35, 0, 1, True)}
    g = disk_ob(1.04, mat('gal', gal, rough=1, spec=0)); g.location = (0, 0, .02); g.rotation_euler = (rad(24), rad(-16), 0)
    r = random.Random(3); cols = ['#FFFFFF', '#BFE0FF', '#FFD9B0', '#FFB8E8']
    bs = [ball((0, 0, -70), 1, glow(c, 10), seg=8) for c in cols]
    for _ in range(420):
        while True:
            p = (r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-.9, 1))
            if sum(q * q for q in p) < 1.05 and p[2] > -.88:
                break
        copy(bs[r.randrange(4)], p, .004 + .012 * r.random() ** 4)
    for x, y, z, R, c in ((-.62, -.45, -.30, .13, ('#FF9A5A', '#D9543F', '#FFD9A8')), (.66, -.30, .42, .10, ('#5CD8E8', '#2F8FC8', '#E0FFFF')), (.30, -.62, -.52, .075, ('#C8A8FF', '#8F6BE8', '#FFFFFF'))):
        planet((x, y, z), R, c, 'gas', None, (20, 20, 0), seed=R * 40, ring=dict(rot=(66, 20, 0)) if R == .13 else None, emit=.35, seg=64)
    sn = mat('sn', color='#FFFFFF', rough=.9, sss=.5, sscale=.1); fuse([ball((r.uniform(-.7, .7), r.uniform(-.6, .6), -1.02 + r.uniform(0, .06)), r.uniform(.18, .34), scale=(1, 1, .45)) for _ in range(14)], sn, voxel=.035, smooth=5)
    gl = ball((0, 0, 0), 1.32, thin('#FFFFFF', 1.25, .2), seg=160); gl.visible_shadow = False
    point((0, 0, .1), 26, '#FFB8E0', .3)
    # the window behind, with a bigger version of the same thing
    fr = mat('fr', color='#FFF6EA', rough=.4, coat=.4)
    for x in (-3.6, 0, 3.6):
        box((x, 3.6, 1.4), (.20, .2, 7), fr, .03)
    for z in (-1.4, 2.6):
        box((0, 3.6, z), (9, .2, .20), fr, .03)
    backdrop('#C84F9E', '#1E1A6E', y=6.5, size=16, center=(.12, .12), radius=.55, seed=4.4)
    ct = mat('ct', color='#2F6E9E', rough=.9, sheen=1)
    for s in (-1, 1):
        H = [tube([(s * (3.9 + k * .28), 3.0, 5, .26), (s * (3.9 + k * .28) + .1 * math.sin(k), 2.95, 1, .24), (s * (4.0 + k * .30), 3.0, -2.2, .27)], m=ct) for k in range(5)]
    cat = mat('bk', color='#E8524F', rough=.6)
    for i, (c, h) in enumerate((('#E8524F', 1.5), ('#2FA89A', 1.7), ('#F2B03F', 1.35), ('#5C5CE8', 1.6))):
        box((-3.35 + i * .30, .9, -1.60 + h / 2), (.27, 1.0, h), mat('bk', color=c, rough=.6), .03)
    lathe([(.001, 0), (.30, 0), (.38, .55), (.36, .58), (.001, .5)], mat('pt', color='#FF8A5A', rough=.5), (3.1, .8, -1.60), seg=60); [tube([(3.1, .8, -1.1, .03), (3.1 + .3 * math.cos(a), .8 + .3 * math.sin(a), -.55, .07), (3.1 + .62 * math.cos(a), .8 + .62 * math.sin(a), -.30 - .1 * (i % 2), .01)], m=mat('lf', color='#3FC87A', rough=.4, sss=.3)) for i, a in enumerate([TAU * k / 9 for k in range(9)])]
    area((-4, -4, 4), (0, 0, 0), 2, 420, '#FFE4C8'); area((4, 2.5, 2.5), (0, 0, 0), 2, 700, '#8F9CFF'); area((-4, 2.5, 1), (0, 0, 0), 2, 500, '#FF8FD0')
    camera((.2, -6.9, .55), (.02, 0, -.12), 48, 3.2, (0, -1.2, 0))


def eyeflowers():
    """The garden is happy to see you."""
    sky([(0, '#FFE9C8'), (.25, '#FFC8D8'), (.55, '#8FD0F8'), (1, '#4F9AE8')], light=1.0, sun=((-.4, .8, .45), '#FFFFFF', 30))
    H = lambda x, y: .5 * fbm(x * .22, y * .22, 4, 3) + .010 * np.clip(y, 0, 30) ** 1.5 - .25
    gm = mat('gr', color='#4FB84F', rough=.9)
    t = terrain(26, 26, 200, H, gm, (0, 9, 0))
    fur(t, 240000, .30, lambda p: lerpcol('#3FA84F', '#C8F07A', np.clip(fbm(p[:, 0] * .8, p[:, 1] * .8, 3, 5) * 1.1, 0, 1)), gravity=.45, wild=.55, clump=.35, root=.006, tip=.001, seed=3, keep=lambda p, m: (np.abs(p[:, 0]) < 1.6 + .62 * (p[:, 1] + 4.5)) & (p[:, 1] < 15), steps=5)
    hz = lambda x, y: float(H(np.array([[x]], float), np.array([[y]], float))[0, 0])
    cam = Vector((0, -6.2, 1.35))
    r = random.Random(9)
    pets = [('#FF5F8A', '#FFB8CC'), ('#FFB01E', '#FFE9A8'), ('#8F6BFF', '#D8C8FF'), ('#FF7A45', '#FFD0B0'), ('#5CC8FF', '#D0F0FF'), ('#FFFFFF', '#FFE0F0')]
    ir = [('#2FB7C9', '#C8FFF4'), ('#8A5A2B', '#FFD27A'), ('#5CA83F', '#E0FF9A'), ('#7A4FE8', '#E0C8FF')]
    ems = [eye_mat(iris=a, iris2=b, pupil=.38, iris_r=.68) for a, b in ir]
    stm = mat('st', color='#4FA84F', rough=.5, sss=.3)
    pos = [(-1.55, .2, 1.65, .46, 0), (1.45, -.3, 1.35, .42, 1), (.05, 1.4, 2.25, .55, 2), (-2.9, 2.0, 2.2, .50, 3), (3.0, 1.9, 2.0, .52, 4)]
    for i in range(44):
        y = r.uniform(2.6, 13); x = r.uniform(-1, 1) * (2.4 + .55 * y)
        pos.append((x, y, r.uniform(1.1, 2.3), r.uniform(.34, .52), r.randrange(6)))
    for i in range(12):
        x = r.uniform(-3.2, 3.2)
        pos.append((x, r.uniform(-1.6, 1.0), r.uniform(.45, .85), r.uniform(.17, .25), r.randrange(6)))
    for i, (x, y, h, R, c) in enumerate(pos):
        z0 = hz(x, y)
        top = Vector((x + r.uniform(-.12, .12), y, z0 + h))
        tube([(x, y, z0 - .05, .035 + R * .05), ((x + top.x) / 2 + r.uniform(-.1, .1), y, z0 + h * .5, .03 + R * .04), tuple(top) + (.03 + R * .05,)], m=stm, seg=12)
        look = (cam - top).normalized()
        q = look.to_track_quat('-Y', 'Z')
        a, b = pets[c]
        pm = mat('pet', lambda n, a=a, b=b: {'color': n.ramp(n.maprange(n.vmath('LENGTH', n.coord('Object'), out='Value'), 0, 1.0), [(0, b), (.7, a)])}, rough=.5, sss=.4, sscale=.1, sheen=.4)
        k = r.choice([9, 11, 13])
        for j in range(k):
            an = TAU * j / k + r.uniform(-.05, .05)
            for ring_, (sc, off) in enumerate(((1.0, 0), (.80, .5))):
                an2 = an + off * TAU / k
                o = ball((0, 0, 0), 1, pm, seg=20)
                o.rotation_mode = 'QUATERNION'
                o.rotation_quaternion = q @ Quaternion((0, 1, 0), -an2) @ Quaternion((0, 0, 1), rad(-14 - 10 * ring_))
                d = q @ Vector((math.cos(an2), .10 - .10 * ring_, math.sin(an2)))
                o.location = top + d * R * 1.22 * sc
                o.scale = (R * .66 * sc, R * .10, R * .30)
        ey = eye(tuple(top + look * R * .16), R * .80, tuple(look), ems[i % 4], mat('ld', color=b, rough=.5, sss=.3), top=r.choice([52, 60, 40, 66]), bottom=64, tilt=r.uniform(-10, 10))
        for s in (-1, 1):
            if h > 1:
                lf = ball((x + s * .22, y - .02, z0 + h * r.uniform(.3, .5)), 1, stm, (.26, .02, .09), (0, -s * 32, 0), 20)
    # one of them has a hat
    lathe([(.001, .30), (.17, .28), (.20, .04), (.38, 0), (.37, -.02), (.001, -.02)], mat('ht', color='#FFE9A8', rough=.7), (.08, 1.36, hz(.05, 1.4) + 2.25 + .56), rot=(-6, 9, 0), seg=60)
    bt = [mat('bw', color=c, rough=.4, sss=.4, emit=c, estr=.12) for c in ('#5CE1FF', '#FFD23F', '#FF8FD0')]
    for i, (x, y, z) in enumerate(((-.75, -1.2, 2.45), (2.2, .2, 2.75), (.95, -1.8, 1.05), (-2.6, .4, 2.95))):
        for s in (-1, 1):
            ball((x + s * .085, y, z + .03), 1, bt[i % 3], (.10, .015, .075), (0, s * -34, s * 30), 20); ball((x + s * .06, y, z - .06), 1, bt[i % 3], (.06, .012, .05), (0, s * 30, s * 30), 20)
        ball((x, y, z), 1, mat('bb', color='#2A1E3A', rough=.4), (.014, .014, .075), seg=12)
    sun((.45, .5, -.65), 4.0, '#FFF1D8', 2); area((-5, -6, 6), (0, 1, 1), 5, 380, '#FFE4F0')
    camera(tuple(cam), (.05, 3, 1.45), 34, 3.6, (.0, .6, 1.6))


def trophy():
    """The Gravball Cup. It has been dropped upward eleven times."""
    world_color('#1A0E3A', .5)
    gold = mat('gold', lambda n: {'normal': n.bump(n.noise(n.coord('Object'), 5, 6), .04, .02)}, color='#FFC23A', metal=1, rough=.13)
    cup = lathe([(.001, .02), (.16, .04), (.14, .20), (.16, .34), (.34, .50), (.72, .86), (.95, 1.42), (1.02, 1.95), (1.07, 2.02), (1.01, 2.05), (.94, 1.95), (.86, 1.42), (.64, .95), (.001, .62)], gold, seg=160)
    base = [lathe([(.001, -.72), (.74, -.72), (.76, -.66), (.70, -.18), (.60, -.10), (.001, -.10)], mat('mb', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 1.8, 11, .66, 2.6), [(.42, '#1E1240'), (.50, '#6B4FC8'), (.54, '#1E1240')])}, rough=.08, coat=1), seg=128), torus((0, 0, -.08), .30, .11, gold), torus((0, 0, .26), .155, .05, gold)]
    pl = box((0, -.72, -.44), (.80, .06, .26), gold, .02, (-4, 0, 0)); text('BEST GRAVITY', (0, -.76, -.40), .095, mat('en', color='#5A2E08', rough=.5), (86, 0, 0), .003); text('(participant)', (0, -.76, -.51), .07, mat('en', color='#5A2E08', rough=.5), (86, 0, 0), .003)
    for s in (-1, 1):    # tentacle handles
        tube([(s * .60, 0, .82, .10), (s * 1.25, -.05, .72, .10), (s * 1.62, -.08, 1.22, .09), (s * 1.48, -.05, 1.78, .075), (s * 1.12, -.02, 1.88, .06), (s * 1.10, -.10, 1.62, .045), (s * 1.28, -.14, 1.58, .02)], m=gold, seg=28)
        for i in range(8):
            t = i / 7
            ball((s * (1.45 + .12 * math.sin(t * 3.1)), -.14, .82 + t * .92), .032 * (1.3 - .5 * t), gold, seg=14)
    # the ball, floating just above, disagreeing with the cup
    pm = mat('gb', lambda n: (lambda v: {'color': n.mix(n.maprange(v, .02, .05, 0, 1, True), '#1E1240', '#FF6A3C'), 'emit': n.mix(n.maprange(v, .02, .05, 0, 1, True), '#5CF0FF', '#000000'), 'estr': 5.0, 'normal': n.bump(n.maprange(v, 0, .08, 0, 1, True), .6, .05)})(n.sep(n.new('ShaderNodeTexVoronoi', feature='DISTANCE_TO_EDGE').outputs[0]) if False else n.voronoi(n.coord('Object'), 2.6, feature='DISTANCE_TO_EDGE')), rough=.25, coat=.9)
    ball((0, 0, 2.72), .46, pm, seg=96); torus((0, 0, 2.72), .70, .018, glow('#5CF0FF', 6), (18, 10, 0), seg=128)
    r = random.Random(4); cols = ['#FF3D81', '#5CE1FF', '#FFD23F', '#7CF58A', '#B77BFF', '#FF8A3C', '#FFFFFF']
    ms = [mat('cf', color=c, rough=.35, coat=.5, emit=c, estr=.12) for c in cols]
    for i in range(190):
        x, y, z = r.uniform(-3.8, 3.8), r.uniform(-2.4, 3), r.uniform(-.7, 3.9)
        if abs(x) < 1.0 and y < 0 and z < 2.6 and r.random() < .75:
            continue
        s = r.uniform(.05, .10)
        if i % 5:
            box((x, y, z), (s, .006, s * 1.7), ms[r.randrange(7)], 0, (r.uniform(0, 360), r.uniform(0, 360), r.uniform(0, 360)))
        else:
            tube([(x, y, z, .012), (x + .08, y + .05, z - .10, .012), (x - .02, y - .03, z - .20, .012), (x + .08, y, z - .30, .010)], m=ms[r.randrange(7)], seg=6, k=6)
    box((0, 1.5, -.82), (16, 9, .2), mat('fl', color='#2A1660', rough=.10, coat=1), .02)
    for i in range(70):     # the crowd, taking pictures
        ball((r.uniform(-9, 9), r.uniform(7, 10), r.uniform(-.2, 5.5)), r.uniform(.03, .10), glow(r.choice(['#FFFFFF', '#FFE9C8', '#8FD8FF', '#FF9AD0']), r.uniform(3, 12)), seg=10)
    for x, c in ((-4, '#5CC8FF'), (4, '#FF5FB0'), (-1.8, '#B77BFF'), (2.0, '#FFC27A')):
        b_ = cyl((x, 6, 4.5), .05, 11, mat('bm', lambda n, c=c: {'color': '#000000', 'emit': c, 'estr': 1.6, 'alpha': n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1.0, n.facing(.5)), 2.0), n.maprange(n.sep(n.coord('Object'))[2], -5.5, 5.5, .32, .02))}, rough=1, spec=0), (0, -x * 5, 0), r2=.9, bevel=0, cap=False)
    backdrop('#7A2FC8', '#0E0830', y=11, size=16, center=(0, .16), radius=.5, seed=6)
    area((-3.5, -4.5, 4.5), (0, 0, 1.2), 1.8, 620, '#FFF4E0'); area((4, 2, 3), (0, 0, 1.2), 2, 800, '#FF7AC0'); area((-4, 2, 1), (0, 0, 1.2), 2, 800, '#5CC8FF', shine=False); area((3.5, -3.5, .5), (0, 0, 1), 1.5, 200, '#FFC27A'); area((-1.2, -6, 1.4), (0, -.7, -.2), 1.2, 90, '#FFF1D8', shine=False)
    camera((.35, -8.4, 1.35), (.02, 0, 1.30), 47, 3.6, (0, -.6, 1.4))


def laundry():
    """Spin cycle."""
    world_color('#CDE8F0', .45)
    tile = mat('tile', lambda n: (lambda s: {'color': n.mix(n.math('MAXIMUM', n.math('LESS_THAN', n.math('FRACT', n.math('MULTIPLY', s[0], 1.6)), .04), n.math('LESS_THAN', n.math('FRACT', n.math('MULTIPLY', s[2], 1.6)), .04)), '#5FC8C0', '#E8FAF6'), 'normal': n.bump(n.math('MAXIMUM', n.math('LESS_THAN', n.math('FRACT', n.math('MULTIPLY', s[0], 1.6)), .04), n.math('LESS_THAN', n.math('FRACT', n.math('MULTIPLY', s[2], 1.6)), .04)), -.4, .03)})(n.sep(n.coord('Object'))), rough=.12, coat=1)
    box((0, 2.0, 1), (16, .2, 9), tile, 0); box((0, 0, -1.72), (16, 9, .2), checks('#FFFFFF', '#FF8FB0', 1.1, .15), 0)
    wh = mat('wh', color='#FFFFFF', rough=.2, coat=.9)
    box((0, .35, 0), (2.9, 2.2, 3.3), wh, .16, seg=6); box((0, -.76, 1.28), (2.62, .08, .46), mat('pn', color='#2B3F8C', rough=.25, coat=.8), .04)
    kn = [cyl((.78, -.84, 1.28), .16, .10, metal(), (90, 0, 0), bevel=.02), box((.78, -.90, 1.36), (.025, .02, .10), mat('k', color='#E8323F', rough=.4), .004), box((-.62, -.81, 1.28), (.78, .03, .24), glow('#0A1E3A', .6), .02), text('∞:∞∞' if False else '00:∞', (-.62, -.835, 1.28), .20, glow('#5CFFD0', 5), (90, 0, 0), .003)] + [ball((.08 + i * .17, -.81, 1.28), .05, glow(c, 4), (1, .5, 1), seg=20) for i, c in enumerate(('#FF5F6E', '#FFD23F', '#5CFF9A'))]
    torus((0, -.76, -.18), 1.06, .13, metal('#E8EEF6', .12), (90, 0, 0), seg=160); torus((0, -.80, -.18), .92, .06, mat('rb', color='#1E2140', rough=.5), (90, 0, 0), seg=160)
    drum = mat('drum', lambda n: swirl(n, ('#FFE9C8', '#E85FA8', '#4A2FC8', '#07052A'), .92, 3.6, 1.15))
    d = disk_ob(.92, drum); d.location = (0, -.58, -.18); d.rotation_euler = (rad(90), 0, 0)
    r = random.Random(7); sb = ball((0, 0, -60), 1, glow('#FFFFFF', 12), seg=8)
    for i in range(150):
        a = r.uniform(0, TAU); q = .88 * math.sqrt(r.random())
        copy(sb, (q * math.cos(a), -.62 - r.uniform(0, .1), -.18 + q * math.sin(a)), .004 + .012 * r.random() ** 4)

    def sock(c1, c2, m=None):
        m = m or mat('sock', lambda n: {'color': n.mix(n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', n.sep(n.coord('Object'))[2], 5.5)), .5), c1, c2)}, rough=.95, sheen=.8)
        return fuse([tube([(0, 0, .45, .125), (0, 0, .10, .125), (.02, -.03, -.12, .135), (.16, -.06, -.28, .125), (.36, -.06, -.32, .115)])], m, voxel=.028, smooth=3)
    for (c1, c2), p, ro, s in ((('#FF5F6E', '#FFF1E0'), (-.42, -.78, .22), (0, 150, 20), .70), (('#5CC8FF', '#FFFFFF'), (.46, -.80, -.55), (0, 40, 0), .66), (('#FFD23F', '#8F5CFF'), (-1.85, -1.5, .95), (10, -30, 20), 1.0), (('#7CE08A', '#FFFFFF'), (1.95, -1.3, 1.75), (-10, 34, -10), 1.0), (('#FF8FD0', '#5A2BC8'), (2.15, -1.6, -.65), (0, 80, 0), .95)):
        o = sock(c1, c2); o.location = p; o.rotation_euler = tuple(rad(a) for a in ro); o.scale = (s, s, s)
    planet((.30, -.85, .34), .13, ('#FFB04F', '#E8703F', '#FFE9B8'), 'gas', None, seed=2, ring=dict(rot=(66, 18, 0)), emit=.3, seg=48); planet((-.36, -.84, -.60), .09, ('#5CE8D8', '#2FA0C8', '#E8FFF8'), 'gas', None, seed=4, emit=.3, seg=48)
    gl = ball((0, -.74, -.18), 1, thin('#FFFFFF', .45, .10), (.92, .26, .92), seg=96); gl.visible_shadow = False
    # bubbles, a basket, detergent
    for i in range(34):
        x, z = r.uniform(-3.6, 3.6), r.uniform(-1.2, 2.6)
        bb = ball((x, r.uniform(-2.4, -.9), z), r.uniform(.05, .20), mat('bub', color='#FFFFFF', rough=0, alpha=.18, coat=1, film=460, spec=1), seg=32); bb.visible_shadow = False
    group([box((0, 0, 0), (.62, .34, .92), mat('dt', color='#FF7A45', rough=.35, coat=.5), .05), box((0, -.175, .04), (.50, .02, .50), mat('dl', color='#FFFFFF', rough=.5), .01), text('STARS', (0, -.19, .13), .14, mat('t', color='#2B3F8C', rough=.5), (90, 0, 0), .003), text('OUT!', (0, -.19, -.05), .17, mat('t', color='#E8323F', rough=.5), (90, 0, 0), .003)], (-.75, .1, 2.12), (0, 0, 14))
    wk = mat('wk', color='#5CC8E8', rough=.45, coat=.3); lathe([(.001, 0), (.62, 0), (.80, .74), (.84, .76), (.79, .78), (.74, .72), (.58, .05), (.001, .05)], wk, (-2.45, -.4, -1.62), seg=64)
    fuse([ball((-2.45 + r.uniform(-.4, .4), -.4 + r.uniform(-.3, .3), -.92 + r.uniform(-.05, .14)), r.uniform(.22, .32)) for _ in range(8)], mat('cl', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 1.7, 3), [(.35, '#FF8FB0'), (.5, '#FFF1E0'), (.65, '#8FB8FF')], 'CONSTANT')}, rough=.95, sheen=.8), voxel=.05, smooth=3)
    area((-4, -5, 5), (0, 0, 0), 3, 620, '#FFF6EA'); area((4.5, -3, 3), (0, 0, 0), 2, 260, '#FFC8E0');
    camera((.75, -7.6, .85), (0, 0, .18), 42, 4.5, (0, -.8, 0))


def singularity():
    """A black hole, minding its own business. (Everybody's business, eventually.)"""
    world_space('#141E5A', '#5A1E5A', '#FF9A6A', base='#020208', strength=.7, stars=1.6, seed=14.2, scale=1.3, light=.4, density=.55)
    blackhole((0, 0, 0), 1.42, (15, -10, 0), 1.0, outer=3.3)
    planet((-3.9, -1.9, 1.75), .24, ('#7FC8E8', '#3F8FC8', '#FFFFFF'), 'rock', '#A8E0FF', seed=3.1, sun_dir=(.8, .4, -.3), seg=64)
    r = random.Random(3)
    for i in range(110):    # rubble on its way in
        a = r.uniform(0, TAU); d = r.uniform(3.0, 6.4)
        p = Vector((d * math.cos(a), d * math.sin(a), r.uniform(-.1, .1)))
        p.rotate(Euler((rad(15), rad(-10), 0)))
        boulder(tuple(p), r.uniform(.012, .06), rockmat('#5A3A3A', '#C89A7A'), (1, 1, .8), i, sub=2)
    point((-1.8, -2.2, .4), 90, '#FFB870', .5)
    camera((.1, -9.2, 1.0), (.0, 0, .0), 40)


def giant():
    """A gas giant with a storm three times the size of Earth. It is looking at you."""
    world_space('#0E2A5A', '#3A1E6E', '#C8708A', base='#030510', strength=.8, stars=1.5, seed=8.8, scale=1.2, light=.4)
    planet((1.2, 6, -1.0), 4.4, ('#F2B98A', '#C8603F', '#FFE9CC'), 'gas', '#FFC090', (16, 14, 0), seed=6.4, sun_dir=(-.75, -.6, .35), bands=2.7)
    # the storm: an iris in the clouds
    c = Vector((1.2, 6, -1.0)); d = Vector((-.34, -1, .03)).normalized()
    e = c + d * 4.36
    q = d.to_track_quat('-Y', 'Z')
    def st(n):
        co = n.coord('Object'); x, y, z = n.sep(co)
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', n.math('MULTIPLY', y, y), 2.4)))
        a = n.math('ADD', n.math('ARCTAN2', y, x), n.math('DIVIDE', 2.2, n.math('ADD', r, .3)))
        s = n.noise(n.comb(n.math('MULTIPLY', n.math('COSINE', a), 1.4), n.math('MULTIPLY', n.math('SINE', a), 1.4), n.math('MULTIPLY', r, 5.0)), 2.2, 9, .62)
        t = n.math('ADD', r, n.math('MULTIPLY', n.math('SUBTRACT', s, .5), .22))
        return {'color': n.ramp(t, [(.13, '#12040A'), (.19, '#5A140A'), (.30, '#E8502B'), (.45, '#FFB46A'), (.60, '#C8502B'), (.78, '#FFE0B8')]), 'alpha': n.maprange(t, .66, .92, 1, 0, True)}
    s = disk_ob(1.0, mat('storm', st, rough=.7)); s.rotation_mode = 'QUATERNION'; s.rotation_quaternion = q @ Quaternion((1, 0, 0), rad(90)); s.location = e; s.scale = (1.12, 1.12, 1)
    bpy.context.view_layer.update(); Mw = s.matrix_world.copy(); Mi = Mw.inverted()
    for v in s.data.vertices:
        w_ = Mw @ v.co; v.co = Mi @ (c + (w_ - c).normalized() * 4.418)
    ringdisk((1.2, 6, -1.0), 5.6, 9.4, ('#E8C8A8', '#7A5A6A', '#FFF1E0'), (81, 13, 0), 2.2, .9, seg=360)
    planet((-3.3, 1.5, 1.9), .52, ('#C8D8E8', '#7A8AA8', '#FFFFFF'), 'rock', '#C8E8FF', (0, 40, 0), seed=5.5, sun_dir=(-.7, -.6, .35)); planet((-2.0, .5, -1.75), .20, ('#FFB88A', '#A8603F', '#FFE0C8'), 'rock', None, seed=2.5)
    sun((.75, .55, -.32), 4.4, '#FFF1E0', .5)
    camera((-.6, -8.5, .5), (-.05, 0, .05), 40)


def eclipse():
    """Eclipse party, hill nine."""
    world_space('#1E1450', '#7A2B5A', '#FF9A5A', base='#040310', strength=.75, stars=1.6, seed=4.9, scale=1.1, light=.4)
    def cor(n):
        x, y, z = n.sep(n.coord('Object'))
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
        a = n.math('ARCTAN2', y, x)
        s = n.noise(n.comb(n.math('MULTIPLY', n.math('COSINE', a), 3.4), n.math('MULTIPLY', n.math('SINE', a), 3.4), n.math('MULTIPLY', r, .35)), 1.6, 9, .66, .3)
        k = n.math('POWER', n.maprange(r, .98, 3.4, 1, 0), 4.2)
        k = n.math('MULTIPLY', k, n.maprange(s, .30, .72, .25, 1.9))
        return {'color': '#000000', 'emit': n.ramp(k, [(0, '#FF7A4F'), (.25, '#FFC890'), (.7, '#FFFFFF')]), 'estr': n.math('MULTIPLY', k, 4.5), 'alpha': n.maprange(k, 0, .4, 0, 1, True)}
    c = disk_ob(6.8, mat('cor', cor, rough=1, spec=0), 200, 20); c.scale = (1, 1, 1); c.location = (0, 30.5, 6.4); c.rotation_euler = (rad(78), 0, 0); c.data.transform(Matrix.Scale(.5, 4)); c.scale = (2.0, 2.0, 2.0)
    ball((0, 30, 6.4), 2.02, mat('mn', color='#000000', rough=1, spec=0), seg=128)
    ball((1.42, 28.3, 7.80), .19, glow('#FFFFFF', 60));
    H = lambda x, y: 1.35 * np.exp(-((x + .4) / 4.2) ** 2 - ((y - 4) / 4.0) ** 2) + .9 * fbm(x * .16, y * .16, 5, 4) + 2.2 * np.exp(-((x - 12) / 7) ** 2 - ((y - 16) / 6) ** 2) + 1.8 * np.exp(-((x + 13) / 6) ** 2 - ((y - 18) / 6) ** 2) - 1.4
    t = terrain(50, 34, 330, H, mat('hl', color='#1E1A40', rough=1, sheen=.6, sheent=lin('#FF9A7A')), (0, 12, 0))
    fur(t, 90000, .16, lambda p: lerpcol('#1E1E4A', '#5A3F7A', np.random.default_rng(1).random(len(p))), gravity=.3, wild=.5, clump=.4, root=.006, tip=.001, keep=lambda p, m: (np.abs(p[:, 0]) < 7) & (p[:, 1] < 8), steps=4)
    hz = lambda x, y: float(H(np.array([[x]], float), np.array([[y]], float))[0, 0])
    for mod, nm, x, y, s, rz in ((cast_a, 'gorb', -1.35, 3.4, .40, 168), (players, 'p_noodle', -.45, 3.6, .42, 190), (players, 'p_moss', .42, 3.5, .36, 178), (players, 'p_blip', 1.12, 3.3, .33, 200), (cast_c, 'zaz', 2.0, 3.6, .40, 172)):
        person(mod, nm, (x, y, hz(x, y) + 1.38 * s), rz, s)
    # glasses for the show on a string, a telescope
    tl = [tube([(-2.9, 3.4, hz(-2.9, 3.4) + .95, .07), (-2.6, 3.9, hz(-2.9, 3.4) + 1.35, .10)], m=metal('#FFC54A', .2))] + [tube([(-2.78, 3.6, hz(-2.9, 3.4) + 1.05, .02), (-2.78 + .35 * math.cos(a), 3.6 + .35 * math.sin(a), hz(-2.9, 3.4) - .05, .02)], m=wood()) for a in (0, 2.1, 4.2)]
    for i in range(9):
        lx = -4.4 + i * 1.1
        ball((lx, 2.6, 1.55 + .30 * math.cos(i * 1.57) - .0), .075, glow(['#FF7A5A', '#FFD27A', '#5CE1FF', '#FF8FD0'][i % 4], 6), seg=16)
    tube([(-4.4 + i * 1.1, 2.6, 1.64 + .30 * math.cos(i * 1.57), .008) for i in range(9)], m=mat('w', color='#0A0818'))
    dust(70, ((-4, 4), (0, 6), (-.4, 2.0)), '#FFE08A', .012, 9, 5)
    sun((-.02, -.92, -.18), 1.5, '#FFB08A', 3); area((0, 8, 5), (0, 3, .6), 4, 1500, '#FFB890'); area((-4, -5, 4), (0, 3, .4), 3, 520, '#9FA8FF', shine=False); area((3.4, -2.5, 2.2), (0, 3.4, .6), 2, 210, '#FFC8A0', shine=False)
    camera((.1, -5.4, .75), (.0, 10, 2.45), 33)
