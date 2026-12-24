# The space cast, part three.
from amlib import *

LOOK = {
    'sputter': (0.10, 0.02, 62, '#5A6BE8', '#0E1240', '#FFB35A', '#7FE8FF', '#FFF1DE', 0.05),
    'weather': (0.15, 0.05, 72, '#8FE8F5', '#1E6EB8', '#FFE27A', '#A8F4FF', '#FFFFFF', 0.0),
    'thad':    (0.10, 0.10, 70, '#E8E4DC', '#8A8FA8', '#FFFFFF', '#7FE8FF', '#FFF6EE', 0.0),
    'zaz':     (0.10, 0.05, 68, '#FFC27A', '#E8546A', '#FFE9A8', '#8FF4FF', '#FFF6E8', 0.0),
    'gill':    (0.10, 0.12, 70, '#3F7BE8', '#0B1C5A', '#FF8A5A', '#7FE8FF', '#FFF6E8', 0.0),
    'fenn':    (0.05, 0.22, 66, '#C9B2FF', '#6A3FD0', '#FFE27A', '#FF8FD8', '#FFF6EE', 0.0),
    'gleeb':   (0.05, 0.10, 66, '#FF5F5F', '#A8123F', '#FFE27A', '#7FF0FF', '#FFF6E8', 0.0),
    'wta':     (0.20, 0.02, 68, '#3A2B8C', '#0A0628', '#FFB35A', '#4FF0E0', '#FFF1DE', 0.05),
    'remote':  (0.00, 0.00, 62, '#4A1A7A', '#07030F', '#FF3D81', '#5CE1FF', '#E8E4FF', 0.05),
}


def text(s, loc, size=.3, m=None, rot=(90, 0, 0), extrude=.02, align='CENTER', bevel=.004):
    cu = bpy.data.curves.new('t', 'FONT')
    cu.body = s; cu.size = size; cu.extrude = extrude; cu.bevel_depth = bevel; cu.align_x = align; cu.align_y = 'CENTER'
    ob = link(bpy.data.objects.new('t', cu))
    if m:
        cu.materials.append(m)
    ob.location = loc
    ob.rotation_euler = tuple(rad(a) for a in rot)
    return ob


def plate(pts, th, m, loc=(0, 0, 0), rot=(0, 0, 0), bevel=.01):
    """A flat shape cut from a sheet, facing the camera."""
    ob = mesh_ob('plate', [(x, 0, z) for x, z in pts], [tuple(range(len(pts)))], m, False)
    sd = ob.modifiers.new('s', 'SOLIDIFY'); sd.thickness = th; sd.offset = 0
    if bevel:
        b = ob.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 2
    ob.location = loc
    ob.rotation_euler = tuple(rad(a) for a in rot)
    return ob


def foil(color='#F6B62E'):
    def b(n):
        co = n.coord('Object')
        v = n.voronoi(n.vmath('ADD', co, n.vmath('MULTIPLY', n.noise(co, 4, 3, out=1), (.25, .25, .25))), 9, out='Color')
        h = n.noise(co, 7, 5, .7, 1.2)
        return {'normal': n.bump(n.math('ADD', n.sep(v)[0], h), .55, .05)}
    return mat('foil', b, color=color, metal=1, rough=.22)


def cells(n):
    co = n.coord('Object')
    x, y, z = n.sep(co)
    fx = n.math('FRACT', n.math('MULTIPLY', x, 6.0)); fz = n.math('FRACT', n.math('MULTIPLY', z, 6.0))
    gx = n.math('ADD', n.math('LESS_THAN', fx, .06), n.math('GREATER_THAN', fx, .94)); gz = n.math('ADD', n.math('LESS_THAN', fz, .06), n.math('GREATER_THAN', fz, .94))
    g = n.math('MAXIMUM', gx, gz)
    cell = n.sep(n.new('ShaderNodeTexWhiteNoise').outputs[1])[0]
    return {'color': n.mix(g, '#14308C', '#C9D8F0'), 'emit': '#1E3FC0', 'estr': .12}


def sputter():
    """Little Sputter: a satellite nobody remembered to switch off. Writes poems. Built in 1974, taped in 1981."""
    root = empty()
    gold = foil()
    steel = mat('steel', color='#D5DEE8', metal=1, rough=.28)
    body = box((0, 0, -.05), (1.20, 1.0, 1.18), gold, .16, seg=5)
    ring = cyl((0, -.50, .06), .43, .20, mat('rg', color='#2B3350', metal=.6, rough=.3, coat=.4), (90, 0, 0), bevel=.05)
    ring2 = torus((0, -.60, .06), .40, .045, steel, (90, 0, 0), seg=72)
    e = eye((0, -.50, .06), .345, (.10, -1, .22), eye_mat(iris='#3FA8FF', iris2='#C8F4FF', pupil=.42, iris_r=.72), mat('lid', color='#E8A02B', metal=.9, rough=.35), top=44, bottom=72, tilt=-6, thick=.08)
    lens = ball((0, -.62, .06), .37, thin('#FFFFFF', .8, .3), (1, .35, 1)); lens.visible_shadow = False
    sm = tube([(-.13, -.515, -.46, .012), (0, -.52, -.50, .02), (.13, -.515, -.46, .012)], m=mat('sm', color='#4A2A0A', rough=.5))
    pm = mat('panel', cells, rough=.10, coat=1, coatr=.03)
    fr = mat('fr', color='#E6ECF4', metal=.8, rough=.3)
    parts = []
    for s in (-1, 1):
        ty = 10 if s < 0 else -14
        a = empty((s * .62, 0, .02)); a.rotation_euler = (rad(-14), rad(ty), rad(s * -14))
        ps = [tube([(0, 0, 0, .05), (s * .25, 0, 0, .05)], m=steel), box((s * .92, 0, 0), (1.28, .05, .74), pm, .008), box((s * .92, .02, 0), (1.36, .05, .82), fr, .02)]
        for p_ in ps:
            p_.parent = a
        parts += ps + [a]
        a.parent = root
    tape = [box((-1.28, -.10, .13), (.46, .02, .13), mat('tape', color='#C9CFD8', rough=.45, metal=.3), .006, (-14, 38, 14)), box((.36, -.512, -.30), (.34, .012, .12), mat('tape', color='#C9CFD8', rough=.45, metal=.3), .004, (0, -24, 0))]
    mast = tube([(0, .05, .5, .04), (.05, .02, .82, .035)], m=steel)
    dish = lathe([(.001, 0), (.18, .02), (.34, .09), (.47, .22), (.485, .225), (.35, .06), (.18, -.02), (.001, -.03)], mat('dish', color='#F4F6FA', rough=.3, coat=.5), (.06, .0, .88), rot=(38, 14, 0))
    horn = [tube([(.06, 0, .88, .014), (.13, -.24, 1.20, .014)], m=steel), ball((.14, -.27, 1.24), .05, mat('hr', color='#E8323F', rough=.3, coat=.5))]
    ant = [tube([(-.42, .1, .5, .016), (-.62, .1, 1.05, .010)], m=steel), ball((-.62, .1, 1.09), .055, glow('#FF4A4A', 9))]
    sc = mat('scarf', lambda n: {'color': n.mix(n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', n.sep(n.coord('Object'))[0], 5.0)), .5), '#E8323F', '#FFF1E0')}, rough=.95, sheen=.8)
    sca = [torus((0, 0, -.74), .62, .12, sc, (4, 0, 0), scale=(1.03, .88, 1)), tube([(-.30, -.52, -.76, .11), (-.44, -.70, -.95, .12), (-.62, -.72, -1.28, .13)], m=sc)]
    ft = lathe([(.10, -.62), (.16, -.80), (.30, -1.0), (.28, -1.01), (.10, -.84)], mat('noz', color='#3A4058', metal=1, rough=.35), (.0, .05, -.1))
    pf = [ball((.02, .05, -1.25), .10, glow('#8FE8FF', 2.5), (1, 1, 1.8))]
    alls = [body, ring, ring2, lens, sm, mast, dish, ft] + e + tape + horn + ant + sca + pf
    bpy.context.view_layer.update()
    for o in alls:
        o.parent = root
    root.rotation_euler = (rad(4), rad(-7), rad(10))
    return dict(body=body, root=root, all=[root] + alls + parts)


def weather():
    """Cosmic Weather Bot: a small robot who keeps the weather in a jar on their head."""
    sh = mat('shell', color='#FFFFFF', rough=.22, coat=.9)
    teal = mat('teal', color='#18B8C8', rough=.28, coat=.8)
    head = box((0, 0, -.42), (1.70, 1.25, 1.06), sh, .34, seg=8)
    scr = box((0, -.50, -.42), (1.34, .34, .72), mat('scr', color='#050B1E', rough=.05, coat=1), .15, seg=6)
    g = glow('#5CF4FF', 5)
    ey = [tube([(s * .33 - .14, -.685, -.40, .034), (s * .33, -.69, -.25, .034), (s * .33 + .14, -.685, -.40, .034)], m=g) for s in (-1, 1)]
    mo = tube([(-.11, -.69, -.55, .024), (0, -.69, -.605, .028), (.11, -.69, -.55, .024)], m=g)
    ck = [ball((s * .53, -.675, -.55), 1, glow('#FF7AA8', 2.2), (.07, .015, .04)) for s in (-1, 1)]
    ring = torus((0, 0, .12), .72, .10, teal, seg=96, scale=(1, 1, .8))
    dome = lathe([(.70, .12), (.76, .32), (.76, .58), (.66, .86), (.46, 1.06), (.22, 1.16), (.001, 1.19)], thin('#FFFFFF', 1.0, .25), seg=128)
    sd = dome.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .02
    cm = mat('cloud', color='#F4F8FF', rough=1, sss=.8, sscale=.25, emit='#C8D8FF', estr=.32)
    cl = fuse([ball((-.26, 0, .66), .22), ball((.02, -.04, .76), .27), ball((.29, 0, .66), .21), ball((0, .1, .62), .24), ball((-.08, -.10, .60), .20), ball((.14, -.10, .59), .18)], cm, voxel=.02, smooth=4)
    bolt = plate([(-.04, .20), (.09, .20), (.03, .06), (.12, .06), (-.07, -.24), (-.01, -.02), (-.10, -.02)], .03, glow('#FFE34A', 9), (.03, -.20, .38), bevel=.004)
    rg = random.Random(2)
    rain = [ball((rg.uniform(-.45, .45), rg.uniform(-.35, .25), rg.uniform(.16, .44)), .018, mat('rn', color='#5FC8FF', rough=0, emit='#5FC8FF', estr=.8), (.7, .7, 2.4), seg=12) for _ in range(34)]
    pl = [point((0, -.1, .45), 9, '#B8C8FF', .15)]
    ears = [cyl((s * .90, 0, -.40), .23, .16, teal, (0, 90, 0), bevel=.05) for s in (-1, 1)]
    van = [tube([(.92, 0, -.25, .03), (1.10, 0, .35, .025), (1.10, 0, .62, .02)], m=mat('st', color='#D5DEE8', metal=1, rough=.25)), ball((1.10, 0, .66), .075, glow('#FF5A5A', 6))]
    cups = [ball((-1.05 + .30 * math.cos(a), .30 * math.sin(a), .52), .10, mat('cu', color='#FF7A45', rough=.3, coat=.5)) for a in (0.3, 2.4, 4.5)] + [tube([(-.92, 0, -.25, .03), (-1.05, 0, .30, .025), (-1.05, 0, .54, .02)], m=mat('st', color='#D5DEE8', metal=1, rough=.25))]
    nk = cyl((0, .05, -1.06), .30, .35, teal, bevel=.04)
    bd = fuse([ball((0, .08, -1.72), .75, scale=(1.15, .85, .72))], sh, voxel=.05, smooth=4)
    bt = ball((0, -.52, -1.50), .10, glow('#FFD23F', 3), (1, .4, 1))
    return dict(body=head, all=[head, scr, mo, ring, dome, cl, bolt, nk, bd, bt] + ey + ck + rain + ears + van + cups, bolt=bolt, cloud=cl)


def _thad(x=0, y=0, s=1.0, v=0):
    root = empty((x, y, 0))
    sk = skin('#8FE0CF', '#5FB8B8', rough=.34, sss=.4, coat=.45, bump=.08)
    head = fuse([ball((0, .02, .50), .74, scale=(1.05, .98, .98)), ball((0, -.06, -.12), .46, scale=(.95, .92, .95)), ball((-.50, .02, .02), .12), ball((.50, .02, .02), .12), cyl((0, .06, -.6), .20, .6, bevel=0), ball((0, -.50, .03), .085, scale=(.9, 1, 1.2))], sk, voxel=.036, smooth=11)
    em = eye_mat(iris='#7A5CFF' if v != 1 else '#FF5A3C', iris2='#D0C0FF' if v != 1 else '#FFD27A', pupil=.34, iris_r=.60)
    lid = skin('#7FD0C0', rough=.34, coat=.45)
    dz = .14 if v == 1 else 0
    ey = eye((-.215, -.44, .20 + dz), .17, (.02, -1, 0), em, lid, top=30, bottom=36, tilt=6) + eye((.215, -.44, .20 - dz), .17, (.02, -1, 0), em, lid, top=30, bottom=36, tilt=-6)
    if v == 2:
        ey += eye((0, -.62, .66), .15, (0, -1, .1), em, lid, top=50, bottom=50)
    gm = mat('gl', color='#15182B', rough=.2, coat=1)
    gl = [torus((-.215, -.66, .19 + dz), .20, .022, gm, (90, 0, 0), seg=56), torus((.215, -.66, .19 - dz), .20, .022, gm, (90, 0, 0), seg=56), tube([(-.03, -.67, .20 + dz * .7, .018), (.03, -.67, .20 - dz * .7, .018)], m=gm, k=4)]
    lp = mat('lp', color='#2E7A78', rough=.35, coat=.5)
    mo = tube([(-.18, -.43, -.21, .012), (-.05, -.50, -.235, .024), (.10, -.49, -.215, .024), (.21, -.42, -.13, .010)] if v != 2 else [(-.18, -.43, -.16, .012), (0, -.50, -.22, .024), (.18, -.43, -.30, .010)], m=lp)
    tn = mat('tn', lambda n: {'normal': n.bump(n.math('SINE', n.math('MULTIPLY', n.sep(n.coord('Object'))[0], 90.0)), .25, .01)}, color='#17181F' if v != 1 else '#8C1E3F', rough=.85, sheen=.9, sheenr=.35)
    tb = fuse([ball((0, .08, -1.36), .86, scale=(1.12, .72, .78)), cyl((0, .06, -.74), .30, .34, bevel=0)], tn, voxel=.04, smooth=6)
    rl = torus((0, .06, -.60), .275, .075, tn, scale=(1, 1, 1.1))
    mic = [tube([(.50, -.12, .0, .016), (.42, -.42, -.18, .014), (.27, -.55, -.27, .014)], m=gm), ball((.25, -.56, -.28), .035, gm)]
    alls = [head, mo, tb, rl] + ey + gl + mic
    bpy.context.view_layer.update()
    for o in alls:
        o.parent = root
    root.scale = (s, s, s)
    return root, alls


def thad():
    """Thaddeus Prime: business advice from a man who hired himself, eleven times."""
    a, A = _thad(0, 0, 1.0, 0)
    b, B = _thad(-1.62, 1.7, .95, 1)
    c, C = _thad(1.62, 1.7, .95, 2)
    d, D = _thad(-.05, 3.1, .9, 0)
    d.location = (.02, 3.0, .55)
    return dict(body=A[0], roots=[a, b, c], all=[a, b, c, d] + A + B + C + D)


def zaz():
    """Zaz from the cabin: four arms, two hot drinks, one calm voice."""
    sk = skin('#B79BFF', '#8A6BF0', rough=.34, sss=.42, coat=.45, spots='#D8C6FF', spot_scale=3.6, bump=.08)
    head = fuse([ball((0, 0, .42), .72, scale=(1.08, .94, .92)), ball((0, -.03, .18), .52, scale=(1.05, .95, .8)), cyl((0, .05, -.30), .20, .5, bevel=0),
                 tube([(-.30, .0, 1.0, .06), (-.42, -.02, 1.28, .05), (-.40, -.06, 1.50, .09)]), tube([(.30, .0, 1.0, .06), (.42, -.02, 1.28, .05), (.40, -.06, 1.50, .09)])], sk, voxel=.036, smooth=9)
    em = eye_mat(iris='#1FA88F', iris2='#9FF5C8', pupil=.42, iris_r=.74)
    lid = skin('#A88AF8', rough=.34, coat=.45)
    ey = eye((-.29, -.50, .42), .235, (-.02, -1, .02), em, lid, top=46, bottom=62, tilt=-4) + eye((.29, -.50, .42), .235, (-.02, -1, .02), em, lid, top=46, bottom=62, tilt=4)
    mo = mouth(head, (0, -.52, .06), .25, .15, .22, teeth=(5, 0, False), smile=.55, tooth_h=.4)
    ck = [ball((s * .52, -.46, .18), 1, mat('ch', color='#FF8FC0', rough=.6, sss=.5), (.12, .05, .07)) for s in (-1, 1)]
    navy = mat('navy', color='#1E2B6E', rough=.6, sheen=.6, coat=.1)
    coral = mat('coral', color='#FF5F5A', rough=.45, sheen=.4, coat=.2)
    gold = mat('gold', color='#FFC54A', metal=1, rough=.2)
    body = fuse([ball((0, .06, -1.15), .80, scale=(1.05, .78, .95))], navy, voxel=.045, smooth=4)
    hat = fuse([cyl((0, 0, 0), .40, .24, bevel=0)], coral, voxel=.025, smooth=4); hat.location = (.12, .02, 1.13); hat.rotation_euler = (rad(-6), rad(13), 0)
    hb = torus((.105, .02, 1.05), .405, .028, gold, (-6, 13, 0))
    wing = [ball((.12 + s * .10, -.40, 1.16), 1, gold, (.10, .02, .035), (0, s * -16, 0)) for s in (-1, 1)] + [ball((.12, -.41, 1.15), .035, gold)]
    scf = [torus((0, .02, -.42), .27, .085, coral, (6, 0, 0)), ball((.16, -.30, -.44), 1, coral, (.16, .06, .09), (0, -24, 0)), ball((.30, -.32, -.58), 1, coral, (.17, .05, .08), (0, 52, 0))]
    arms = [tube([(-.72, .0, -.85, .15), (-1.10, -.25, -.90, .13), (-1.18, -.62, -.62, .12)], m=navy), tube([(.72, .0, -.85, .15), (1.08, -.25, -.82, .13), (1.14, -.62, -.42, .12)], m=navy),
            tube([(-.70, -.05, -1.25, .14), (-.92, -.55, -1.42, .12), (-.52, -.95, -1.22, .11)], m=navy), tube([(.70, -.05, -1.25, .14), (.92, -.55, -1.42, .12), (.52, -.95, -1.22, .11)], m=navy)]
    hands = [ball(p, .15, sk) for p in ((-1.18, -.70, -.50), (1.14, -.70, -.30), (-.42, -1.02, -1.16), (.42, -1.02, -1.16))]
    potm = mat('pot', color='#FFF6EA', rough=.18, coat=1)
    pot = lathe([(.001, -.30), (.25, -.30), (.28, -.24), (.26, .02), (.17, .22), (.19, .27), (.10, .30), (.05, .36), (.001, .38)], potm, (-1.24, -.80, -.10), rot=(0, 14, 0))
    sp = [tube([(-1.44, -.82, -.10, .05), (-1.62, -.84, .02, .035), (-1.70, -.85, .16, .028)], m=potm), tube([(-1.02, -.80, .10, .028), (-.90, -.80, -.04, .028), (-1.02, -.80, -.24, .028)], m=potm)]
    cup = lathe([(.001, 0), (.13, 0), (.20, .30), (.185, .30), (.12, .03), (.001, .03)], mat('cup', color='#FF7A45', rough=.3, coat=.6), (1.16, -.76, -.20), rot=(0, -4, 0))
    cof = ball((1.165, -.76, .04), 1, mat('cof', color='#3A1D10', rough=.1, coat=1), (.175, .175, .012))
    stm = [tube([(1.13 + i * .08, -.76, .12, .008), (1.09 + i * .08, -.76, .28, .02), (1.17 + i * .08, -.76, .44, .016), (1.11 + i * .08, -.76, .62, .003)], m=mat('steam', color='#FFFFFF', rough=1, alpha=.28, emit='#FFFFFF', estr=.4)) for i in range(2)]
    bag = box((0, -1.12, -1.10), (.72, .16, .52), mat('bag', color='#2FC8FF', metal=.75, rough=.25), .05, (4, -5, 0)); bl = ball((0, -1.21, -1.10), 1, mat('lab', color='#FFF3C8', rough=.4), (.22, .03, .16))
    pr = [torus((0, -1.245, -1.10), .07, .028, mat('prz', color='#B5682F', rough=.5), (90, 0, 0), seg=30)]
    return dict(body=head, all=[head, body, hat, hb, pot, cup, cof, bag, bl] + ey + mo + ck + wing + scf + arms + hands + sp + stm + pr)


def goldfish(scale=1.0):
    """The anchor. Returns a root empty with the fish built around the origin, looking along -Y."""
    root = empty()
    fm = mat('fish', lambda n: (lambda co: {'color': n.ramp(n.maprange(n.sep(co)[2], -.32, .34), [(.0, '#FFE9B0'), (.35, '#FF9A2B'), (1, '#FF5A14')]), 'normal': n.bump(n.voronoi(co, 15), .35, .02)})(n.coord('Object')), rough=.2, sss=.4, coat=1)
    body = fuse([ball((0, 0, 0), .34, scale=(.92, 1.05, 1.0)), ball((0, .32, .02), .22, scale=(.7, 1.1, .8)), ball((0, -.30, -.05), .15, scale=(1.05, .8, .7))], fm, voxel=.018, smooth=6)
    finm = mat('fin', color='#FF9A3C', rough=.25, sss=.5, coat=.6, emit='#FF7A1E', estr=.12)
    parts = [body]

    def fin(pts, loc, rot):
        vs = [(0, x, z) for x, z in pts]
        o = mesh_ob('fin', vs, [tuple(range(len(vs)))], finm, False)
        sd = o.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .018
        su = o.modifiers.new('u', 'SUBSURF'); su.levels = su.render_levels = 2
        o.location = loc; o.rotation_euler = tuple(rad(a) for a in rot)
        return o
    tail = [fin([(0, .02), (.25, .22), (.52, .34), (.44, .10), (.56, -.02), (.42, -.10), (.50, -.32), (.24, -.20)], (0, .46, .02), (0, 0, a)) for a in (-16, 16)]
    parts += tail
    parts.append(fin([(-.20, 0), (-.05, .24), (.18, .28), (.12, .12), (.26, 0)], (0, .02, .30), (0, 0, 0)))
    side = [fin([(0, .05), (.22, .12), (.32, -.02), (.18, -.10), (0, -.06)], (s * .29, -.02, -.10), (0, s * 24, s * -58)) for s in (-1, 1)]
    parts += side
    em = eye_mat(iris='#1B1030', iris2='#4A2A7A', pupil=.52, iris_r=.70)
    for s in (-1, 1):
        parts += eye((s * .235, -.205, .13), .135, (s * .32, -1, .05), em, None)
    parts.append(torus((0, -.425, -.07), .055, .026, mat('lipf', color='#FF7A3C', rough=.25, coat=1, sss=.4), (90, 0, 0), seg=32))
    bpy.context.view_layer.update()
    for p in parts:
        p.parent = root
    root.scale = (scale,) * 3
    return root, parts, tail, side


def gill():
    """Gill, anchor of Elsewhere Tonight: a goldfish in a good suit. Remembers nothing. Reports everything."""
    suit = mat('suit', color='#22306E', rough=.65, sheen=.7, coat=.05)
    torso = fuse([ball((0, .1, -1.42), .92, scale=(1.32, .72, .78)), ball((0, .1, -1.0), .42, scale=(1.3, .8, .6))], suit, voxel=.05, smooth=8)
    wh = mat('shirt', color='#FFFFFF', rough=.7, sheen=.3)
    shirt = plate([(-.32, .0), (.32, .0), (.0, -.95)], .06, wh, (0, -.60, -.86), (-14, 0, 0))
    lap = [plate([(s * .10, .10), (s * .50, .02), (s * .52, -.30), (s * .40, -.34), (s * .44, -.42), (s * .02, -1.0)], .05, mat('lap', color='#1A2558', rough=.6, sheen=.7), (0, -.655, -.86), (-14, 0, 0)) for s in (-1, 1)]
    tie = plate([(-.075, 0), (.075, 0), (.055, -.10), (.12, -.62), (0, -.78), (-.12, -.62), (-.055, -.10)], .05, mat('tie', lambda n: {'color': n.mix(n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', n.math('ADD', n.sep(n.coord('Object'))[0], n.sep(n.coord('Object'))[2]), 7.0)), .72), '#E8323F', '#FFE9C8')}, rough=.45, coat=.3), (0, -.70, -.90), (-14, 0, 0))
    base = torus((0, 0, -.62), .38, .07, mat('col', color='#FFFFFF', rough=.5, coat=.2), scale=(1, .95, 1.3))
    prof = [(.001, -.62), (.34, -.62), (.52, -.52), (.78, -.26), (.92, .08), (.92, .38), (.78, .72), (.60, .92), (.62, .99), (.585, 1.0), (.565, .92), (.745, .70), (.885, .37), (.885, .08), (.75, -.24), (.50, -.49), (.34, -.585), (.001, -.585)]
    bowl = lathe(prof, thin('#FFFFFF', 1.1, .25), seg=128)
    wat = lathe([(.001, -.575), (.33, -.575), (.49, -.48), (.74, -.235), (.875, .08), (.875, .36), (.80, .58), (.001, .58)], thin('#C8F0FF', .12, .35, '#6FC8F0'), seg=128)
    root, parts, tail, side = goldfish(1.18)
    root.location = (0, -.02, .10); root.rotation_euler = (rad(4), 0, rad(-16))
    rg = random.Random(1)
    peb = [ball((r * math.cos(a), r * math.sin(a), -.50 + .02 * rg.random() + .16 * r * r), rg.uniform(.045, .075), mat('pb', color=rg.choice(['#FF6FA8', '#5CE1FF', '#FFD23F', '#B79BFF', '#FFFFFF']), rough=.4), (1, 1, .7), seg=14) for r, a in [(rg.uniform(0, .52), rg.uniform(0, TAU)) for _ in range(80)]]
    weed = [tube([(x, y, -.48, .03), (x + .06, y, -.2, .035), (x - .05, y, .08, .03), (x + .04, y, .34, .006)], m=mat('weed', color='#3FC86A', rough=.4, sss=.4)) for x, y in ((-.52, .28), (-.42, .40), (.55, .30))]
    point((-.30, -.55, .50), 24, '#FFF6E8', .12); point((.35, .30, .35), 14, '#8FE8FF', .15)
    # the toupee, floating
    tp = fuse([ball((0, 0, 0), .40, scale=(1.15, .85, .38)), tube([(-.35, -.12, .06, .12), (0, -.30, .16, .15), (.38, -.18, .12, .08)])], mat('tp', lambda n: {'color': n.ramp(n.noise(n.mapping(n.coord('Object'), (3, 3, 14)), 2, 5), [(.3, '#4A2510'), (.7, '#A8622B')])}, rough=.35, coat=.6), voxel=.025, smooth=5)
    tp.location = (.02, 0, .70); tp.rotation_euler = (rad(4), rad(-7), 0)
    bub = [ball((.28 + rg.uniform(-.05, .05), -.45 + rg.uniform(-.05, .05), .05 + .12 * i), .022 + .006 * i, thin('#FFFFFF', 1.2, .4), seg=16) for i in range(4)]
    mk = mat('mk', color='#1B1E33', rough=.4, coat=.4)
    mics = []
    for x, c, t in ((-.52, '#E8323F', 14), (.56, '#2FC8A0', -12)):
        mics += [cyl((x * 1.25, -1.05, -1.42), .05, .70, mk, (18, t, 0), bevel=.01), ball((x * 1.09, -1.18, -1.02), .13, mat('fo', color=c, rough=.95), (1, 1, 1.15)), box((x * 1.13, -1.15, -1.17), (.20, .20, .13), mat('fl', color='#FFFFFF', rough=.4), .02, (18, t, 0))]
    return dict(body=bowl, fish=root, tail=tail, side=side, all=[torso, shirt, tie, base, bowl, wat, root, tp] + lap + parts + peb + weed + bub + mics)


def fenn():
    """Fenn & Also Fenn: two heads, one wardrobe, no agreement."""
    sk = skin('#FFB08A', '#FF7F9E', rough=.33, sss=.45, coat=.5, bump=.07)
    allp = []
    body = fuse([ball((0, .1, -1.45), .85, scale=(1.05, .75, .8)), tube([(-.14, .05, -.9, .20), (-.34, .02, -.45, .13), (-.62, -.02, -.10, .12), (-.66, -.04, .22, .15)]), tube([(.14, .05, -.9, .20), (.34, .02, -.55, .13), (.60, -.02, -.22, .12), (.66, -.04, .02, .15)]),
                 ball((-.66, -.05, .52), .46, scale=(.92, .92, 1.08)), ball((.66, -.05, .32), .46, scale=(.92, .92, 1.08)), ball((-.66, -.48, .46), .06), ball((.66, -.48, .26), .06)], sk, voxel=.034, smooth=9)
    allp.append(body)
    lipm = mat('lips', color='#E81F6A', rough=.15, coat=1)
    for x, z, k in ((-.66, .52, 0), (.66, .32, 1)):
        frm = mat('gf', color='#FFFFFF' if k == 0 else '#16182B', rough=.2, coat=1)
        gl = mat('gl', color='#120A2E' if k == 0 else '#3A0F3F', rough=.03, coat=1, film=420 if k == 0 else 520, spec=.9)
        for s in (-1, 1):
            if k == 0:      # cat-eye
                pts = [(s * .02, .02), (s * .06, .13), (s * .22, .17), (s * .42, .27), (s * .36, .06), (s * .30, -.09), (s * .16, -.13), (s * .05, -.09)]
            else:           # enormous circles
                pts = [(s * .205 + .185 * math.cos(TAU * i / 28), .02 + .185 * math.sin(TAU * i / 28)) for i in range(28)]
            c = (sum(p_[0] for p_ in pts) / len(pts), sum(p_[1] for p_ in pts) / len(pts))
            big = [(c[0] + (a - c[0]) * 1.17, c[1] + (b - c[1]) * 1.20) for a, b in pts]
            allp.append(plate(big, .05, frm, (x, -.50, z + .06), (0, 0, s * 12), .012)); allp.append(plate(pts, .05, gl, (x, -.525, z + .06), (0, 0, s * 12), .012))
        allp.append(tube([(x - .05, -.53, z + .09, .02), (x + .05, -.53, z + .09, .02)], m=frm, k=4))
        t = 6 if k else -5
        allp.append(tube([(x - .11, -.44, z - .22 - t * .003, .010), (x - .04, -.475, z - .205, .030), (x, -.475, z - .215, .026), (x + .04, -.475, z - .205, .030), (x + .11, -.44, z - .22 + t * .003, .010)], m=lipm))
        allp.append(tube([(x - .09, -.445, z - .235, .010), (x, -.47, z - .262, .032), (x + .09, -.445, z - .235, .010)], m=lipm))
    hm1 = mat('h1', lambda n: {'color': n.ramp(n.noise(n.mapping(n.coord('Object'), (6, 6, 1.5)), 2.4, 5), [(.3, '#3FD8E8'), (.7, '#C8FFFA')])}, rough=.28, coat=.7)
    bob = fuse([ball((-.66, .05, .70), .52, scale=(1.02, .95, .82)), tube([(-1.08, -.02, .75, .16), (-1.14, -.06, .42, .17), (-1.06, -.16, .16, .08)]), tube([(-.24, -.02, .75, .16), (-.19, -.06, .42, .15), (-.28, -.16, .16, .07)]), tube([(-1.0, -.38, .92, .10), (-.66, -.48, .93, .11), (-.32, -.38, .92, .10)])], hm1, voxel=.028, smooth=6)
    hm2 = mat('h2', lambda n: {'color': n.ramp(n.noise(n.mapping(n.coord('Object'), (6, 6, 1.5)), 2.4, 5), [(.3, '#7A2BE8'), (.7, '#D8A8FF')])}, rough=.28, coat=.7)
    bee = fuse([ball((.66, .06, .60), .47, scale=(1.02, .95, .62)), ball((.67, .06, .90), .42, scale=(1, .95, .75)), ball((.70, .06, 1.18), .34, scale=(1, .95, .75)), ball((.75, .05, 1.42), .24), ball((.82, .04, 1.60), .13)], hm2, voxel=.028, smooth=5)
    allp += [bob, bee, torus((.67, .06, .78), .435, .03, mat('hb', color='#FFD23F', rough=.3, coat=.6), (4, 5, 0))]
    boa = torus((0, .02, -.92), .52, .13, mat('boa', color='#FF2F8E', rough=.8), (12, 0, 0), scale=(1.2, .95, 1.1)); boa2 = tube([(-.42, -.45, -.98, .12), (-.52, -.66, -1.3, .13), (-.46, -.70, -1.7, .12)], m=mat('boa', color='#FF2F8E', rough=.8))
    for i, b in enumerate((boa, boa2)):
        allp.append(b)
        allp.append(fur(b, 26000 if i == 0 else 12000, .26, lambda p: lerpcol('#FF2F8E', '#FF9AD0', np.random.default_rng(3).random(len(p))), gravity=.35, wild=.7, clump=.75, seed=9 + i, root=.004))
    er = [ball((x, -.02, z), .06, mat('er', color='#FFC54A', metal=1, rough=.15), (.7, .7, 1.4)) for x, z in ((.22, .12), (1.10, .12))]
    return dict(body=body, all=allp + er)


def plaid(a='#FFB01E', b='#E8323F', c='#1F7A6A', k=3.2):
    def f(n):
        co = n.coord('Object')
        x, y, z = n.sep(co)
        sx, sz = n.math('FRACT', n.math('MULTIPLY', x, k)), n.math('FRACT', n.math('MULTIPLY', z, k))
        m1 = n.math('MULTIPLY', n.math('LESS_THAN', sx, .42), .55); m2 = n.math('MULTIPLY', n.math('LESS_THAN', sz, .42), .55)
        col = n.mix(m1, a, b); col = n.mix(m2, col, b)
        l1 = n.math('MAXIMUM', n.math('MULTIPLY', n.math('GREATER_THAN', sx, .68), n.math('LESS_THAN', sx, .75)), n.math('MULTIPLY', n.math('GREATER_THAN', sz, .68), n.math('LESS_THAN', sz, .75)))
        return {'color': n.mix(l1, col, c)}
    return mat('plaid', f, rough=.75, sheen=.6)


def gleeb():
    """Gleeb: everything must go. Including, on Thursdays, Gleeb."""
    sk = skin('#C8E83F', '#5FB82B', rough=.32, sss=.4, coat=.6, spots='#8FCC2B', spot_scale=3.0, bump=.10)
    head = fuse([ball((0, 0, .18), .78, scale=(1.18, .92, .92)), ball((0, -.10, -.22), .62, scale=(1.32, .95, .70)), ball((-.38, -.18, .74), .23), ball((0, -.22, .88), .25), ball((.38, -.18, .74), .23), cyl((0, .1, -.75), .30, .5, bevel=0)], sk, voxel=.04, smooth=8)
    em = eye_mat(iris='#FF4F2B', iris2='#FFD23F', pupil=.32, iris_r=.62)
    lid = skin('#A8D82B', rough=.32, coat=.6)
    ey = eye((-.39, -.30, .78), .215, (-.16, -1, .0), em, lid, top=50, bottom=56, tilt=8) + eye((0, -.36, .93), .235, (0, -1, 0), em, lid, top=58, bottom=60) + eye((.39, -.30, .78), .215, (.16, -1, .0), em, lid, top=50, bottom=56, tilt=-8)
    mo = mouth(head, (0, -.70, -.10), .66, .30, .34, teeth=(9, 8, False), smile=.50, tooth_h=.36, tcol='#FFFFFF')
    gt = [ball((.24, -.95, -.02), .055, mat('gt', color='#FFC23A', metal=1, rough=.1))]
    jk = plaid()
    body = fuse([ball((0, .1, -1.45), .95, scale=(1.38, .76, .78)), tube([(.95, .0, -1.2, .24), (1.30, -.40, -1.05, .20), (1.18, -.88, -.62, .17)])], jk, voxel=.045, smooth=6)
    hand = fuse([ball((1.14, -.98, -.46), .17), tube([(1.12, -1.05, -.42, .075), (1.02, -1.30, -.30, .065)]), tube([(1.22, -.95, -.38, .06), (1.30, -.98, -.18, .055)])], sk, voxel=.022, smooth=4)
    wh = mat('sh', color='#FFFFFF', rough=.6)
    shirt = plate([(-.34, .0), (.34, .0), (.0, -.95)], .06, wh, (0, -.66, -.86), (-14, 0, 0))
    tie = plate([(-.10, 0), (.10, 0), (.07, -.13), (.20, -.72), (0, -.92), (-.20, -.72), (-.07, -.13)], .06, mat('tie', lambda n: {'color': n.mix(n.math('LESS_THAN', n.voronoi(n.coord('Object'), 5.5, rand=.2), .26), '#2B5CFF', '#FFE34A')}, rough=.4, coat=.4), (0, -.76, -.88), (-14, 0, 0))
    hat = [cyl((-.05, .10, 1.22), .52, .06, mat('straw', color='#FFE9B0', rough=.6), (4, -9, 0), bevel=.02), cyl((-.025, .10, 1.38), .36, .30, mat('straw', color='#FFE9B0', rough=.6), (4, -9, 0), bevel=.03), cyl((-.035, .10, 1.30), .368, .12, mat('band', color='#E8323F', rough=.5), (4, -9, 0), bevel=.005)]
    tm = mat('tag', color='#FFFFFF', rough=.4, coat=.3)
    tag = [plate([(-.26, .15), (.18, .15), (.30, 0), (.18, -.15), (-.26, -.15)], .03, tm, (.68, -.34, 1.28), (0, 16, -10)), text('-900%', (.655, -.365, 1.285), .155, mat('tx', color='#E8123F', rough=.4), (90, 16, -10), .006), tube([(.40, -.1, 1.36, .008), (.80, -.32, 1.44, .008), (.92, -.34, 1.22, .008)], m=mat('str', color='#FFFFFF', rough=.6))]
    return dict(body=head, all=[head, body, hand, shirt, tie] + ey + mo + gt + hat + tag, hand=hand)


def swirl(n, c=('#FFF6DC', '#FF9A5A', '#D93A8E', '#3A1E8C'), R=1.0, twist=3.0, strength=3.0, w=None):
    """A whirlpool of light on a disk lying in the XY plane."""
    co = n.coord('Object')
    x, y, z = n.sep(co)
    r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
    a = n.math('ADD', n.math('ARCTAN2', y, x), n.math('DIVIDE', twist, n.math('ADD', r, .25)))
    if w is not None:
        a = n.math('ADD', a, w)
    v = n.comb(n.math('MULTIPLY', n.math('COSINE', a), 1.3), n.math('MULTIPLY', n.math('SINE', a), 1.3), n.math('MULTIPLY', r, 2.4 / R))
    s = n.noise(v, 2.0, 8, .62, .4)
    t = n.math('ADD', n.math('DIVIDE', r, R), n.math('MULTIPLY', n.math('SUBTRACT', s, .5), .9))
    col = n.ramp(t, [(.05, c[0]), (.32, c[1]), (.62, c[2]), (1.0, c[3])])
    return {'color': '#000000', 'emit': col, 'estr': n.math('MULTIPLY', n.maprange(s, .3, .7, .35, 1.4), strength)}


def disk_ob(R=1.0, m=None, seg=128, rings=8):
    vs, fs = [(0, 0, 0)], []
    for i in range(1, rings + 1):
        for j in range(seg):
            a = TAU * j / seg
            vs.append((R * i / rings * math.cos(a), R * i / rings * math.sin(a), 0))
    for j in range(seg):
        fs.append((0, 1 + j, 1 + (j + 1) % seg))
    for i in range(rings - 1):
        for j in range(seg):
            a, b = 1 + i * seg + j, 1 + i * seg + (j + 1) % seg
            fs.append((a, a + seg, b + seg, b))
    return mesh_ob('disk', vs, fs, m)


def wta():
    """The Wormhole Transit Authority: a worm, in a hole, in a hat."""
    def seg_(n):
        co = n.coord('Object')
        x, y, z = n.sep(co)
        s = n.math('SINE', n.math('MULTIPLY', z, 21.0))
        return {'color': n.mix(n.maprange(s, -.2, .9, 0, 1, True), '#E8527A', '#FF9AB0'), 'normal': n.bump(s, .5, .05)}
    wm = mat('worm', seg_, rough=.25, sss=.5, coat=.9)
    pts = [(.30, .25, -1.75, .50), (.28, .18, -1.2, .50), (-.10, .05, -.72, .49), (-.12, -.02, -.10, .52), (0, -.06, .42, .56), (0, -.10, .66, .50)]
    body = fuse([tube(pts, seg=40), ball((0, -.10, .52), .58, scale=(1.05, 1, .95))], wm, voxel=.035, smooth=4)
    displace(body, lambda P, M: P + M * (.022 * np.sin(P[:, 2] * 21.0))[:, None])
    em = eye_mat(iris='#3F6BE8', iris2='#A8D0FF', pupil=.36, iris_r=.62)
    lid = skin('#F0708F', rough=.28, coat=.8)
    ey = eye((-.22, -.60, .56), .205, (.04, -1, -.06), em, lid, top=8, bottom=42) + eye((.22, -.60, .56), .205, (.04, -1, -.06), em, lid, top=8, bottom=42)
    mo = tube([(-.17, -.665, .20, .014), (0, -.70, .185, .026), (.17, -.665, .20, .014)], m=mat('lp', color='#8C1F45', rough=.3, coat=.6))
    navy = mat('navy', color='#1B2A6E', rough=.55, sheen=.5, coat=.15); gold = mat('gold', color='#FFC54A', metal=1, rough=.18)
    cap = lathe([(.001, .42), (.40, .42), (.66, .34), (.70, .27), (.58, .16), (.52, .10), (.52, -.10), (.001, -.10)], navy, (0, -.02, .98), rot=(-9, 4, 0))
    band = torus((0, -.02, .97), .525, .045, gold, (-9, 4, 0)); peak = ball((0, -.47, .86), 1, mat('pk', color='#0A0F2B', rough=.08, coat=1), (.44, .30, .045), (-22, 4, 0))
    bdg = [cyl((.02, -.60, 1.16), .15, .05, gold, (68, 4, 0), bevel=.01), text('W', (.025, -.645, 1.175), .20, mat('bw', color='#E8323F', rough=.3), (68, 0, 4), .01)]
    # the hole
    hole = disk_ob(1.45, mat('hole', lambda n: swirl(n, R=1.45, twist=3.4, strength=2.6)))
    hole.location = (.10, .1, -1.38); hole.rotation_euler = (rad(9), 0, 0)
    rim = torus((.10, .1, -1.38), 1.47, .075, mat('rim', color='#FFD9A0', rough=.4, emit='#FFB35A', estr=2.0), (9, 0, 0), seg=128)
    lamps = [ball((.10 + 1.47 * math.cos(a), .1 + 1.45 * math.sin(a), -1.31 + .23 * math.sin(a)), .06, glow('#5CF4FF', 8), seg=16) for a in [TAU * i / 12 for i in range(12)]]
    wh = [cyl((-.30, -.62, -.36), .085, .10, gold, (0, 90, 20), bevel=.02), box((-.24, -.72, -.32), (.09, .16, .07), gold, .02, (0, 0, 24)), tube([(-.55, -.25, -.12, .012), (-.42, -.52, -.24, .012), (-.30, -.60, -.30, .012)], m=mat('cd', color='#FFFFFF', rough=.6))]
    # arms holding a small sign paddle
    arm = tube([(.42, -.10, -.30, .10), (.85, -.35, -.38, .085), (1.0, -.60, -.02, .08)], m=wm); hd = ball((1.0, -.64, .05), .12, wm)
    pd = [cyl((1.0, -.66, .30), .025, .50, mat('hn', color='#FFFFFF', rough=.4)), cyl((1.0, -.66, .72), .30, .05, mat('pd', color='#1FC87A', rough=.35, coat=.5), (90, 0, 0), bevel=.01), torus((1.0, -.66, .72), .30, .03, mat('pr', color='#FFFFFF', rough=.4), (90, 0, 0)), text('GO?', (1.0, -.70, .72), .20, mat('gt', color='#FFFFFF', rough=.4), (90, 0, 0), .008)]
    return dict(body=body, hole=hole, all=[body, mo, cap, band, peak, hole, rim, arm, hd] + ey + bdg + lamps + wh + pd)


def remote():
    """The Remote. Nobody knows who holds it. It has a button for you."""
    root = empty()
    blk = mat('blk', color='#0E0C18', rough=.14, coat=1, coatr=.03, film=360)
    gold = mat('gold', color='#E8B45A', metal=1, rough=.2)
    body = box((0, 0, 0), (1.02, .40, 2.75), blk, .19, seg=8)
    trim = [torus((0, -.215, .88), .315, .022, gold, (90, 0, 0), seg=72)]
    red = mat('red', color='#FF1F3F', rough=.12, trans=.35, ior=1.3, coat=1, emit='#FF1F3F', estr=2.2)
    btn = [ball((0, -.215, .88), 1, red, (.265, .10, .265)), ball((-.07, -.305, .955), 1, glow('#FFFFFF', 5), (.055, .02, .035), (0, 30, 0))]
    cols = ['#5CE1FF', '#FFD23F', '#FF6FB5', '#7CF5A5', '#B79BFF', '#FF9A5A', '#FFFFFF', '#5CE1FF', '#FFD23F', '#FF6FB5', '#7CF5A5', '#B79BFF']
    rg = random.Random(6)
    for i in range(12):
        x, z = (-.28, 0, .28)[i % 3], .32 - (i // 3) * .27
        btn.append(box((x, -.215, z), (.19, .10, .15), mat('b', color=cols[i], rough=.25, coat=.8, emit=cols[i], estr=.55 if i not in (4, 9) else 2.6), .045))
    btn.append(torus((0, -.215, -.98), .22, .062, mat('dp', color='#3A3550', rough=.3, coat=.6), (90, 0, 0), seg=64)); btn.append(ball((0, -.215, -.98), 1, mat('ok', color='#FFFFFF', rough=.3, emit='#FFFFFF', estr=.4), (.10, .05, .10)))
    led = [ball((0, 0, 1.38), 1, glow('#FF3D81', 14), (.12, .10, .06))]
    beam = [cyl((0, 0, 2.05), .04, 1.3, mat('beam', lambda n: {'alpha': n.maprange(n.sep(n.coord('Object'))[2], -.65, .65, .5, 0), 'emit': '#FF5FA2', 'estr': 6.0, 'color': '#000000'}), r2=.42, bevel=0, cap=False)]
    alls = [body] + trim + btn + led + beam
    bpy.context.view_layer.update()
    for o in alls:
        o.parent = root
    root.rotation_euler = (rad(12), rad(24), rad(22))
    # shards of other channels, orbiting
    sh = []
    for i in range(46):
        a = rg.uniform(0, TAU); r = rg.uniform(1.15, 2.2); y = rg.uniform(-.8, 1.6)
        c = rg.choice(cols + ['#FF3D81', '#FF3D81'])
        s = rg.uniform(.03, .11)
        sh.append(box((r * math.cos(a), y, r * math.sin(a)), (s * rg.uniform(1, 2.4), .015, s), glow(c, rg.uniform(1.5, 5)), 0, (rg.uniform(-40, 40), rg.uniform(-10, 10), rg.uniform(-40, 40))))
    return dict(body=body, root=root, btn=btn, shards=sh, all=[root] + alls + sh)
