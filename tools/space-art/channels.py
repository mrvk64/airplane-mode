# Moving television. channels.py -- <out> <w> <h> <samples> <all|0.2,0.6> names...
# Every show returns (frames, update): update(t) puts everything where it belongs at moment t (0..1) of a loop.
import sys, os, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenelib import *
import cast_a, cast_b, cast_c, players, scenes_a, scenes_b
from scenes_b import person, wood, every
from cast_c import plate, text, swirl, disk_ob


# ---------- timing ----------
def sm(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def wave(t, k=1, p=0.0):
    return math.sin(TAU * (k * t + p))


def pulse(t, c, w):
    d = abs((t - c + .5) % 1 - .5) / w
    return sm(1 - d) if d < 1 else 0.0


def key(t, ks, ease=sm):
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if a <= t <= b:
            return x + (y - x) * ease((t - a) / max(1e-6, b - a))
    return ks[-1][1]


class Knob:
    """A number inside a material that can change from frame to frame."""
    def __init__(s, v=0.0):
        s.v, s.nd = v, []

    def __call__(s, n):
        nd = n.new('ShaderNodeValue'); nd.outputs[0].default_value = s.v; s.nd.append(nd)
        return nd.outputs[0]

    def set(s, v):
        for nd in s.nd:
            nd.outputs[0].default_value = v


class Face:
    """Eyes that look around and lids that close, for any character made with eye()."""
    def __init__(s, objs):
        objs = objs['all'] if isinstance(objs, dict) else objs
        A = [o for o in objs if o]
        s.lids = [(o, o.rotation_quaternion.copy(), o['lid'], o['op']) for o in A if 'lid' in o.keys()]
        s.balls = [(o, o.rotation_quaternion.copy()) for o in A if o.type == 'MESH' and len(o.data.materials) and o.data.materials[0] and o.data.materials[0].name.split('.')[0] == 'eye']

    def blink(s, k, eye=None):
        L = s.lids if eye is None else s.lids[eye * 2:eye * 2 + 2]
        for o, q, up, op in L:
            o.rotation_quaternion = q @ Quaternion((1, 0, 0), rad((op + 5) * k) if up > 0 else rad(-op * .35 * k))

    def look(s, yaw=0, pitch=0):
        for o, q in s.balls:
            o.rotation_quaternion = Quaternion((0, 0, 1), rad(yaw)) @ Quaternion((1, 0, 0), rad(-pitch)) @ q


def rays(y, cols=('#FFE27A', '#FFC23A', '#FF7A3C', '#E8402B'), k=13, strength=.95, size=9, r0=1.0):
    K = Knob()

    def f(n):
        x, _, z = n.sep(n.coord('Object'))
        a = n.math('ADD', n.math('ARCTAN2', z, x), K(n))
        s = n.maprange(n.math('SINE', n.math('MULTIPLY', a, float(k))), -.05, .05, 0, 1, True)
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', z, z)))
        return {'color': '#000000', 'emit': n.mix(n.maprange(r, r0, size * .75, 0, 1, True), n.mix(s, cols[0], cols[1]), n.mix(s, cols[2], cols[3])), 'estr': strength}
    b = mesh_ob('rays', [(-size, 0, -size), (size, 0, -size), (size, 0, size), (-size, 0, size)], [(0, 1, 2, 3)], mat('rays', f, rough=1, spec=0), False)
    b.location = (0, y, 0)
    return b, K


def grow(o, x, y=None, z=None):
    """Scale a finished shape relative to the size it was built at."""
    if 's0' not in o.keys():
        o['s0'] = [float(v) for v in o.scale]
    b = o['s0']; k = (x, x if y is None else y, x if z is None else z)
    o.scale = (b[0] * k[0], b[1] * k[1], b[2] * k[2])


def hide(*obs):
    for o in obs:
        o.hide_render = True


def settle():
    """Turn every finished shape into a plain mesh once, and let copies share it: frames then only move things."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get(); seen = {}; todo = []
    for o in bpy.context.scene.objects:
        if o.type == 'MESH' and len(o.modifiers) and 'live' not in o.keys():
            k = (o.data.name_full, tuple(m.type for m in o.modifiers))
            if k not in seen:
                seen[k] = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
            todo.append((o, seen[k]))
    for o, me in todo:
        o.modifiers.clear(); o.data = me
    return len(todo), len(seen)


def pivot(obs, at):
    """Hang finished objects on a hinge at a point."""
    e = empty(at)
    bpy.context.view_layer.update()
    parent([o for o in obs if o and o.parent is None], e)
    return e


# ---------- the shows ----------
def ch_gleeb():
    """Gleeb's Moon Blowout. Every moon must go."""
    world_color('#FFB06A', .35)
    b, K = rays(6, ('#FFF08A', '#FFC23A', '#FF5FA0', '#D92B7A'), 12, .85); b.location.z = .7
    d = person(cast_c, 'gleeb', (0, 0, -.15), 0, .98); g = d['g']; F = Face(d)
    wh = mat('w', color='#FFFFFF', rough=.35, coat=.4); rd = mat('rd', color='#E8123F', rough=.4)
    M = []
    for i, (x, y, z, r, c, k, tag, ts) in enumerate((
            (-1.42, .9, 2.95, .56, ('#FFD9A0', '#F2906A', '#FFF1D8'), 'gas', '$9', .19), (1.42, .7, 2.75, .60, ('#5CE8D8', '#2FA0C8', '#E8FFF8'), 'gas', '2 FOR 3', .115),
            (-.42, 1.7, 3.55, .46, ('#C8B8FF', '#6A4FE8', '#FFFFFF'), 'gas', 'USED', .15), (.70, 2.0, 3.85, .42, ('#FF9AC8', '#E83F8C', '#FFE0F0'), 'gas', 'FREE*', .14),
            (-1.86, .5, 1.25, .42, ('#B8F08A', '#3FA85F', '#F4FFE0'), 'gas', 'NO', .18), (1.92, .3, 1.02, .38, ('#FFE27A', '#E8A02B', '#FFFBE0'), 'gas', 'AS IS', .14))):
        L = 2.4
        o = planet((0, 0, -L), r, c, k, None, seed=1.3 * i + .7, seg=80, rough=.25)
        o += [tube([(0, 0, 0, .010), (0, 0, -L + r * .95, .010)], m=wh)]
        o += [plate([(-.28, .15), (.18, .15), (.30, 0), (.18, -.15), (-.28, -.15)], .025, wh, (r * .55, -r * .95, -L - r * .62), (0, 10, 0)), text(tag, (r * .55 - .03, -r * .95 - .02, -L - r * .62), ts, rd, (90, 10, 0), .004)]
        M.append((group(o, (x, y, z + L)), i))
    S = []
    for x, z, y, t1, c, s in ((-1.31, -.60, .45, 'WOW', '#5CE1FF', .50), (1.36, .16, .55, 'WHY', '#7CF08A', .46)):
        pts = [((s if j % 2 == 0 else s * .74) * math.cos(TAU * j / 28), (s if j % 2 == 0 else s * .74) * math.sin(TAU * j / 28)) for j in range(28)]
        S.append((group([plate(pts, .06, mat('st', color=c, rough=.3, coat=.8), (0, 0, 0)), text(t1, (0, -.05, 0), s * .62, mat('tx', color='#1E1240', rough=.4), (90, 0, 0), .02)], (x, y, z)), s))
    r = random.Random(2); cf = []
    ms = [mat('cf', color=c, rough=.35, coat=.5, emit=c, estr=.15) for c in ('#FF3D81', '#5CE1FF', '#FFD23F', '#7CF58A', '#FFFFFF')]
    for i in range(54):
        cf.append((box((0, 0, 0), (.07, .008, .11), ms[i % 5], 0), r.uniform(-2.6, 2.6), r.uniform(-1.2, 3), r.random(), r.choice((1, 2)), r.choice((-2, -1, 1, 2))))
    area((-3.2, -5, 4.5), (0, 0, .2), 2.4, 760, '#FFF4E4'); area((3.8, 2.5, 3), (0, 0, 0), 2, 1000, '#FFE27A'); area((-4, 2.5, 0), (0, 0, 0), 2, 800, '#5CE1FF'); area((2.5, -5, .5), (0, 0, .6), 2.5, 190, '#FFC8E0')
    camera((0, -10.5, .35), (0, 0, .55), 51)

    def up(t):
        K.set(TAU / 12 * 2 * t)
        q = wave(t, 4)
        g.location.z = -.15 + .07 * abs(wave(t, 2)); g.scale = (.98 * (1 - .016 * q), .98 * (1 - .016 * q), .98 * (1 + .032 * q))
        g.rotation_euler = (0, rad(3.5 * wave(t, 2, .1)), rad(9 * wave(t, 1)))
        F.look(-9 * wave(t, 1), 3 * wave(t, 2))
        for e, c in ((0, .22), (1, .30), (2, .38), (0, .74), (1, .74), (2, .74)):
            pass
        for e, cs in ((0, (.20, .74)), (1, (.29, .74)), (2, (.38, .74))):
            F.blink(max(pulse(t, c, .035) for c in cs), e)
        for h, i in M:
            h.rotation_euler = (rad(4 * wave(t, 1, i * .21)), rad(7 * wave(t, 1, i * .37)), rad(10 * wave(t, 1, i * .11)))
        for (s, sz), k in zip(S, (1, -1)):
            s.rotation_euler = (0, rad(12 * wave(t, 2, .2 * k)), 0); s.scale = (1 + .08 * wave(t, 4, .3 * k),) * 3
        for o, x, y, p, k, sp in cf:
            u = (p + k * t) % 1
            o.location = (x + .25 * wave(t, 1, p), y, 4.6 - 8.2 * u); o.rotation_euler = (TAU * (p + sp * t), TAU * (p * 2 + sp * t), p * 3)
    return 96, up


def ch_soup():
    """Judge Soup. The court will simmer."""
    world_color('#2A160E', .5)
    pw = wood('#4A2210', '#A8622F', .35, .6, (7, 7, .8)); wall = wood('#4A2210', '#A8622F', .7, 0, (7, 7, .8))   # matte: no lamps mirrored in it
    lit = mat('lit', color='#FFD98A', emit='#FFC24A', estr=1.1, rough=.4)   # gold leaf that can be read in the dark
    for i in range(-3, 4):
        box((i * 1.35, 4.0, 1.0), (1.28, .2, 9.4), wall, .06)
    gd = metal('#FFC54A', .18)
    sz = 2.45   # low enough to be seen under the jury's buttons
    torus((0, 3.8, sz), .98, .11, gd, (90, 0, 0), seg=120); disk = disk_ob(.95, mat('sl', color='#1B2A6E', rough=.6)); disk.location = (0, 3.82, sz); disk.rotation_euler = (rad(90), 0, 0)
    for s in (-1, 1):
        group([tube([(0, 0, -.62, .045), (0, 0, .22, .035)], m=gd), ball((0, 0, .42), 1, gd, (.17, .05, .25))], (0, 3.70, sz), (0, s * 42, 0))
    text('SOUP', (0, 3.66, sz + .63), .21, lit, (90, 0, 0), .01); text('COURT', (0, 3.66, sz - .63), .19, lit, (90, 0, 0), .01)
    for s in (-1, 1):
        lathe([(.36, -5), (.36, 3.4), (.44, 3.5), (.50, 3.7), (.001, 3.7)], mat('mb', color='#FFF6EA', rough=.18, coat=.8), (s * 2.35, 3.2, 1.2), seg=64)
    top = -.52
    box((0, .2, top - .10), (4.2, 2.6, .20), wood('#6B2E14', '#C8763A', .22, .9), .05); box((0, -.95, top - 1.6), (3.9, .22, 2.9), pw, .05)
    box((0, -1.10, top - .42), (2.3, .06, .34), gd, .02); text('HON. J. SOUP', (0, -1.14, top - .42), .21, lit, (90, 0, 0), .006)
    d = person(cast_b, 'soup', (0, 0, top + .80), 0, .98); g = d['g']; A = d['all']; hide(*[o for o in A[-3:]])
    eg = d['eggs']; E0 = [o.location.copy() for o in eg]; br = A[10:12]; B0 = [o.location.copy() for o in br]
    wd = wood('#5A2814', '#B5682F', .3, .8)
    head = [cyl((-1.0, 0, 0), .19, .50, wd, bevel=.04), cyl((-1.0, 0, 0), .20, .08, gd, bevel=.01), tube([(-.92, 0, 0, .045), (-.4, 0, 0, .04), (0, 0, 0, .055)], m=wd)]
    gv = pivot(head, (0, 0, 0)); gv.location = (1.98, -.92, top + .30)
    cyl((.98, -.92, top + .04), .30, .08, wd, bevel=.02)
    # the accused is a crouton
    cr = box((0, 0, 0), (.62, .52, .58), mat('cr', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 5, 8, .7), [(.3, '#A85A1E'), (.55, '#E8A850'), (.75, '#FFD998')]), 'normal': n.bump(n.voronoi(n.coord('Object'), 9), .8, .05)}, rough=.8, sss=.2), .10)
    ce = eye((-.13, -.27, .07), .11, (.35, -1, .25), eye_mat(iris='#2B1A3A', iris2='#6A4A8C', pupil=.55, iris_r=.75), mat('cl', color='#D99A48', rough=.7), top=62, bottom=70) + eye((.13, -.27, .07), .11, (.35, -1, .25), eye_mat(iris='#2B1A3A', iris2='#6A4A8C', pupil=.55, iris_r=.75), mat('cl', color='#D99A48', rough=.7), top=62, bottom=70)
    mo = tube([(-.08, -.275, -.13, .012), (0, -.285, -.10, .016), (.08, -.275, -.13, .012)], m=mat('m', color='#3A1408', rough=.5)); sw = [ball((.26, -.24, .20), 1, glass('#C8F0FF', 0, 1.3), (.035, .035, .055)), ball((-.28, -.22, .02), 1, glass('#C8F0FF', 0, 1.3), (.03, .03, .05))]
    CR = Face(ce); cg = group([cr, mo] + ce + sw, (-1.22, -2.0, -.92))
    for x in (-1.72, -1.47, -1.22, -.97, -.72):
        cyl((x, -2.35, -1.55), .045, .8, gd, bevel=.01)
    box((-1.22, -2.35, -1.14), (1.25, .14, .10), wd, .03); box((-1.22, -2.0, -1.28), (1.2, .8, .08), wd, .02)
    st = []
    for i, x in enumerate((-.42, .05, .46)):
        o = tube([(x, .1, .35, .02), (x - .10, .05, .8, .05), (x + .10, .1, 1.25, .045), (x - .06, .05, 1.8, .01)], m=mat('sm', color='#FFFFFF', rough=1, spec=0, alpha=.13, emit='#FFF1E0', estr=.35)); o.parent = g; o.visible_shadow = False; st.append(o)
    area((-3, -5.5, 5), (0, 0, .2), 2.2, 720, '#FFF1DE'); area((3.6, 2.2, 3.5), (0, 0, .3), 1.8, 640, '#FFB45A'); area((-3.8, 1.8, 1.5), (0, 0, .3), 1.6, 380, '#7FB8FF'); area((0, 1, 6), (0, 3.6, 3), 2, 260, '#FFE4B8')
    camera((0, -10.6, 1.35), (0, 0, .62), 49)

    def up(t):
        a = key(t, [(0, 0), (.12, 0), (.24, 52), (.285, 0), (.36, 40), (.40, 0), (.44, 0), (1, 0)], lambda k: k * k)
        gv.rotation_euler = (0, rad(a), 0)
        sh = sum(math.exp(-(t - c) * 26) * math.cos((t - c) * 190) for c in (.285, .40) if t >= c)
        g.location.z = top + .80 + .035 * sh; g.rotation_euler = (rad(1.2 * sh), rad(1.8 * sh + 1.0 * wave(t, 1)), rad(4 * wave(t, 1, .1)))
        lk = key(t, [(0, .2), (.10, .2), (.20, 0), (.44, 0), (.52, -1), (.80, -1), (.92, .2), (1, .2)])
        for i, o in enumerate(eg):
            j = i % 4
            o.location = E0[i] + Vector(((.075 * lk) if j > 1 else 0, (-.02 * abs(lk)) if j > 1 else 0, (.012 * wave(t, 2, i // 4 * .5) + .02 * sh)))
        for i, o in enumerate(br):
            o.location = B0[i] + Vector((0, -.05 * (1 if .18 < t < .85 else 0), -.05 * key(t, [(0, 0), (.14, 0), (.24, 1), (.80, 1), (.92, 0), (1, 0)])))
        tr = key(t, [(0, .2), (.26, .2), (.30, 1), (.8, 1), (.95, .2), (1, .2)])
        cg.location = (-1.22 + .012 * tr * wave(t, 40), -2.0, -.92 + .03 * abs(sh)); cg.rotation_euler = (0, rad(1.5 * tr * wave(t, 33)), rad(14))
        CR.look(12 * wave(t, 1, .2), 6); CR.blink(max(pulse(t, .285, .03), pulse(t, .40, .03), pulse(t, .7, .025)))
        for i, o in enumerate(st):
            o.scale = (1 + .5 * wave(t, 1, i * .33), 1, 1 + .16 * wave(t, 1, i * .2)); o.location.x = .05 * wave(t, 1, i * .41)
    return 96, up


def ch_cooking():
    """Cooking Near a Black Hole. Add salt. The salt has left."""
    world_color('#CDEBF0', .35)
    tile = mat('tile', lambda n: (lambda s: (lambda g: {'color': n.mix(g, '#2FA8A8', '#D8F8F0'), 'normal': n.bump(g, -.4, .03)})(n.math('MAXIMUM', n.math('LESS_THAN', n.math('FRACT', n.math('MULTIPLY', s[0], 1.9)), .045), n.math('LESS_THAN', n.math('FRACT', n.math('MULTIPLY', s[2], 1.9)), .045))))(n.sep(n.coord('Object'))), rough=.12, coat=1)
    box((0, 3.2, 1), (14, .2, 10), tile, 0)
    box((0, .8, -1.42), (9, 3.8, .22), mat('ct', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 1.6, 10, .65, 2.2), [(.42, '#FFF6EE'), (.5, '#D8C8C0'), (.54, '#FFFDF8')])}, rough=.12, coat=1), .05); box((0, -.95, -3.0), (9, .2, 3), mat('cb', color='#FF7A5A', rough=.35, coat=.6), .03)
    [cyl((x, -1.09, -2.1), .07, .06, metal('#FFC54A', .2), (90, 0, 0), bevel=.01) for x in (-1.6, .2, 2.0)]
    sh = wood(); box((-.2, 2.7, 3.35), (5.2, .7, .12), sh, .02)
    for i, (x, c) in enumerate(((-1.9, '#FFB04F'), (-1.25, '#7CE08A'), (-.55, '#FF6FB0'), (.15, '#FFE27A'), (1.75, '#8F7AFF'))):
        cyl((x, 2.6, 3.76), .24, .66, thin('#FFFFFF', 1.1, .25), bevel=.04); cyl((x, 2.6, 3.70), .20, .46, mat('jm', color=c, rough=.5, sss=.4), bevel=.04); cyl((x, 2.6, 4.14), .25, .12, metal('#FFC54A', .25), bevel=.02)
    SP = Knob(); H = Vector((1.02, .55, 1.95))
    bh = blackhole(tuple(H), .50, (18, -14, 0), 1.0, spin=SP)
    hal = disk_ob(1.9, mat('hz', lambda n: {'color': '#000000', 'emit': '#FF9A5A', 'estr': 1.2, 'alpha': n.math('MULTIPLY', n.math('POWER', n.maprange(n.vmath('LENGTH', n.coord('Object'), out='Value'), 0, 1.9, 1, 0, True), 2.2), .5)}, rough=1, spec=0)); hal.rotation_euler = (rad(90), 0, 0); hal.location = tuple(H + Vector((0, 1.1, 0))); hal.visible_shadow = False
    point((H.x, H.y - 1.0, H.z), 90, '#FFB070', .3)
    d = person(players, 'p_octo', (-.98, .35, -.28), 14, .92); g = d['g']; F = Face(d)
    ch = mat('hat', color='#FFFFFF', rough=.7, sheen=.6, sss=.2)
    hat = [cyl((0, .05, 1.26), .46, .34, ch, bevel=.03), fuse([ball((.34 * math.cos(a), .05 + .34 * math.sin(a), 1.62), .30) for a in [TAU * i / 7 for i in range(7)]] + [ball((0, .05, 1.76), .36)], ch, voxel=.04, smooth=4)]
    for o in hat:
        o.parent = g
    for o in d['all'][-3:]:
        o.location.z -= .10; o.location.x -= .30; o.location.y -= .42; o.location.z -= 1.35      # the bow tie belongs under the chin tonight
    # stove and pan, straining at the leash
    box((1.05, .35, -1.27), (1.5, 1.2, .10), mat('sv', color='#1B1E33', rough=.15, coat=1), .03); torus((1.05, .35, -1.20), .40, .035, glow('#FF6A3C', 5), seg=60, rseg=10)
    pn = [lathe([(.001, .02), (.52, .02), (.64, .24), (.67, .25), (.55, -.02), (.001, -.03)], metal('#3A4058', .3), seg=80), tube([(.62, 0, .16, .05), (1.1, 0, .26, .06), (1.5, 0, .30, .055)], m=mat('hd', color='#E8323F', rough=.4, coat=.5)), cyl((0, 0, .05), .50, .05, mat('eg', color='#FFFFFF', rough=.3, coat=.6), bevel=.02), ball((.02, 0, .09), .17, mat('yk', color='#FFB01E', rough=.25, coat=.8), (1, 1, .6))]
    pan = group(pn, (1.05, .35, -1.12), (0, 0, 24))
    # chopping board
    box((-.35, -.72, -1.27), (1.5, .75, .08), wood('#A8622F', '#E8B070', .4), .03)
    group([plate([(-.42, 0), (.10, 0), (.10, .20), (-.40, .16)], .025, metal('#E8F0FA', .12)), box((.32, 0, .10), (.44, .07, .13), mat('kh', color='#1B1E33', rough=.4), .03)], (-1.0, -.95, -1.10), (0, 0, -18))
    text('NO LEANING', (1.05, -1.02, -1.95), .22, mat('nl', color='#FFFFFF', rough=.4), (90, 0, 0), .01)
    # the ingredients, leaving
    kinds = [lambda: cyl((0, 0, 0), .13, .06, mat('ca', color='#FF7A1E', rough=.35, sss=.4, coat=.4), bevel=.015, seg=24), lambda: ball((0, 0, 0), .085, mat('pe', color='#5CC83F', rough=.3, sss=.3, coat=.5), seg=20), lambda: ball((0, 0, 0), .15, mat('to', color='#E8323F', rough=.15, coat=1, sss=.3), (1, 1, .85), seg=28), lambda: torus((0, 0, 0), .12, .028, mat('on', color='#FFE8FF', rough=.2, sss=.5, coat=.6), seg=28, rseg=10), lambda: box((0, 0, 0), (.20, .16, .10), mat('chz', color='#FFD23F', rough=.35, sss=.4), .02)]
    r = random.Random(3); I = [(kinds[i % 5](), r.random(), r.uniform(-.5, .5), r.uniform(-.5, .5), r.choice((-3, -2, 2, 3))) for i in range(34)]
    salt = [(ball((0, 0, 0), .016, mat('sa', color='#FFFFFF', rough=.3, emit='#FFFFFF', estr=.6), seg=8), r.random(), r.uniform(-.7, .7), r.uniform(-.7, .7), 1) for _ in range(70)]
    area((-3.4, -5, 4.5), (0, 0, 0), 2.4, 560, '#FFF6EA'); area((4, -2.5, 2), (0, 0, 0), 2, 260, '#FFC8A0'); area((-3.5, 1.5, 3.4), (0, 0, 0), 1.6, 380, '#8FE0FF')
    camera((0, -10.4, 1.05), (0, 0, .62), 48)
    A0 = Vector((-.35, -.75, -1.15))

    def path(u, dx, dz):
        q = sm(min(1, u / .42)); base = A0.lerp(H + Vector((-1.35, -.1, .1)), q) + Vector((dx * (1 - .5 * q), .3 * dz, .85 * math.sin(math.pi * min(1, u / .42)) * .35 + dz * .5 * q))
        if u <= .42:
            return base, 1.0
        v = min(1.0, (u - .42) / .58); R = 1.35 * (1 - v) ** .75 + .30 * v; ph = math.pi + 7.5 * v ** 1.3
        p = H + Vector((R * math.cos(ph) + dx * (1 - v), -.55 * R * math.sin(ph) - .1, .50 * R * math.sin(ph) + dz * .5 * (1 - v)))
        return base.lerp(p, sm(v * 5)), 1 - .85 * v ** 1.6

    def up(t):
        SP.set(-TAU * t)
        for L in (I, salt):
            for o, p, dx, dz, k in L:
                u = (p + t) % 1
                P, s = path(u, dx, dz)
                s *= sm(u / .05)
                P2, _ = path(min(1, u + .01), dx, dz); D = (P2 - P)
                st = 1 + 2.2 * max(0, (u - .72) / .28) ** 1.5
                o.location = P
                if u > .72:
                    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = D.to_track_quat('Z', 'Y'); grow(o, s * .6, s * .6, s * st)
                else:
                    o.rotation_mode = 'XYZ'; o.rotation_euler = (TAU * k * u, TAU * k * u * .7, p * 6); grow(o, s)
        g.location = (-.98, .35, -.28 + .05 * abs(wave(t, 2))); g.rotation_euler = (0, rad(5 + 4 * wave(t, 1)), rad(16 + 6 * wave(t, 1, .2)))
        F.look(18 + 8 * wave(t, 2), 12 + 6 * wave(t, 3)); F.blink(max(pulse(t, .33, .03), pulse(t, .8, .03)))
        pan.rotation_euler = (rad(2 * wave(t, 6)), rad(-7 - 5 * wave(t, 2)), rad(24)); pan.location.z = -1.12 + .10 + .06 * wave(t, 2)
    return 96, up


def ch_tuesday():
    """Is It Tuesday? One question, around the clock."""
    world_space('#1E3A9E', '#8C2F9E', '#FFB08A', base='#05061A', strength=1.0, stars=1.3, seed=9.3, scale=1.1, light=.5)
    gd = metal('#FFC54A', .16); C = Vector((0, 0, 1.30))
    wd = wood('#4A1E12', '#A8582B', .28, .8, (7, 7, .8))
    box((0, .75, -.35), (2.5, .9, 6.0), wd, .16); box((0, .28, -1.55), (1.75, .12, 2.5), mat('dk', color='#12071A', rough=.4), .06)
    for s in (-1, 1):
        lathe([(.14, -2.9), (.10, -2.6), (.10, .1), (.15, .25), (.001, .25)], gd, (s * 1.12, .22, -.55), seg=40)
    fuse([ball((0, .7, 2.75), 1, scale=(1.35, .5, .75)), ball((-.95, .7, 2.6), .42), ball((.95, .7, 2.6), .42)], wd, voxel=.05, smooth=6); ball((0, .7, 3.62), .24, gd)
    fc = disk_ob(1.55, mat('fc', lambda n: {'color': '#FFF6E0', 'emit': '#FFE9C0', 'estr': .28}, rough=.35, coat=.8)); fc.location = C + Vector((0, .02, 0)); fc.rotation_euler = (rad(90), 0, 0)
    torus(tuple(C), 1.62, .15, gd, (90, 0, 0), seg=160)
    ink = mat('ink', color='#1B1440', rough=.4); red = mat('rd', color='#E8203F', rough=.3, coat=.6)
    for i in range(12):
        a = TAU * i / 12
        text('TUE', (C.x + 1.18 * math.sin(a), -.03, C.z + 1.18 * math.cos(a)), .27, red if i == 0 else ink, (90, 0, 0), .012)
    for i in range(60):
        a = TAU * i / 60; ball((C.x + 1.44 * math.sin(a), -.02, C.z + 1.44 * math.cos(a)), .022 if i % 5 else .038, ink, seg=10)
    text('?', (C.x, -.03, C.z - .52), .42, red, (90, 0, 0), .012)

    def hand(pts, m, y):
        o = plate(pts, .05, m, (0, 0, 0)); g = group([o], (C.x, y, C.z)); return g
    mh = hand([(-.05, -.25), (.05, -.25), (.035, .82), (.11, .84), (0, 1.12), (-.11, .84), (-.035, .82)], ink, -.12); hh = hand([(-.07, -.18), (.07, -.18), (.05, .46), (.15, .48), (0, .78), (-.15, .48), (-.05, .46)], red, -.19)
    ball((C.x, -.22, C.z), .10, gd)
    pr = [tube([(0, 0, 0, .025), (0, 0, -1.55, .025)], m=gd)] + [cyl((0, 0, -1.75), .40, .09, gd, (90, 0, 0), bevel=.03)] + planet((0, -.10, -1.75), .27, ('#5CE8D8', '#2FA0C8', '#E8FFF8'), 'gas', None, seed=4, emit=.35, seg=64)
    pen = group(pr, (0, .05, -.62))
    pg = []; r = random.Random(5); wh = mat('pp', color='#FFFFFF', rough=.7, sss=.2)
    for i, w in enumerate(('TUE', 'MON', 'TUE', 'WED?', 'TUE', 'THU', 'NOT', 'TUE', 'FRI', 'SAT', 'TUE', 'SUN', '32', 'TUE', 'MON', 'NO', 'TUE', 'WED')):
        o = [box((0, 0, 0), (.62, .015, .74), wh, .01), box((0, -.006, .28), (.62, .018, .18), red, .005), text(w, (0, -.018, -.08), .26 if len(w) < 4 else .20, ink, (90, 0, 0), .003)]
        pg.append((group(o), i / 18 + r.uniform(-.015, .015), TAU * (i * .381966), r.choice((-1, 1))))
    area((-3.4, -5.5, 4.5), (0, 0, .6), 2.2, 640, '#FFF1DE'); area((3.6, 2.5, 3), (0, 0, .5), 2, 900, '#FF7AB0'); area((-3.8, 2.5, 1), (0, 0, .5), 2, 800, '#5CC8FF')
    camera((0, -11.2, .8), (0, 0, .55), 50)

    def up(t):
        mh.rotation_euler = (0, TAU * 2 * t, 0); hh.rotation_euler = (0, -TAU * t, 0)
        pen.rotation_euler = (0, rad(15 * wave(t, 2)), 0)
        for g, p, a, k in pg:
            u = (p + t) % 1
            R = .8 + 3.4 * u ** .8; b = a + 1.6 * u
            g.location = (R * math.cos(b) * .86, 5.5 - 12.0 * u, 1.0 + R * math.sin(b)); s = sm(u / .10) * (1 - sm((u - .93) / .07)); g.scale = (s, s, s)
            g.rotation_euler = (TAU * k * u * .5 + .4, TAU * k * u * .5, .7 * math.sin(a + 5 * u))
    return 96, up


def ch_house():
    """House Hunts You. Three bedrooms, two legs."""
    sky([(0, '#3A4FB8'), (.12, '#2B2F8C'), (.4, '#141650'), (1, '#05061E')], stars=1.4, strength=1.0, light=1.0)
    planet((-6.0, 34, 13.5), 4.3, ('#FFE9B8', '#E8B86A', '#FFFBE8'), 'gas', '#FFE0A0', (20, 10, 0), seed=3.2, emit=.75, sun_dir=(0, -1, 0))
    gz = -1.55; PER = 3.6
    tm = mat('gr', color='#1E3A3E', rough=1, sheen=.5, sheent=lin('#7AB0C8'))
    H = lambda x, y: .22 * fbm(x * .35, y * .35, 4, 3) + .05 * (y - 2) * (y > 2) * .8
    gd = terrain(40, 36, 240, H, tm, (0, 3, gz - .12))
    # things that pass by, repeating every PER
    P = []; r = random.Random(6)
    def rep(make, x, y, z, s=1.0, rz=0):
        o = make()
        for k in range(-3, 4):
            c = o if k == -3 else group([copy(q) for q in o.children], (0, 0, 0))
            c.location = (x + k * PER, y, z); c.rotation_euler = (0, 0, rad(rz)); c.scale = (s, s, s); P.append((c, x + k * PER))
    wf = mat('wf', color='#DDE6FF', rough=.6)
    rep(lambda: group([box((0, 0, .35), (.12, .05, .8), wf, .02), box((.45, .03, .25), (.92, .03, .09), wf, .01), box((.45, .03, .52), (.92, .03, .09), wf, .01)]), 0, 1.6, gz); rep(lambda: group([box((0, 0, .35), (.12, .05, .8), wf, .02), box((.45, .03, .25), (.92, .03, .09), wf, .01), box((.45, .03, .52), (.92, .03, .09), wf, .01)]), .9, 1.6, gz)
    rep(lambda: group([box((0, 0, .35), (.12, .05, .8), wf, .02), box((.45, .03, .25), (.92, .03, .09), wf, .01), box((.45, .03, .52), (.92, .03, .09), wf, .01)]), 1.8, 1.6, gz); rep(lambda: group([box((0, 0, .35), (.12, .05, .8), wf, .02), box((.45, .03, .25), (.92, .03, .09), wf, .01), box((.45, .03, .52), (.92, .03, .09), wf, .01)]), 2.7, 1.6, gz)
    rep(lambda: group(list(puff_tree((0, 0, 0), 1.6, .9, '#2F6E6A', '#6AC8B0', '#3A2A3E', 3).children)), 1.2, 4.2, gz + .1, 1.35); rep(lambda: group(list(puff_tree((0, 0, 0), 1.4, .8, '#3A4F8C', '#8FB0FF', '#2A2A3E', 5).children)), 3.0, 5.2, gz + .15, 1.5)
    rep(lambda: group([cyl((0, 0, .32), .04, .7, wood()), box((0, 0, .74), (.24, .40, .24), mat('mb', color='#E8323F', rough=.3, coat=.7), .08), box((.13, -.08, .92), (.03, .03, .22), mat('fl', color='#FFD23F', rough=.4), .005)]), 2.1, .75, gz, 1.0, 20)
    gm = mat('tuft', color='#3F8C7A', rough=.8, sss=.3)
    for i in range(9):
        rep(lambda: group([crystal((r.uniform(-.12, .12), r.uniform(-.1, .1), 0), r.uniform(.16, .34), .025, gm, (r.uniform(-24, 24), r.uniform(-24, 24), 0), 4) for _ in range(7)]), r.uniform(0, PER), r.choice((-1.4, -1.0, .1, .9, 1.2, 2.2)), gz - .02, r.uniform(.8, 1.3))
    # the house
    wl = mat('wl', lambda n: {'color': '#FFD9C0', 'normal': n.bump(n.math('SINE', n.math('MULTIPLY', n.sep(n.coord('Object'))[2], 46.0)), .35, .03)}, rough=.6)
    rf = mat('rf', lambda n: (lambda s: {'color': n.ramp(n.noise(n.coord('Object'), 5, 4), [(.35, '#C8323F'), (.65, '#FF6F5F')]), 'normal': n.bump(n.math('MULTIPLY', n.math('ABSOLUTE', n.math('SINE', n.math('MULTIPLY', s[2], 24.0))), n.math('ABSOLUTE', n.math('SINE', n.math('MULTIPLY', s[0], 20.0)))), .6, .05)})(n.sep(n.coord('Object'))), rough=.6, coat=.2)
    wt = mat('wt', color='#FFFFFF', rough=.35, coat=.5)
    parts = [box((0, 0, .72), (1.75, 1.35, 1.44), wl, .04)]
    vs = [(-1.08, -.86, 1.38), (1.08, -.86, 1.38), (1.08, .86, 1.38), (-1.08, .86, 1.38), (-1.08, 0, 2.28), (1.08, 0, 2.28)]
    # gable faces the viewer: ridge runs front to back
    vs = [(-1.08, -.88, 1.36), (-1.08, .88, 1.36), (1.08, -.88, 1.36), (1.08, .88, 1.36), (0, -.88, 2.36), (0, .88, 2.36)]
    ro = mesh_ob('roof', vs, [(0, 1, 5, 4), (4, 5, 3, 2)], rf, False); sd = ro.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .13; bv = ro.modifiers.new('b', 'BEVEL'); bv.width = .03
    ga = mesh_ob('gable', [(-.875, 0, 1.40), (.875, 0, 1.40), (0, 0, 2.22)], [(0, 1, 2)], wl, False); ga.location = (0, -.66, 0); sg = ga.modifiers.new('s', 'SOLIDIFY'); sg.thickness = .06
    parts += [ro, ga, box((.55, .25, 2.2), (.28, .28, .75), mat('cy', color='#B85A4A', rough=.8), .03)]
    # eyes: two round windows
    ew = eye_mat(iris='#FF9A1E', iris2='#FFE27A', pupil=.30, iris_r=.60, white='#FFF1C8', glow_s=1.6)
    ey = eye((-.42, -.56, 1.02), .27, (0, -1, 0), ew, None) + eye((.42, -.56, 1.02), .27, (0, -1, 0), ew, None)
    lids = []
    for s in (-1, 1):
        parts += [torus((s * .42, -.70, 1.02), .29, .05, wt, (90, 0, 0), seg=48)]
        lids.append(box((s * .42, -.76, 1.33), (.74, .10, .13), mat('br', color='#7A2B1E', rough=.5), .03, (0, s * 20, 0)))
    parts += lids
    # the mouth is the front door
    parts += [box((0, -.665, .36), (.98, .06, .60), mat('dk', color='#2A0610', rough=.8), .10)] + [torus((0, -.70, .36), .0001, .0001, wt)]
    parts += [box((-.40 + .2 * i, -.71, .585), (.17, .06, .15), wt, .03) for i in range(5)] + [box((-.32 + .16 * i + .0, -.71, .125), (.13, .06, .13), wt, .03) for i in range(5)]
    tg = tube([(0, -.62, .20, .17), (0, -.92, .14, .17), (0, -1.10, -.12, .16), (.03, -1.12, -.42, .13)], m=mat('tg', color='#FF5F7A', rough=.35, coat=.7, sss=.4)); tg.scale = (1.25, 1, 1); parts.append(tg)
    sg = [box((0, 0, 0), (.66, .04, .34), wt, .02), text('FOR SALE', (0, -.03, .03), .125, mat('t', color='#E8203F', rough=.5), (90, 0, 0), .003), text('(or else)', (0, -.03, -.09), .075, mat('t', color='#1B1E33', rough=.5), (90, 0, 0), .003)] + [tube([(x, 0, .17, .008), (x * .6, 0, .42, .008)], m=metal()) for x in (-.28, .28)]
    sign = group(sg, (1.18, -.55, .62), (0, 0, 8)); tube_ = tube([(.86, -.55, 1.06, .02), (1.42, -.55, 1.06, .02)], m=metal()); parts += [sign, tube_]
    bw = mat('beam', lambda n: {'color': '#000000', 'emit': '#FFE08A', 'estr': 1.0, 'alpha': n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1.0, n.facing(.5)), 2.8), n.maprange(n.sep(n.coord('Object'))[2], 0.0, -5.0, .42, .0))}, rough=1, spec=0)
    bm = []
    for s in (-1, 1):
        c = cyl((0, 0, 0), .24, 5.0, bw, r2=1.15, bevel=0, cap=False)
        for v in c.data.vertices:
            v.co.z = -(v.co.z + 2.5)
        c.location = (s * .42, -.80, 1.02); c.visible_shadow = False; bm.append(c); parts.append(c)
    house = group(parts + ey, (0, 0, 0), (0, 0, 0), 1.12)
    lg = mat('leg', color='#FFA02B', rough=.35, coat=.6)
    def bone(r0, r1):
        return tube([(0, 0, 0, r0), (0, 0, .5, (r0 + r1) / 2), (0, 0, 1, r1)], m=lg, k=4)
    legs = []
    for s in (-1, 1):
        ft = group([tube([(0, 0, .03, .07), (.30 * math.cos(a), .30 * math.sin(a), .0, .06), (.44 * math.cos(a), .44 * math.sin(a), .02, .03)], m=lg) for a in (-.6, 0, .6, math.pi)])
        legs.append((s, bone(.10, .08), ball((0, 0, 0), .115, lg), bone(.08, .06), ft))
    # someone in a bush
    bu = fuse([ball((r.uniform(-.75, .75), r.uniform(-.3, .3), r.uniform(-.1, .35)), r.uniform(.30, .46)) for _ in range(12)], mat('bush', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 9, 6, .7), [(.3, '#163A2E'), (.7, '#3F9A6A')]), 'normal': n.bump(n.noise(n.coord('Object'), 20, 7, .7), 1.0, .06)}, rough=.85, sss=.3), voxel=.05, smooth=3); bu.location = (-1.05, -3.1, -1.12)
    pe = []
    for x, z, c, rr in ((-1.36, -.80, '#7A3FE8', .115), (-1.12, -.80, '#7A3FE8', .115), (-.70, -.92, '#E8702B', .095), (-.50, -.92, '#E8702B', .095)):
        pe += eye((x, -3.52, z), rr, (.35, -.9, .35), eye_mat(iris=c, iris2='#FFFFFF', pupil=.42, iris_r=.72, glow_s=.25), mat('ld', color='#28CFC0' if c == '#7A3FE8' else '#4FB83F', rough=.4, coat=.4), top=62, bottom=66)
    PF = Face(pe); HF = Face(ey)
    sun((-.55, .75, -.55), 1.6, '#A8C0FF', 2); area((-3.5, -6, 4), (0, 0, .6), 3, 560, '#C8D4FF', shine=False); area((3.5, -4, .5), (0, 0, .4), 2, 260, '#FFB87A', shine=False); area((-2, 3.5, 4), (0, 0, 1.0), 2.4, 900, '#FFE9B8', shine=False)
    camera((0, -11.0, .15), (0, 0, .55), 47)
    L1 = L2 = .66; YAW = 26

    def seg_(o, a, b):
        o.location = a; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (b - a).to_track_quat('Z', 'Y'); o.scale = (1, 1, (b - a).length)

    def up(t):
        for c, x0 in P:
            c.location.x = x0 - PER * t
        cyc = 2 * t
        hz = gz + 1.10 + .07 * math.cos(TAU * 2 * cyc)
        house.location = (0, 0, hz); house.rotation_euler = (rad(-4), rad(4 * wave(cyc, 1)), rad(YAW + 5 * wave(t, 1)))
        for s, th, kn, shn, ft in legs:
            p = (cyc + (0 if s > 0 else .5)) % 1
            if p < .6:
                fx = .45 - .90 * (p / .6); fz = 0
            else:
                q = (p - .6) / .4; fx = -.45 + .90 * sm(q); fz = .42 * math.sin(math.pi * q)
            hip = Vector((s * .16, -s * .38, hz + .05)); foot = Vector((fx + s * .16, -s * .38, gz + .10 + fz))
            D = foot - hip; dl = min(D.length, L1 + L2 - .01); a = math.acos(max(-1, min(1, (L1 * L1 + dl * dl - L2 * L2) / (2 * L1 * dl)))); ang = math.atan2(D.z, D.x) - a
            knee = hip + Vector((L1 * math.cos(ang), 0, L1 * math.sin(ang)))
            seg_(th, hip, knee); seg_(shn, knee, foot); kn.location = knee
            ft.location = foot + Vector((0, 0, -.05)); ft.rotation_euler = (0, rad(35 * math.sin(math.pi * max(0, (p - .6) / .4))), 0)
        lk = 24 * wave(t, 1, .05)
        HF.look(lk, -8 + 4 * wave(t, 2))
        for c, s in zip(bm, (-1, 1)):
            c.rotation_euler = (rad(-68 + 5 * wave(t, 2)), 0, rad(lk * .9))
        for l, s in zip(lids, (-1, 1)):
            l.location.z = -.05 * pulse(t, .55, .2)
        tg.rotation_euler = (0, 0, rad(9 * wave(t, 2)))
        sign.rotation_euler = (rad(8 * wave(t, 2)), rad(10 * wave(t, 2, .2)), rad(8))
        PF.look(10 + 16 * wave(t, 1, .1), 4 * wave(t, 2)); PF.blink(max(pulse(t, .25, .03), pulse(t, .78, .03)))
    return 96, up


def ch_hat():
    """A Hat For Your Other Hat."""
    d, H = scenes_b.hats(False)
    F = Face(d); B = [(g, g.location.copy(), g.rotation_euler.copy()) for g in H]
    felt = lambda c: mat('felt', color=c, rough=.75, sheen=.8, coat=.05)
    new = group([lathe([(.001, .16), (.07, .155), (.08, .02), (.16, 0), (.001, 0)], felt('#FF3D81')), torus((0, 0, .03), .082, .012, felt('#FFD23F'))])
    camera((0, -13.2, -.80), (0, 0, -1.02), 56)
    top = B[-1][1].z + .13
    n = len(B)

    def up(t):
        land = .30
        sq = math.exp(-(t - land) * 11) * math.cos((t - land) * 75) if t >= land else math.exp(-(t + 1 - land) * 11) * math.cos((t + 1 - land) * 75)
        for i, (g, l, e) in enumerate(B):
            k = (i + 1) / n
            sx = .34 * k ** 1.5 * wave(t, 1, -.05 * i) + .05 * k * wave(t, 2, -.09 * i)
            g.location = (l.x + sx, l.y, l.z - .16 * k * sq); g.rotation_euler = (e.x, e.y + rad(9 * k * wave(t, 1, -.05 * i + .06)), e.z + rad(8 * k * wave(t, 1, .1 * i)))
        tx = .34 * wave(t, 1, -.05 * n) + .05 * wave(t, 2, -.09 * n)
        if t < land:
            z = top + 3.0 * (1 - (t / land) ** 2); new.location = (tx * (t / land), 0, z); new.rotation_euler = (0, rad(200 * (1 - t / land)), 0); s = 1
        elif t < .84:
            new.location = (tx, 0, top - .16 * sq); new.rotation_euler = (0, rad(9 * wave(t, 1, -.5)), 0); s = 1
        else:
            v = (t - .84) / .16; new.location = (tx + 3.6 * v ** 1.4, 0, top + 1.0 * math.sin(v * 2.2)); new.rotation_euler = (0, rad(520 * v), 0); s = 1
        new.scale = (s,) * 3
        F.look(8 * wave(t, 1), 24 + 5 * wave(t, 2)); F.blink(max(pulse(t, land + .015, .035), pulse(t, .66, .03)))
    return 96, up


def ch_news():
    """Elsewhere Tonight, with a goldfish who has just heard about it."""
    world_color('#0A1440', .5)
    backdrop('#3A7CFF', '#0A1048', y=7, size=16, center=(0, .06), radius=.42, seed=3, stars=False)
    GL = planet((0, 4.6, 1.55), 2.05, ('#2F6EE8', '#5CE1C8', '#E8FFF0'), 'rock', '#8FD8FF', (15, 0, 0), seed=4.4, sun_dir=(-.4, -.8, .4), rough=.35)
    rg = [torus((0, 4.6, 1.55), 2.45, .035, glow('#FFC24F', 5), (72, 14, 0), seg=160), torus((0, 4.6, 1.55), 2.62, .018, glow('#FF5F7A', 5), (66, -18, 0), seg=160)]
    gl = mat('lt', color='#FFFFFF', rough=.2, coat=1, emit='#FFFFFF', estr=.45)
    text('ELSEWHERE', (0, 2.1, 2.78), .60, gl, (90, 0, 0), .08, bevel=.014); text('TONIGHT', (0, 2.1, 2.16), .60, mat('lt2', color='#FFC21F', rough=.2, coat=1, emit='#FFB01E', estr=.4), (90, 0, 0), .08, bevel=.014)
    st = []; r = random.Random(4)
    for i in range(16):
        o = box((0, 0, 0), (r.uniform(.8, 2.6), .02, r.uniform(.02, .07)), glow(r.choice(['#5CE1FF', '#FFC24F', '#FF6FA0', '#FFFFFF']), r.uniform(1.2, 3.0)), .005); st.append((o, r.uniform(5.4, 6.6), r.uniform(-2.4, 4.6), r.random(), r.choice((1, 1, 2)), r.choice((-1, 1))))
    d = cast_c.gill(); fish, tail, side = d['fish'], d['tail'], d['side']; F = Face([o for o in fish.children])
    tp = next(o for o in d['all'] if o.data and len(o.data.materials) and o.data.materials[0].name.startswith('tp')); tp0 = tp.location.copy()
    T0 = [o.rotation_euler.copy() for o in tail]; S0 = [o.rotation_euler.copy() for o in side]; lip = [o for o in fish.children if o.data.materials[0].name.startswith('lipf')][0]
    bb = [(ball((0, 0, 0), r.uniform(.02, .045), thin('#FFFFFF', 1.2, .4), seg=16), r.uniform(.16, .36), r.uniform(-.40, -.1), r.random()) for _ in range(9)]
    dk = mat('dk', color='#14206A', rough=.10, coat=1); box((0, -.95, -2.05), (4.4, 1.7, .16), dk, .05); box((0, -1.72, -2.9), (4.2, .16, 1.6), dk, .04); box((0, -1.82, -2.16), (4.4, .05, .05), glow('#5CE1FF', 6), .01)
    group([box((0, 0, i * .014), (.52, .36, .010), mat('pp', color='#FFFFFF', rough=.7), .002, (0, 0, (i * 47) % 13 - 6)) for i in range(7)], (-.98, -1.25, -1.94), (0, 0, 10)); lathe([(.001, 0), (.10, 0), (.12, .24), (.11, .24), (.09, .02), (.001, .02)], mat('mg', color='#FF7A45', rough=.3, coat=.8), (1.02, -1.3, -1.97), seg=40)
    area((-2.8, -5, 3.8), (0, 0, -.2), 2.2, 430, '#FFF4E6'); area((3.4, 1.8, 2.6), (0, 0, -.1), 1.6, 620, '#FF8FB8'); area((-3.4, 1.8, 1.2), (0, 0, -.1), 1.6, 620, '#5CC8FF'); area((0, -3, 6), (0, 3, 2.4), 2.4, 260, '#FFFFFF')
    camera((0, -10.0, .35), (0, 0, .12), 50)

    def up(t):
        GL[0].rotation_euler = (rad(15), 0, TAU * t)
        for o, y, z, p, k, dr in st:
            u = (p + k * t) % 1; o.location = (dr * (-6 + 12 * u), y, z)
        th = TAU * sm((t - .56) / .34); R = .13
        talk = 1 if t < .54 else 0
        bobz = .025 * wave(t, 3)
        fish.location = (-R * math.cos(th) + .02 + (0 if 0 < th < TAU else 0), -.02 - R * math.sin(th), .10 + bobz + .06 * math.sin(th * .5)); fish.rotation_euler = (rad(4 + 3 * wave(t, 3, .2)), 0, th + rad(6 * wave(t, 2) * (1 if th in (0, TAU) or th < .01 or th > TAU - .01 else .3)))
        pop = pulse(t, .945, .05); fish.scale = tuple(1.10 * (1 + .05 * pop) for _ in range(3))
        wg = 1 if .5 < t < .95 else .5
        for o, e in zip(tail, T0):
            o.rotation_euler = (e.x, e.y, e.z + rad(26 * wg * wave(t, 8)))
        for o, e, s in zip(side, S0, (-1, 1)):
            o.rotation_euler = (e.x, e.y + rad(s * 20 * wave(t, 6)), e.z)
        k = 1 + .55 * talk * abs(wave(t, 9)) * (.5 + .5 * abs(wave(t, 2, .15))); lip.scale = (1 + .1 * (k - 1), 1, k) if lip.rotation_euler.x == 0 else (1, k, 1)
        F.look(5 * wave(t, 1), 2)
        tp.location = tp0 + Vector((.02 * wave(t, 1), 0, .022 * wave(t, 2))); tp.rotation_euler = (rad(4 + 2 * wave(t, 2, .2)), rad(-7 + 4 * wave(t, 1)), 0)
        for o, x, y, p in bb:
            u = (p + 2 * t) % 1; o.location = (x + .03 * wave(u, 3), y, .05 + .60 * u); grow(o, sm(u / .1) * (1 - sm((u - .9) / .1)) + 1e-4)
    return 120, up


def ch_sitting():
    """Extreme Sitting, the finals."""
    sky([(0, '#FFC27A'), (.14, '#FF8A6A'), (.36, '#C8508C'), (.66, '#4A2F8C'), (1, '#12103E')], stars=.8, strength=1.0, light=.9, sun=((.30, .9, .10), '#FFF1C8', 90))
    planet((5.2, 40, 14), 5.2, ('#C8B8FF', '#7A5FD8', '#F4F0FF'), 'gas', '#D8C8FF', (18, 20, 0), seed=2.2, sun_dir=(.4, -.5, -.4), ring=dict(rot=(74, -14, 0), cols=('#E8D8FF', '#8A6AC8', '#FFFFFF')))
    boulder((0, .1, -4.05), 1.0, rockmat('#4A2F5A', '#B07A8C', top='#FFC8A0', scale=1.6), (1.15, 1.05, 3.1), 4, .16, flat=.965, sub=6)
    top = -1.02
    wd = wood('#8C3F1E', '#E89A5A', .3, .7)
    ch = [box((0, 0, .50), (.98, .86, .09), wd, .03), box((0, .40, 1.02), (.92, .07, .34), wd, .05)] + [box((sx * .42, sy * .36, .25), (.09, .09, .50), wd, .02) for sx in (-1, 1) for sy in (-1, 1)] + [box((sx * .40, .40, .78), (.08, .07, .52), wd, .02) for sx in (-1, 1)]
    chair = group(ch, (0, 0, top), (0, 0, 0), 1.0)
    d = person(players, 'p_moss', (0, -.06, top + .54 + .72), 0, .70); g = d['g']; F = Face(d)
    ty = mat('ty', color='#FF3D6A', rough=.95, sheen=.8); hb = torus((0, .02, .52), .80, .10, ty, (-6, 0, 0), scale=(1, .98, 1.3)); hb.parent = g
    bib = [box((0, 0, 0), (.62, .03, .46), mat('bb', color='#FFFFFF', rough=.6), .02), text('1', (0, -.03, 0), .38, mat('b1', color='#1B1E6E', rough=.5), (90, 0, 0), .003)]
    bg = group(bib, (0, -1.02, -.62), (14, 0, 0)); bg.parent = g
    cm = mat('cl', lambda n: {'color': n.ramp(n.maprange(n.sep(n.new('ShaderNodeNewGeometry').outputs['Normal'])[2], -.4, .9), [(0, '#B05A9E'), (.5, '#FF9A9A'), (1, '#FFE4C8')]), 'emit': '#FF8A7A', 'estr': .10}, rough=1, sss=.6, sscale=.4)
    r = random.Random(3); base = [cloud(cm, i + 21, 18, 1.7, .8, .06, .16) for i in range(3)]
    for i in range(60):
        y = r.uniform(3, 34); copy(base[i % 3], (r.uniform(-1, 1) * (4 + y * .5), y, -4.2 + r.uniform(-.5, .5)), r.uniform(1.0, 2.2), (0, 0, r.uniform(0, 360)))
    for o in base:
        o.location = (0, 0, -80)
    sc = []
    for x, tx, c in ((-1.148, '10', '#2FB8C8'), (-.434, '10', '#FF7A45'), (.281, 'LAMP', '#8F5CFF')):
        sc.append(group([cyl((0, 0, 0), .345, .05, mat('pd', color=c, rough=.3, coat=.7), (90, 0, 0), bevel=.015), text(tx, (0, -.035, 0), .35 if len(tx) < 3 else .215, mat('pt', color='#FFFFFF', rough=.4), (90, 0, 0), .006), cyl((0, .02, -.75), .035, .8, wd)], (x, -2.4, -4)))
    dr = [ball((0, 0, 0), 1, mat('dr', color='#D8F4FF', rough=0, coat=1, emit='#A8E4FF', estr=.35), (.04, .04, .06), seg=20) for _ in range(5)]
    fl = [(ball((r.uniform(-3, 3), 9, r.uniform(-1.5, 1.0)), .05, glow('#FFFFFF', 14), seg=8), r.random()) for _ in range(14)]
    sun((-.30, -.86, -.08), 2.4, '#FFC890', 2); area((-3.4, -6, 4.0), (0, 0, .2), 2.4, 620, '#FFF1E0'); area((3.6, 2.4, 1.6), (0, 0, .2), 1.8, 760, '#FF9A6A'); area((-3.6, 2.4, 1.6), (0, 0, .2), 1.8, 640, '#8F8CFF')
    cam_ = camera((0, -10.5, .6), (0, 0, .42), 50)

    def up(t):
        a = rad(8 * wave(t, 1)); L = Vector((10.5 * math.sin(a), -10.5 * math.cos(a), .55 + .15 * wave(t, 1, .25))); cam_.location = L; cam_.rotation_euler = (Vector((0, 0, .42)) - L).to_track_quat('-Z', 'Y').to_euler()
        st = .4 + .6 * pulse(t, .5, .45)
        g.location = (.010 * st * wave(t, 34), -.06 + .008 * st * wave(t, 27), top + 1.26 + .006 * st * wave(t, 41)); g.scale = tuple(.70 * k for k in (1 + .02 * wave(t, 2), 1 + .02 * wave(t, 2), 1 - .02 * wave(t, 2)))
        g.rotation_euler = (0, rad(1.2 * st * wave(t, 17)), 0)
        F.look(1.5 * wave(t, 30) * st, 0); F.blink(.55 * pulse(t, .5, .35) + .55 * pulse(t, .93, .03))
        for i, o in enumerate(dr):
            u = (t * 2 + i * .23) % 1; s = (-1, 1, -1, 1, 1)[i]
            o.location = (s * (.62 + .75 * u), -.55, top + 1.75 + 1.0 * u - 2.4 * u * u); k = sm(u / .08) * (1 - sm((u - .85) / .15)); o.scale = (.04 * k, .04 * k, .06 * k)
        for i, o in enumerate(sc):
            q = key(t, [(0, 0), (.58 + i * .05, 0), (.64 + i * .05, 1.08), (.67 + i * .05, 1), (.93, 1), (1, 0)]); o.location.z = -3.6 + 2.72 * q; o.rotation_euler = (0, rad(6 * wave(t, 4, i * .3)), 0)
        for o, p in fl:
            grow(o, 1.6 * pulse(t, p, .02) + 1e-4)
    return 96, up


def ch_goodnight():
    """Goodnight, Planet."""
    world_color('#1A1C5A', .45)
    wl = mat('wl', lambda n: (lambda v, c: {'color': n.mix(n.math('MULTIPLY', n.math('LESS_THAN', v, .07), n.math('GREATER_THAN', n.sep(c)[0], .45)), n.ramp(n.maprange(n.sep(n.coord('Object'))[2], -3, 5), [(0, '#4A3A9E'), (1, '#1E1F6A')]), '#FFE9A8')})(n.voronoi(n.coord('Object'), 1.5), n.voronoi(n.coord('Object'), 1.5, out='Color')), rough=.9)
    box((0, 3.0, 1), (16, .2, 10), wl, 0); box((0, 0, -2.6), (16, 7, .2), wood('#5A3A6E', '#9A78B0', .4, .3), 0)
    # window
    WN = Vector((-1.12, 2.8, 2.65)); dk = disk_ob(.88, mat('win', lambda n: (lambda co: {'color': '#000000', 'emit': n.ramp(n.noise(co, 1.1, 10, .62, 1.0), [(.32, '#070A2E'), (.46, '#2B4FC8'), (.58, '#C85FD0'), (.70, '#FFC890')]), 'estr': 1.3})(n.coord('Object')), rough=1)); dk.location = WN; dk.rotation_euler = (rad(90), 0, 0)
    wh = mat('wh', color='#FFFFFF', rough=.35, coat=.5); torus(tuple(WN + Vector((0, -.03, 0))), .92, .09, wh, (90, 0, 0), seg=100); box(tuple(WN + Vector((0, -.03, 0))), (1.8, .06, .06), wh, .01); box(tuple(WN + Vector((0, -.03, 0))), (.06, .06, 1.8), wh, .01)
    # bed
    hb = fuse([box((0, 1.35, -.45), (3.9, .28, 2.2), bevel=.12), ball((0, 1.35, .72), 1, scale=(1.35, .16, .55))], mat('hb', color='#FFB7C8', rough=.35, coat=.6), voxel=.05, smooth=6)
    [ball((s * 1.95, 1.35, .72), .22, metal('#FFC54A', .2)) for s in (-1, 1)]
    pl = fuse([ball((-.65, .85, -.38), 1, scale=(.95, .42, .50)), ball((.65, .85, -.38), 1, scale=(.95, .42, .50))], mat('pl', color='#F4F2FF', rough=.85, sheen=.7, sss=.3), voxel=.06, smooth=8)
    d = person(players, 'p_moon', (0, .05, -.18), 0, 1.0, -6); g = d['g']; F = Face(d); rg = d['all'][1]
    cols = ['#FF8FB0', '#FFD27A', '#7FD8E8', '#B79BFF', '#8FE0A8', '#FFFFFF']
    def quilt(n):
        x, y, z = n.sep(n.coord('Object'))
        u = n.math('MULTIPLY', x, 2.3); v = n.math('MULTIPLY', n.math('SUBTRACT', z, n.math('MULTIPLY', y, .8)), 2.3)
        cell = n.new('ShaderNodeTexWhiteNoise'); n.links.new(n.comb(n.math('FLOOR', u), n.math('FLOOR', v), 0.0), cell.inputs['Vector'])
        c = n.ramp(cell.outputs[0], [(i / 6, cols[i]) for i in range(6)], 'CONSTANT')
        fu, fv = n.math('ABSOLUTE', n.math('SUBTRACT', n.math('FRACT', u), .5)), n.math('ABSOLUTE', n.math('SUBTRACT', n.math('FRACT', v), .5))
        e = n.math('MAXIMUM', fu, fv)
        return {'color': n.mix(n.maprange(e, .455, .475, 0, .8, True), c, '#FFFFFF'), 'normal': n.bump(n.math('SUBTRACT', 1.0, n.math('POWER', n.math('MULTIPLY', e, 2.0), 5.0)), .7, .12)}
    qm = mat('quilt', quilt, rough=.9, sheen=.6)
    bl = fuse([ball((0, -.35, -1.62), 1, scale=(2.05, 1.35, 1.08)), box((0, .1, -2.15), (4.0, 2.7, 1.1), bevel=.3)], qm, voxel=.06, smooth=5); Lb = [tuple(v.co) for v in bl.data.vertices]
    fold = tube([(-1.75, .10, -.98, .12), (-1.0, -.62, -.72, .13), (0, -.98, -.66, .135), (1.0, -.62, -.72, .13), (1.75, .10, -.98, .12)], m=mat('fd', color='#FFFFFF', rough=.85, sheen=.7, sss=.3))
    # night table, lamp, small friend
    box((1.98, .35, -1.75), (.8, .9, 1.6), wood('#8C5A7A', '#D8A0B8', .4, .4), .05); lamp = mushroom((1.96, .25, -.96), .55, .36, '#FF9A6A', '#FFE27A', '#FFE9B8', 1.6, .05, 3); point((1.95, -.15, -.45), 26, '#FFC27A', .2)
    fr = person(players, 'p_blip', (-1.42, -.62, -.42), 24, .30); FF = Face(fr)
    # mobile
    hang = Vector((.35, -.35, 3.35)); gd = metal('#FFC54A', .2); mb = [torus((0, 0, 0), .92, .022, gd, seg=90, rseg=10), tube([(-.92, 0, 0, .012), (.92, 0, 0, .012)], m=gd, k=2), tube([(0, 0, 0, .012), (0, 0, 2.0, .012)], m=gd, k=2)]
    star = lambda: plate([((.24 if j % 2 == 0 else .11) * math.sin(TAU * j / 10), (.24 if j % 2 == 0 else .11) * math.cos(TAU * j / 10)) for j in range(10)], .08, mat('sr', color='#FFD23F', rough=.25, coat=.8, emit='#FFC21F', estr=.35), bevel=.03)
    it = []
    for k in range(6):
        a = TAU * k / 6; L = (.55, .85, .70)[k % 3]; p = (.92 * math.cos(a), .92 * math.sin(a), -L)
        if k % 3 == 0:
            o = [star()]
        elif k % 3 == 1:
            o = [lathe([(.001, .30), (.07, .20), (.11, .02), (.08, -.14), (.001, -.14)], mat('rk', color='#FF5F7A', rough=.25, coat=.9), seg=40)] + [plate([(0, 0), (s * .14, -.12), (s * .13, -.22), (0, -.12)], .02, mat('rf', color='#5CE1FF', rough=.3, coat=.6), (s * .08, 0, -.02)) for s in (-1, 1)]
        else:
            o = planet((0, 0, 0), .16, ('#7FE8D8', '#3FA0C8', '#E8FFF8'), 'gas', None, seed=k % 3, seg=40, ring=dict(rot=(74, 12, 0)))
        it.append(group(o, p)); mb.append(it[-1]); mb.append(tube([(p[0], p[1], 0, .006), (p[0], p[1], -L + .22, .006)], m=gd, k=2, seg=6))
    mob = group(mb, tuple(hang), (-10, 0, 0)); mob.rotation_mode = 'ZYX'      # spins first, then tilts
    zz = [text('z', (0, 0, 0), .42, glow('#C8D8FF', 2.6), (90, 0, 0), .03) for _ in range(4)]
    du = [(o, o.location.copy(), i * .137) for i, o in enumerate(dust(46, ((-2, 2), (-2, 1.5), (-1, 3.4)), '#FFE9B8', .012, 7, 8))]
    area((-3.2, -5.2, 4.2), (0, 0, -.2), 2.6, 300, '#B8C4FF'); area((3.2, -2.8, 1.0), (0, 0, -.2), 1.6, 170, '#FFC890'); area((-2.8, 1.9, 2.4), (0, 0, 0), 1.4, 330, '#8FA8FF'); area((0, -3, 5), (.2, 0, 2.6), 2, 120, '#FFE9D0')
    camera((0, -10.2, .95), (0, 0, .42), 49)

    def up(t):
        b = wave(t, 1)
        g.scale = tuple(1 + .014 * b * k for k in (1, 1, 1.3)); g.rotation_euler = (rad(-6 + 1.2 * b), rad(2.5 * wave(t, 1, .1)), 0)
        F.blink(1 - .62 * (key(t, [(0, 0), (.42, 0), (.52, 1), (.66, .8), (.80, 0), (1, 0)]))); F.look(0, -6); FF.blink(.95); 
        bl.scale = (1 + .006 * b, 1 + .006 * b, 1 + .03 * b); bl.location.z = .03 * b; fold.location.z = .035 * b
        mob.rotation_euler = (rad(-10), 0, math.pi * t)      # half a turn: opposite places hold the same kind of toy
        for k, o in enumerate(it):
            o.rotation_euler = (0, 0, rad(18) * wave(t, 1, k % 3 / 3) - math.pi * t)
        for i, o in enumerate(zz):
            u = (t + i / 4) % 1; k = sm(u / .15) * (1 - sm((u - .75) / .25)); o.location = (.62 + .55 * u + .10 * wave(u, 1.5), -.9, .55 + 1.7 * u); o.scale = ((.35 + .8 * u) * k + 1e-4,) * 3; o.rotation_euler = (rad(90), rad(14 * wave(u, 1.2)), 0)
        for o, l, p in du:
            o.location = l + Vector((.08 * wave(t, 1, p), 0, .10 * wave(t, 1, p + .25)))
    return 120, up


def ch_doug():
    """The Flat Doug Show. Tonight's guest is depth."""
    world_color('#1A0820', .5)
    vs, fs = [], []; K, J = 260, 6
    for i in range(K + 1):
        x = -5 + 10 * i / K
        for j in range(J + 1):
            z = -2.2 + 7.4 * j / J; vs.append((x, .30 * math.sin(x * 8.5) + .10 * math.sin(x * 3.1 + j * .3), z))
    for i in range(K):
        for j in range(J):
            a = i * (J + 1) + j; fs.append((a, a + J + 1, a + J + 2, a + 1))
    cu = mesh_ob('cur', vs, fs, mat('cu', color='#C8143A', rough=.6, sheen=.9, sheent=lin('#FF8AA0'))); cu.location = (0, 3.1, 0); cu.modifiers.new('s', 'SOLIDIFY').thickness = .03
    box((0, 1.0, -2.28), (12, 7, .2), checks('#FFF1E0', '#2B1240', 1.15, .08), .02); lathe([(.001, .16), (1.35, .16), (1.42, .12), (1.42, 0), (.001, 0)], mat('rs', color='#FFC21F', rough=.2, coat=1), (0, -.1, -2.18), seg=120)
    [ball((1.42 * math.cos(a), -.1 + 1.42 * math.sin(a), -2.08), .05, glow('#FFF1C8', 9), seg=12) for a in [TAU * i / 26 for i in range(26)]]
    sgn = box((0, 1.9, 2.95), (3.5, .22, 1.05), mat('sb', color='#2A1660', rough=.85), .12); neon_text('FLAT DOUG', (0, 1.76, 3.08), .62, '#5CF0FF', 7); neon_text('THE ONE-SIDED SHOW', (0, 1.76, 2.62), .20, '#FFD23F', 6)
    bl = [(ball((-1.68 + .28 * (i % 13), 1.74, 3.42 if i < 13 else 2.48), .05, glow('#FFF1C8', 9), seg=10), i) for i in range(26)]
    KN = Knob(.05); ap = mat('ap', lambda n: {'color': '#3A0A14', 'emit': '#FF3D5A', 'estr': n.math('ADD', .06, n.math('MULTIPLY', KN(n), 7.0))}, rough=.4)
    box((-1.45, 1.2, 1.62), (1.25, .14, .42), mat('ab', color='#120A1E', rough=.4, coat=.5), .05); text('APPLAUSE', (-1.45, 1.11, 1.62), .21, ap, (90, 0, 0), .006)
    # guest chair, and a plant that is trying its best
    ch = mat('ch', color='#1FA8A0', rough=.6, sheen=.7); fuse([box((1.72, 1.1, -1.55), (1.15, .95, .55), bevel=.16), box((1.72, 1.5, -.95), (1.15, .32, 1.1), bevel=.14), box((1.20, 1.1, -1.25), (.26, .95, .75), bevel=.10), box((2.24, 1.1, -1.25), (.26, .95, .75), bevel=.10)], ch, voxel=.04, smooth=4)
    text('DEPTH', (1.72, 1.32, -.72), .22, mat('dt', color='#FFFFFF', rough=.5), (90, 0, 0), .004)
    lathe([(.001, 0), (.22, 0), (.30, .42), (.27, .42), (.20, .04), (.001, .04)], mat('pt', color='#FF7A45', rough=.35, coat=.6), (-1.85, 1.2, -2.18), seg=48); [tube([(-1.85, 1.2, -1.8, .03), (-1.85 + .35 * math.cos(a), 1.2 + .2 * math.sin(a), -1.2, .05), (-1.85 + .62 * math.cos(a), 1.2 + .3 * math.sin(a), -1.0 + .3 * math.sin(a * 2), .01)], m=mat('lf', color='#4FC85F', rough=.4, sss=.3)) for a in [TAU * i / 8 for i in range(8)]]
    d = cast_b.doug(); root = d['root']; root.location = (0, -.1, -.02); root.scale = (1.03,) * 3
    con = []
    for x, c in ((-2.6, '#FFE9C8'), (2.6, '#FFC8E8')):
        o = cyl((0, 0, 0), .10, 7.4, mat('cn', lambda n, c=c: {'color': '#000000', 'emit': c, 'estr': 1.0, 'alpha': n.math('MULTIPLY', n.math('POWER', n.math('SUBTRACT', 1.0, n.facing(.5)), 1.8), n.maprange(n.sep(n.coord('Object'))[2], 0, -7.4, .26, .02))}, rough=1, spec=0), r2=1.1, bevel=0, cap=False)
        for v in o.data.vertices:
            v.co.z = -(v.co.z + 3.7)
        o.location = (x, .4, 5.0); o.visible_shadow = False; con.append((o, x))
    s1 = area((-2.6, -4.6, 4.8), (0, 0, 0), 1.6, 620, '#FFF1DE'); area((2.8, -4.4, 2.0), (0, 0, 0), 2, 230, '#FFC8E8'); area((0, 1.6, 5.6), (0, 3.0, 0), 2.4, 420, '#FFB0C0'); area((-3.2, 1.6, .5), (0, 0, 0), 1.4, 260, '#7F9CFF')
    camera((0, -10.6, .75), (0, 0, .55), 49)

    def up(t):
        rz = key(t, [(0, 0), (.26, 0), (.30, -7), (.44, 90), (.66, 90), (.80, -7), (.84, 0), (1, 0)])
        root.rotation_euler = (0, rad(2.5 * wave(t, 2) * (1 - rz / 90)), rad(rz)); root.location.z = -.02 + .05 * abs(wave(t, 2)) * (1 - rz / 90)
        KN.set(1.0 if .455 < t < .655 and int(t * 60) % 4 < 3 else 0.0)
        for o, x in con:
            tx = (0, -.1, -1.6) if t < .44 or t > .72 else (1.4 * wave(t, 3, .3 if x > 0 else .8), .2, -1.6)
            k = sm((t - .44) / .05) * (1 - sm((t - .68) / .06)); T = Vector((0, -.1, -1.6)).lerp(Vector((1.5 * wave(t, 3, .3 if x > 0 else .8), .2, -1.6)), k)
            o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (T - o.location).to_track_quat('-Z', 'Y')
        for o, i in bl:
            grow(o, 1.0 if (i + int(t * 24)) % 3 else .45)
    return 120, up


def ch_pottery():
    """Throwing Planets, with nobody rushing anybody."""
    world_color('#FFE4C8', .35)
    box((0, 3.4, 1), (16, .2, 10), mat('wl', color='#E8B48A', rough=.9), 0)
    sh = wood('#7A4022', '#C8864F', .4, .4); r = random.Random(9)
    pal = [('#5CE8D8', '#2FA0C8', '#E8FFF8'), ('#FF9AC8', '#E83F8C', '#FFE0F0'), ('#FFD9A0', '#F2906A', '#FFF1D8'), ('#B8A8FF', '#6A4FE8', '#F4F0FF'), ('#B8F08A', '#3FA85F', '#F4FFE0'), ('#FF8A6A', '#C8323F', '#FFD9C0'), ('#8FC8FF', '#2F5FE8', '#FFFFFF')]
    for j, z in enumerate((3.55, 2.05, .55)):
        box((0, 2.75, z - .10), (7, .95, .12), sh, .02)
        for i in range(6):
            x = -2.45 + i * .98 + (j % 2) * .2; q = r.uniform(.26, .40); c = pal[(i * 3 + j * 2) % 7]
            planet((x, 2.7, z + q - .04), q, c, 'gas', None, (r.uniform(-20, 20), r.uniform(-20, 20), 0), seed=r.uniform(0, 30), rough=.12, seg=64, ring=dict(rot=(80, r.uniform(-14, 14), 0), a=1.3, b=1.9) if r.random() < .3 else None)
    # the wheel
    clay = mat('cly', lambda n: (lambda s: {'color': n.ramp(n.noise(n.coord('Object'), 3, 6), [(.3, '#C88A6A'), (.7, '#E8B090')]), 'normal': n.bump(n.math('SINE', n.math('MULTIPLY', n.vmath('LENGTH', n.coord('Object'), out='Value'), 60.0)), .3, .03)})(0), rough=.12, coat=1)
    cyl((0, 0, -1.62), 1.62, .16, metal('#C8D0DC', .25), bevel=.04, seg=120); wt = cyl((0, 0, -1.50), 1.30, .10, clay, bevel=.04, seg=120)
    lathe([(.001, -4), (2.0, -4), (2.25, -1.9), (2.35, -1.82), (2.3, -1.72), (1.9, -1.9), (.001, -1.95)], mat('bs', color='#3A6E8C', rough=.3, coat=.8), (0, 0, 0), seg=140)
    def gz(n):
        co = n.coord('Object'); x, y, z = n.sep(co); a = n.math('ARCTAN2', y, x)
        w = n.noise(n.comb(n.math('MULTIPLY', n.math('COSINE', a), 1.3), n.math('MULTIPLY', n.math('SINE', a), 1.3), n.math('MULTIPLY', z, 1.1)), 1.5, 8, .6, .7)
        dr = n.noise(n.comb(n.math('MULTIPLY', n.math('COSINE', a), 5.0), n.math('MULTIPLY', n.math('SINE', a), 5.0), 0.0), 1.6, 5, .65)
        band = n.noise(n.comb(3.0, 1.0, n.math('ADD', n.math('MULTIPLY', z, 2.6), n.math('MULTIPLY', w, .55))), 1.7, 5, .7)
        base = n.ramp(band, [(.28, '#E8503F'), (.42, '#FFB05A'), (.52, '#FFF1D8'), (.60, '#FF8A5A'), (.75, '#C83A5A')])
        gl_ = n.math('ADD', z, n.math('MULTIPLY', n.math('SUBTRACT', dr, .5), 1.1))
        g_ = n.maprange(gl_, .22, .27, 0, 1, True)
        col = n.mix(g_, base, n.ramp(n.maprange(z, 0, 1.2), [(0, '#2FC8D8'), (.5, '#2F7CE8'), (1, '#6A3FE0')]))
        return {'color': col, 'normal': n.bump(n.math('ADD', n.math('MULTIPLY', n.maprange(gl_, .20, .34, 0, 1, True), 1.0), n.math('MULTIPLY', n.math('SINE', n.math('MULTIPLY', z, 34.0)), .10)), .5, .05)}
    p = ball((0, 0, -.28), 1.22, mat('glz', gz, rough=.06, coat=1, coatr=.02, sss=.15), seg=192)
    ring = ringdisk((0, 0, -.28), 1.60, 2.15, ('#FFE0B0', '#E88A6A', '#FFF6E4'), (0, 0, 0), 3.0, .95); tilt = group([ring, p], (0, 0, 0)); 
    # hands
    sk = skin('#8F6BFF', '#5A2BD0', rough=.25, coat=.9, spots='#C8B0FF', spot_scale=3.0)
    HD = []
    for s in (-1, 1):
        bits = [tube([(s * 2.9, -2.4, -2.6, .36), (s * 2.35, -1.7, -1.6, .30), (s * 1.75, -1.05, -.85, .26), (s * 1.42, -.72, -.45, .24)])]
        for k in range(3):
            z = -.62 + .30 * k; bits.append(tube([(s * 1.45, -.72, -.45 + .06 * k, .16), (s * 1.38, -.70 - .06 * k, z + .05, .12), (s * 1.02, -.92, z + .10 + .05 * k, .085)]))
        h = fuse(bits, sk, voxel=.045, smooth=5); su = [ball((s * (2.05 - .22 * i), -1.62 + .20 * i, -1.32 + .22 * i), 1, mat('su', color='#FFC8E8', rough=.3, coat=.8, sss=.4), (.07, .035, .07)) for i in range(4)]
        HD.append((group([h] + su), s))
    sl = [(ball((0, 0, 0), .03, clay, seg=10), r.uniform(0, TAU), r.random(), r.uniform(.7, 1.3)) for _ in range(12)]
    lathe([(.001, 0), (.30, 0), (.36, .40), (.33, .40), (.27, .04), (.001, .04)], mat('cup', color='#FFFFFF', rough=.2, coat=.8), (1.72, -1.5, -1.80), seg=60); [tube([(1.72 + .05 * i, -1.5, -1.5, .02), (1.80 + .12 * i, -1.5, -.85, .015)], m=sh) for i in (-1, 0, 1)]
    ds = [(o, o.location.copy(), i * .171) for i, o in enumerate(dust(60, ((-2.4, 2.4), (-1.5, 2.2), (-1, 4)), '#FFF1C8', .010, 6, 4))]
    area((-3.6, -4.2, 4.6), (0, 0, -.2), 2.0, 700, '#FFF1DC'); area((4.0, 1.6, 2.2), (0, 0, 0), 1.6, 460, '#FFB07A'); area((-3.6, 1.8, .8), (0, 0, 0), 1.4, 320, '#9FD8FF'); area((0, -.5, 5.2), (0, 2.7, 2), 2.4, 300, '#FFF1E0')
    camera((0, -10.2, 1.70), (0, 0, .42), 49)

    def up(t):
        p.rotation_euler = (0, 0, -TAU * t); wt.rotation_euler = (0, 0, -TAU * t); ring.rotation_euler = (rad(11 + 2.0 * wave(t, 1)), rad(7 * wave(t, 1, .25)), -TAU * t)
        grow(p, 1 + .006 * wave(t, 2), 1 + .006 * wave(t, 2), 1 - .008 * wave(t, 2))
        for h, s in HD:
            h.location = (s * (.03 + .035 * wave(t, 2, .1 if s > 0 else .3)), 0, .10 * wave(t, 1, 0 if s > 0 else .12)); h.rotation_euler = (0, rad(1.5 * wave(t, 1, .2)), 0)
        for o, a, q, k in sl:
            u = (q + 2 * t) % 1; R = 1.2 + .55 * k * u; o.location = (R * math.cos(a), R * math.sin(a), -1.45 + .55 * k * u - 1.1 * u * u); grow(o, sm(u / .1) * (1 - sm((u - .8) / .2)) + 1e-4)
        for o, l, q in ds:
            o.location = l + Vector((.10 * wave(t, 1, q), 0, .14 * wave(t, 1, q + .25)))
    return 96, up


def ch_aerobics():
    """Astro-Aerobics with Hayley. She has been jogging since the ice age."""
    sky([(0, '#FF5FA0'), (.10, '#C83FB0'), (.32, '#4A1F8C'), (.7, '#120A3E'), (1, '#05041E')], stars=1.4, strength=1.0, light=.7)
    def sn(n):
        x, y, z = n.sep(n.coord('Object'))
        g = n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', y, 1.35)), n.maprange(y, -4.2, 1.2, .62, .0, True))
        return {'color': '#000000', 'emit': n.ramp(n.maprange(y, -4, 4), [(0, '#FF3D8A'), (.55, '#FF9A4F'), (1, '#FFE98A')]), 'estr': 1.5, 'alpha': g}
    su_ = disk_ob(4.1, mat('sun', sn, rough=1, spec=0), 160); su_.location = (0, 16, 3.5); su_.rotation_euler = (rad(90), 0, 0)
    G = Knob()
    def gr(n):
        x, y, z = n.sep(n.coord('Object')); y2 = n.math('ADD', y, G(n))
        l = lambda v: n.maprange(n.math('ABSOLUTE', n.math('SUBTRACT', n.math('FRACT', n.math('MULTIPLY', v, 1.25)), .5)), .462, .492, 0, 1, True)
        return {'color': '#0A0628', 'emit': '#5CF0FF', 'estr': n.math('MULTIPLY', n.math('MAXIMUM', l(x), l(y2)), 3.2)}
    f = mesh_ob('fl', [(-16, -4, 0), (16, -4, 0), (16, 16, 0), (-16, 16, 0)], [(0, 1, 2, 3)], mat('gr', gr, rough=.12, coat=1), False); f.location = (0, 0, -1.92)
    for s in (-1, 1):       # neon palms
        x = s * 2.75; neon([(x, 4.5, -1.9), (x - s * .10, 4.5, -.4), (x - s * .35, 4.5, 1.5)], '#7CFFB0', .045, 6)
        for a in (-.2, .5, 1.2, 1.9, 2.7, 3.4):
            neon([(x - s * .35, 4.5, 1.5), (x - s * .35 + .6 * math.cos(a), 4.5, 1.5 + .55 * math.sin(a) + .18), (x - s * .35 + 1.15 * math.cos(a), 4.5, 1.5 + .75 * math.sin(a) - .25)], '#FF6FD8', .035, 6)
    def dancer(mod, nm, x, y, z, s, legc, shoe, warm, hip, w):
        d = person(mod, nm, (0, 0, 0), 0, 1); g = d['g']
        lm = mat('lg', color=legc, rough=.3, sss=.4, coat=.7); sh = mat('sh', color=shoe, rough=.3, coat=.7); wm = mat('wm', lambda n: {'color': n.mix(n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', n.sep(n.coord('Object'))[2], 9.0)), .5), warm, '#FFFFFF')}, rough=.95, sheen=.8)
        L = []
        for q in (-1, 1):
            o = [tube([(0, 0, .1, .15), (0, 0, -.45, .12), (0, 0, -.86, .11)], m=lm), ball((0, -.08, -.93), 1, sh, (.16, .28, .12)), tube([(0, 0, -.42, .165), (0, 0, -.60, .185), (0, 0, -.80, .175)], m=wm)]
            L.append(group(o, (q * w, .05, hip)))
        r_ = group([], (x, y, z), (0, 0, 0), s)
        for o in L + [g]:
            o.parent = r_
        return dict(root=r_, g=g, legs=L, F=Face(d), at=(x, y, z), hip=hip, w=w, d=d)
    A = dancer(cast_b, 'hayley', 0, 0, -.42, .98, '#8FE4FA', '#FF4F6A', '#FFD23F', -.62, .34)
    B = dancer(players, 'p_cubo', -1.62, 2.3, -.62, .74, '#E8C84F', '#5CE1FF', '#FF6FD8', -.82, .36)
    C = dancer(players, 'p_lava', 1.62, 2.3, -.62, .74, '#6A4A5A', '#FFD23F', '#7CFFB0', -.72, .36)
    area((-3, -5.2, 3.8), (0, 0, 0), 2.2, 640, '#FFF1F4'); area((3.6, 2.2, 2.6), (0, 0, 0), 1.8, 1000, '#FF4FA8'); area((-3.6, 2.2, 1.6), (0, 0, 0), 1.8, 900, '#4FC8FF'); area((0, -1.6, 4), (0, 2.6, 0), 2, 300, '#FFE0F0')
    camera((0, -10.6, .75), (0, 0, .42), 49)

    def up(t):
        G.set(-(.8 * 4 * t) % .8 + .8)
        for D, m, ph in ((A, 1, 0), (B, -1, 0), (C, -1, 0)):
            b = 4 * t; j = abs(math.sin(TAU * b / 1 * .5 * 2)) ** .8
            x, y, z = D['at']; side = math.sin(TAU * b * .5) * m
            D['root'].location = (x + .26 * side, y, z + .26 * j); D['root'].rotation_euler = (0, rad(7 * side), rad(-9 * side))
            q = (1 - j) ** 3 * .10; D['g'].scale = (1 + q * .7, 1 + q * .7, 1 - q)
            sp = 26 * j
            for l, s in zip(D['legs'], (-1, 1)):
                l.rotation_euler = (rad(-10 * side * s), rad(-s * sp), 0)
            D['F'].look(6 * side, 0); D['F'].blink(max(pulse(t, .36, .03), pulse(t, .86, .03)))
    return 96, up


def ch_eye():
    """Staring Contest, live. Day four thousand and fifteen."""
    world_color('#062A34', .5); backdrop('#0E6E7A', '#04141E', y=5, size=14, center=(0, 0), radius=.4, seed=4)
    PV, TW = Knob(1.0), Knob(0.0)
    def em(n):
        co = n.coord('Object'); dd = n.vmath('NORMALIZE', co); x, y, z = n.sep(dd)
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', z, z))); a = n.math('ARCTAN2', z, x)
        pv = PV(n); lo = n.math('MULTIPLY', pv, .24)       # the nebula stretches as the pupil opens
        rr = n.math('ADD', .24, n.math('MULTIPLY', n.math('DIVIDE', n.math('SUBTRACT', r, lo), n.math('SUBTRACT', .66, lo)), .42))
        sw = n.math('ADD', n.math('ADD', a, n.math('MULTIPLY', rr, 2.6)), TW(n))
        v = n.comb(n.math('MULTIPLY', n.math('COSINE', sw), n.math('ADD', rr, .35)), n.math('MULTIPLY', n.math('SINE', sw), n.math('ADD', rr, .35)), n.math('MULTIPLY', rr, .8))
        f1 = n.noise(v, 3.0, 11, .64, .9)
        fb = n.noise(n.comb(n.math('MULTIPLY', n.math('COSINE', a), 9.0), n.math('MULTIPLY', n.math('SINE', a), 9.0), n.math('MULTIPLY', rr, 1.0)), 2.0, 5, .65)
        tt = n.math('ADD', n.math('MULTIPLY', f1, .75), n.math('MULTIPLY', fb, .32))
        col = n.ramp(tt, [(.30, '#08142E'), (.42, '#0E6E8C'), (.52, '#2FE0C8'), (.62, '#FFD27A'), (.74, '#FF6A3C'), (.88, '#E83F8C')])
        col = n.mix(n.math('MULTIPLY', n.maprange(rr, .26, .46, 1, 0, True), .85), col, '#FFF0B8')
        vv = n.voronoi(co, 24); c = n.sep(n.voronoi(co, 24, out='Color'))
        st = n.math('MULTIPLY', n.math('LESS_THAN', vv, n.math('ADD', .035, n.math('MULTIPLY', n.math('POWER', c[0], 6.0), .14))), n.math('GREATER_THAN', c[1], .35))
        R = .66; ins = n.maprange(r, R - .010, R + .010, 1, 0, True); rg = n.maprange(r, R * .86, R, 0, .85, True)
        pup = n.maprange(rr, .232, .250, 1, 0, True); ic = n.mix(rg, col, '#04030C')
        vein = n.noise(co, 5, 10, .7, 2.0); vm = n.math('MULTIPLY', n.maprange(n.math('ABSOLUTE', n.math('SUBTRACT', vein, .5)), 0, .012, 1, 0, True), n.maprange(r, .72, .98, 0, .62, True))
        c0 = n.mix(pup, n.mix(ins, n.mix(vm, '#FFFDF8', '#FF8A8A'), ic), '#020106')
        e = n.mix(pup, n.mix(ins, '#000000', ic), n.mix(st, '#010108', '#FFFFFF'))
        return {'color': c0, 'emit': e, 'estr': n.math('ADD', .60, n.math('MULTIPLY', n.math('MULTIPLY', st, pup), 2.0))}
    B = ball((0, 0, 0), .98, mat('neb', em, rough=.08, coat=1, coatr=0.0, spec=.5, sss=.08, sscale=.05), seg=192)
    co_ = ball((0, -.43, 0), .64, thin('#FFFFFF', .8, .3), (1, .92, 1), seg=128); co_.visible_shadow = False
    sk = skin('#1FB8A8', '#0E6E8C', rough=.34, sss=.45, coat=.5, spots='#5FF0D0', spot_scale=2.6, bump=.14)
    L = eye((0, 0, 0), .985, (0, -1, 0), None, sk, top=46, bottom=54, thick=.13, iris='#ffffff'); bpy.data.objects.remove(L[0]); L = L[1:]; F = Face(L)
    lm = mat('la', color='#0A0F2E', rough=.35, coat=.5); lash = []
    for i in range(11):
        th = rad(22 + 136 * i / 10); ph = rad(46); R = 1.10
        q = Vector((R * math.cos(th), -R * math.sin(th) * math.cos(ph), R * math.sin(th) * math.sin(ph))); o = Vector((math.cos(th) * .55, -.62, .95)).normalized()
        lash.append(tube([tuple(q) + (.034,), tuple(q + o * .20 + Vector((0, 0, .02))) + (.025,), tuple(q + o * .38 + Vector((math.cos(th) * .06, .04, .16))) + (.004,)], m=lm, k=8, seg=10))
    LG = pivot(lash, (0, 0, 0))
    # skin all around, with folds
    sk2 = skin('#1FA89A', '#0A5A78', rough=.36, sss=.45, coat=.45, spots='#5FF0D0', spot_scale=2.2, bump=.16)
    torus((0, .30, 0), 1.98, .92, sk2, (90, 0, 0), seg=160, rseg=48, scale=(1, 1, 1)); torus((0, -.12, .06), 1.22, .15, sk2, (84, 0, 0), seg=140, rseg=24); torus((0, .02, -.05), 1.42, .20, sk2, (97, 0, 0), seg=140, rseg=24)
    fr = [(ball((r_.uniform(-1.9, 1.9), r_.uniform(-1.3, -.7), r_.uniform(-2.2, 2.2)), r_.uniform(.02, .07), mat('fk', color='#8FFFE0', rough=.3, coat=.5, sss=.4), seg=14), 0) for r_ in [random.Random(4)] for _ in range(0)]
    area((-2.2, -4.6, 3.2), (0, 0, 0), 1.8, 330, '#FFF1E0'); area((2.6, -2.8, -1.8), (0, 0, 0), 1.6, 150, '#FF8FD0'); area((2.4, -1.0, 2.8), (0, 0, 0), 1.2, 260, '#7FE8FF')
    cam_ = camera((0, -6.6, 0), (0, 0, 0), 50)

    def up(t):
        PV.set(1.0 + .32 * wave(t, 1) - .22 * pulse(t, .12, .10)); TW.set(.55 * wave(t, 1, .1))
        jit = .35 * wave(t, 23) + .25 * wave(t, 37)
        yaw = key(t, [(0, 0), (.30, 0), (.33, 9), (.44, 9), (.47, -8), (.58, -8), (.61, 0), (1, 0)]); pit = key(t, [(0, 0), (.30, 0), (.33, 3), (.44, 3), (.47, -2), (.58, -2), (.61, 0), (1, 0)])
        for o in (B, co_):
            o.rotation_euler = (rad(-pit + .12 * jit), 0, rad(yaw + jit * .3))
        co_.location = Matrix.Rotation(rad(yaw), 3, 'Z') @ Matrix.Rotation(rad(-pit), 3, 'X') @ Vector((0, -.43, 0))
        k = -.10 * pulse(t, .52, .16) + .20 * key(t, [(0, 0), (.62, 0), (.82, 1), (.90, 1), (.95, 0), (1, 0)]) + .86 * pulse(t, .925, .035)
        F.blink(k); LG.rotation_euler = (rad(51 * k), 0, 0)
        z = 1 - .05 * wave(t, 1, -.2); cam_.location = (0, -6.6 * z, 0)
    return 120, up


def ch_remote():
    """You are not supposed to have this channel."""
    world_color('#07040F', .4)
    SD, BR = Knob(0.0), Knob(0.0)
    def snow(n):
        x, y, z = n.sep(n.coord('Object')); w = n.new('ShaderNodeTexWhiteNoise', noise_dimensions='4D') if False else n.new('ShaderNodeTexWhiteNoise')
        n.links.new(n.comb(n.math('FLOOR', n.math('MULTIPLY', x, 26.0)), n.math('FLOOR', n.math('MULTIPLY', z, 26.0)), SD(n)), w.inputs['Vector'])
        v = n.math('POWER', w.outputs[0], 1.8)
        ln = n.maprange(n.math('SINE', n.math('MULTIPLY', z, 58.0)), -1, 1, .72, 1.05)
        roll = n.maprange(n.math('ABSOLUTE', n.math('SUBTRACT', n.math('FRACT', n.math('ADD', n.math('MULTIPLY', z, .13), n.math('MULTIPLY', SD(n), .021))), .5)), 0, .09, 1.7, 1.0, True)
        sn = n.mix(v, '#0A0720', '#B8A8FF')
        cols = ['#F4F4F4', '#F4E23A', '#3AE8F0', '#3AE85A', '#F03AE8', '#F03A3A', '#3A4AF0']
        bar = n.ramp(n.maprange(x, -2.5, 2.5), [(i / 7, c) for i, c in enumerate(cols)], 'CONSTANT')
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', z, z)))
        return {'color': '#000000', 'emit': n.mix(BR(n), sn, bar), 'estr': n.math('MULTIPLY', n.math('MULTIPLY', ln, roll), n.maprange(r, .5, 6.5, .62, .12, True))}
    s = mesh_ob('snow', [(-8, 0, -8), (8, 0, -8), (8, 0, 8), (-8, 0, 8)], [(0, 1, 2, 3)], mat('snow', snow, rough=1, spec=0), False); s.location = (0, 3.4, .5)
    box((0, 0, -3.05), (14, 9, .1), mat('fl', color='#0A0714', rough=.06, coat=1), 0)
    d = cast_c.remote(); root = d['root']; E0 = root.rotation_euler.copy(); sh = [(o, o.location.copy(), o.rotation_euler.copy(), i * .137) for i, o in enumerate(d['shards'])]
    btn = d['btn'][0]; b0 = btn.location.copy(); root.scale = (1.12,) * 3
    lt = point((0, -1.5, 1.2), 40, '#FF3D6A', .2)
    area((-3, -4.6, 3.6), (0, 0, .4), 1.8, 480, '#E8F0FF'); area((3.2, 1.8, 2.6), (0, 0, .4), 1.6, 900, '#FF3D81'); area((-3.2, 1.8, .4), (0, 0, .4), 1.6, 900, '#5CE1FF')
    camera((0, -10.2, .8), (0, 0, .5), 50)

    def up(t):
        f = int(round(t * 96)); SD.set(float((f * 7) % 96) + .5)
        on = max(1.0 if .30 <= t < .375 else 0, 1.0 if .72 <= t < .76 else 0, 1.0 if .80 <= t < .86 else 0); BR.set(on)
        root.location = (0, 0, .55 + .10 * wave(t, 1)); root.rotation_euler = (E0.x + rad(6 * wave(t, 1, .2)), E0.y + rad(-8 + 9 * wave(t, 1)), E0.z + rad(-22 + 26 * wave(t, 1, .1)))
        pr = max(pulse(t, .30, .045), pulse(t, .72, .03), pulse(t, .80, .03)); btn.location = b0 + Vector((0, .05 * pr, 0)); lt.data.energy = 30 + 240 * pr
        for o, l, e, p in sh:
            a = TAU * (.25 * wave(t, 1, p) * .25); c, q = math.cos(a), math.sin(a); o.location = (l.x * c - l.z * q, l.y, l.x * q + l.z * c + .5); o.rotation_euler = (e.x, e.y, e.z + TAU * t * (1 if p * 7 % 1 > .5 else -1))
    return 96, up


def ch_ride():
    """The 8:15 to Last Week, live from the front of the train."""
    world_color('#120A2E', .5)
    LP, R, S, K_ = 10.0, 2.1, 72, 150; T_ = Knob(0.0)
    vs, fs, at = [], [], []
    for i in range(K_ + 1):
        y = -3 + 46 * (i / K_) ** 1.15
        for j in range(S):
            a = TAU * j / S; vs.append((R * math.cos(a), y, R * math.sin(a))); at.append((math.cos(a), math.sin(a), y))
    for i in range(K_):
        for j in range(S):
            fs.append((i * S + j, (i + 1) * S + j, (i + 1) * S + (j + 1) % S, i * S + (j + 1) % S))
    def tn(n):
        q = n.new('ShaderNodeAttribute', attribute_name='tn'); c, s, l = n.sep(q.outputs['Vector'])
        ph = n.math('MULTIPLY', n.math('ADD', n.math('DIVIDE', l, LP), T_(n)), TAU)
        cp, sp = n.math('COSINE', ph), n.math('SINE', ph)
        # twist the walls once per period so the pattern corkscrews
        c2 = n.math('SUBTRACT', n.math('MULTIPLY', c, cp), n.math('MULTIPLY', s, sp)); s2 = n.math('ADD', n.math('MULTIPLY', c, sp), n.math('MULTIPLY', s, cp))
        f1 = n.noise(n.comb(n.math('MULTIPLY', c2, 1.6), n.math('MULTIPLY', s2, 1.6), n.math('MULTIPLY', cp, .8)), 1.5, 9, .62, .7, w=n.math('MULTIPLY', sp, .8))
        f2 = n.noise(n.comb(n.math('MULTIPLY', c2, 7.0), n.math('MULTIPLY', s2, 7.0), n.math('MULTIPLY', cp, .9)), 1.6, 6, .6, .2, w=n.math('MULTIPLY', sp, .9))
        t = n.math('ADD', n.math('MULTIPLY', f1, .72), n.math('MULTIPLY', f2, .30))
        col = n.ramp(t, [(.33, '#0A0838'), (.44, '#3A1FB8'), (.52, '#C83FD0'), (.60, '#FF7A6A'), (.68, '#FFD27A'), (.80, '#FFFFFF')])
        fr = n.math('ABSOLUTE', n.math('SUBTRACT', n.math('FRACT', n.math('MULTIPLY', n.math('ADD', n.math('DIVIDE', l, LP), T_(n)), 4.0)), .5))
        rg = n.maprange(fr, .478, .490, 0, 1, True)
        e = n.mix(rg, col, '#8FF4FF')
        k = n.math('ADD', n.maprange(l, 0, 40, .75, 2.6, True), n.math('MULTIPLY', rg, 3.0))
        return {'color': '#000000', 'emit': e, 'estr': k}
    tb = mesh_ob('tun', vs, fs, mat('tn', tn, rough=.4)); A_ = tb.data.attributes.new('tn', 'FLOAT_VECTOR', 'POINT'); A_.data.foreach_set('vector', np.array(at, dtype=np.float32).reshape(-1))
    P0 = np.array(vs); Y = P0[:, 1]
    end = disk_ob(3.2, glow('#FFF6E0', 5)); end.rotation_euler = (rad(90), 0, 0)
    def bend(y, t):
        q = np.clip(y / 40.0, 0, 1.2); return 3.4 * q ** 1.7 * np.sin(TAU * t + 1.4 * q), 2.4 * q ** 1.7 * np.cos(TAU * t + 2.0 * q + .6)
    # what passes by
    wh = mat('w', color='#FFFFFF', rough=.35, coat=.5, emit='#FFFFFF', estr=.12); ink = mat('i', color='#1B1440', rough=.4); IT = []; r = random.Random(12)
    def sign(s_, c):
        return group([box((0, 0, 0), (1.25, .06, .42), mat('sg', color=c, rough=.3, coat=.7, emit=c, estr=.25), .05), text(s_, (0, -.045, 0), .19, wh, (90, 0, 0), .006)])
    mk = [lambda: sign('LAST WEEK', '#1FA87A'), lambda: group([box((0, 0, 0), (.62, .26, .46), mat('sc', color='#FF7A45', rough=.4, coat=.5), .07), tube([(-.10, 0, .23, .02), (-.08, 0, .34, .02), (.08, 0, .34, .02), (.10, 0, .23, .02)], m=metal())]), lambda: sign('SORRY', '#E8323F'),
          lambda: group([torus((0, 0, 0), .34, .05, metal('#FFC54A', .2), (90, 0, 0), seg=60), cyl((0, 0, 0), .33, .05, wh, (90, 0, 0), bevel=.01), box((0, -.05, .10), (.035, .02, .24), ink, .004), box((.08, -.05, 0), (.18, .02, .035), ink, .004)]), lambda: group([o for o in every(players.p_ghost()) if o.parent is None], scale=.42),
          lambda: sign('NOT YET', '#8F5CFF'), lambda: group([torus((0, 0, 0), .30, .13, mat('dn', color='#E8A860', rough=.5, sss=.3), (70, 0, 0)), torus((0, -.03, .03), .30, .135, mat('ic', color='#FF6FB5', rough=.2, coat=1), (70, 0, 0), scale=(1, 1, .8))]), lambda: sign('GOOSE XING', '#2B6EE8')]
    for i, m_ in enumerate(mk):
        IT.append((m_(), i / 8, TAU * (.12 + i * .381966), r.choice((-1, 1)), i in (0, 2, 5, 7), 1.0 if i != 4 else .42))
    # dashboard, with company
    ds = fuse([box((0, 0, -.86), (3.0, .9, .62), bevel=.2)], mat('ds', color='#1E2A6E', rough=.25, coat=.8), voxel=.05, smooth=4); DB = [ds]
    for x, c in ((-.42, '#5CE1FF'), (.42, '#FFC24F')):
        DB += [cyl((x, -.44, -.70), .17, .05, mat('dl', color='#FFFFFF', rough=.3, coat=1, emit=c, estr=.55), (78, 0, 0), bevel=.01), torus((x, -.46, -.70), .175, .022, metal('#FFC54A', .2), (78, 0, 0), seg=48)]
    nd = [group([box((0, 0, .055), (.018, .012, .13), ink, .003)], (x, -.475, -.70), (-12, 0, 0)) for x in (-.42, .42)]
    bobble = person(players, 'p_blip', (0, -.05, -.30), 0, .20); BF = Face(bobble); spr = torus((0, -.05, -.52), .07, .018, metal(), seg=30, rseg=8)
    dash = group([o for o in DB + nd + [bobble['g'], spr] if o.parent is None], (0, 0, 0)); dash.location = (0, .1, .10)
    area((0, -2.6, 1.6), (0, .2, -.5), 1.0, 26, '#FFE9D0', shine=False); area((0, 3.0, 1.2), (0, 0, -.4), 1.6, 60, '#FF9AD0', shine=False)
    camera((0, -2.55, .02), (0, 10, -.10), 30)

    def up(t):
        T_.set(t)
        bx, bz = bend(Y, t); Q = P0.copy(); Q[:, 0] += bx; Q[:, 2] += bz; tb.data.vertices.foreach_set('co', Q.reshape(-1).astype(np.float32)); tb.data.update()
        ex, ez = bend(np.array([43.0]), t); end.location = (float(ex[0]), 42.5, float(ez[0]))
        for g, p, a, k, sg, s0 in IT:
            u = (p + t) % 1; y = 41 - 44 * u; cx, cz = bend(np.array([y]), t); a2 = a + 1.1 * k * u; rr = 1.28
            g.location = (float(cx[0]) + rr * math.cos(a2), y, float(cz[0]) + rr * math.sin(a2) * .9 + .15); g.rotation_euler = (0, rad(10 * wave(u, 2)), rad(12 * wave(u, 1))) if sg else (TAU * k * u, .4, TAU * k * u * 1.0)
            s = s0 * sm(u / .08); g.scale = (s, s, s)
        for i, q in enumerate(nd):
            q.rotation_euler = (rad(-12), rad((-60, 50)[i] + 46 * wave(t, 3 + i, .2) + 10 * wave(t, 11)), 0)
        bobble['g'].location = (.02 * wave(t, 6), -.05, -.30 + .012 * abs(wave(t, 8))); bobble['g'].rotation_euler = (rad(9 * wave(t, 8)), rad(11 * wave(t, 6, .2)), rad(6 * wave(t, 2))); BF.blink(max(pulse(t, .3, .03), pulse(t, .8, .03)))
        dash.location = (.01 * wave(t, 7), .1, .10 + .008 * wave(t, 16)); dash.rotation_euler = (0, rad(1.6 * wave(t, 1)), 0)
    return 96, up


def ch_sputter():
    """Little Sputter, live from low orbit."""
    world_space('#1E3AA8', '#8C3FA8', '#FFB08A', base='#03040E', strength=.85, stars=1.7, seed=23.0, scale=1.0, light=.4)
    def night(n):
        co = n.coord('Object'); h = n.noise(co, 1.5, 12, .62, .6); land = n.maprange(h, .50, .53, 0, 1, True)
        v = n.voronoi(co, 60); cc = n.sep(n.voronoi(co, 60, out='Color')); cl = n.maprange(n.noise(co, 5.0, 8, .7), .52, .66, 0, 1, True)
        li = n.math('MULTIPLY', n.math('MULTIPLY', n.maprange(v, .05, .20, 1, 0, True), n.math('GREATER_THAN', cc[0], .35)), n.math('MULTIPLY', cl, land))
        w = n.maprange(n.noise(n.mapping(co, (1, 1, 2.2)), 3.2, 12, .66, 1.3), .52, .72, 0, 1, True)
        col = n.mix(w, n.mix(land, '#0E2F7A', '#1E5A4A'), '#A8C0F0')
        return {'color': col, 'emit': '#FFC46A', 'estr': n.math('MULTIPLY', li, 7.0), 'normal': n.bump(h, .4, .08)}
    E = ball((1.5, 15, -14.6), 13.6, mat('earth', night, rough=.6, coat=.2), seg=256)
    def at(n):
        fc = n.facing(.5); g = n.new('ShaderNodeNewGeometry'); d_ = n.vmath('DOT_PRODUCT', g.outputs['Normal'], tuple(Vector((-.75, .55, .55)).normalized()), out='Value')
        lit = n.maprange(d_, -.55, .85, .10, 1, True); k = n.math('MULTIPLY', n.maprange(fc, .52, .86, 0, 1, True), n.maprange(fc, .88, 1.0, 1, 0, True))
        return {'color': '#000000', 'emit': n.ramp(lit, [(0, '#2F6EFF'), (.5, '#7FD0FF'), (.85, '#FFE0B0'), (1, '#FFFFFF')]), 'estr': n.math('MULTIPLY', lit, 3.4), 'alpha': k}
    a_ = ball((1.5, 15, -14.6), 13.95, mat('atm', at, rough=1, spec=0), seg=256); a_.visible_shadow = False
    SN = ball((-5.6, 26, 1.0), .55, glow('#FFF6E0', 60)); hl = disk_ob(4.2, mat('hal', lambda n: {'color': '#000000', 'emit': '#FFC890', 'estr': 1.6, 'alpha': n.math('POWER', n.maprange(n.vmath('LENGTH', n.coord('Object'), out='Value'), 0, 4.2, 1, 0, True), 3.0)}, rough=1, spec=0)); hl.rotation_euler = (rad(90), 0, 0); hl.location = (-5.6, 25.5, 1.0)
    d = cast_c.sputter(); root = d['root']; E0 = root.rotation_euler.copy(); F = Face(d); led = next(o for o in d['all'] if o.type == 'MESH' and len(o.data.materials) and o.data.materials[0].name.startswith('glow'))
    pf = d['all'][-1]
    pap = [box((0, 0, 0), (.30, .008, .40), mat('pp', color='#FFF6E4', rough=.8), .004) for _ in range(3)] 
    ms = [(o, o.location.copy(), i * .171) for i, o in enumerate(dust(60, ((-3, 3), (-2, 5), (-2, 4)), '#FFFFFF', .010, 8, 9))]
    sun((.62, -.72, -.10), 3.0, '#FFD9A8', .6); area((-3.2, -5, 3.4), (0, 0, 1), 2.4, 330, '#B8D0FF'); area((3.4, -2.5, -1.4), (0, 0, .8), 2.6, 210, '#5C9CFF'); area((-3.6, 3.4, 1.4), (0, 0, 1), 1.4, 900, '#FFC890')
    camera((0, -11.8, .75), (0, 0, .45), 50)

    def up(t):
        root.location = (.05 * wave(t, 1, .1), 0, 1.12 + .10 * wave(t, 1)); root.scale = (1.06,) * 3; root.rotation_euler = (E0.x + rad(3 * wave(t, 1, .3)), E0.y + rad(5 * wave(t, 1, .1)), E0.z + rad(7 * wave(t, 1, .2)))
        F.look(9 * wave(t, 1, .4), -4 + 6 * wave(t, 1)); F.blink(max(pulse(t, .30, .035), pulse(t, .36, .03), pulse(t, .82, .035)))
        grow(led, 1.25 if (t * 5) % 1 < .3 else .5)
        for o, p, dx, dy in ((pap[0], .0, .2, 0), (pap[1], .34, -.1, .4), (pap[2], .67, .1, .2)):
            u = (t + p) % 1; k = sm(u / .08) * (1 - sm((u - .85) / .15)) + 1e-4; o.location = (.75 + dx + 1.9 * u, -.9 + dy, .35 + 2.7 * u); o.rotation_euler = (TAU * u + p, TAU * u * .5, .6 + u * 2); o.scale = (k, k, k)
        for o, l, p in ms:
            q = (.5 + .5 * wave(t, 1, p)) + .15; o.scale = (o.scale[0],) * 3; o.location = l + Vector((.04 * wave(t, 1, p), 0, .05 * wave(t, 1, p + .3)))
        grow(hl, 1 + .06 * wave(t, 1, .6))
    return 120, up


def ch_whale():
    """Slow Television presents: Whale."""
    d = scenes_a.whale(); b, g = d['body'], d['g']; F = Face(d['eyes']); b['live'] = 1
    P0 = np.empty(len(b.data.vertices) * 3, dtype=np.float32); b.data.vertices.foreach_get('co', P0); P0 = P0.reshape(-1, 3); X = P0[:, 0]
    amp = .20 * np.clip((X + 2.2) / 6.2, 0, 1.2) ** 1.6
    fin = np.clip((np.abs(P0[:, 1]) - .85) / 1.4, 0, 1) * (X < .6)
    G0 = g.location.copy(); R0 = g.rotation_euler.copy(); c0 = d['calf'].location.copy()
    wh_ = [float(x) for x in os.environ.get('WH', '-6.8,-12.0,1.2,.1,0,.5,39').split(',')]
    cam_ = camera(tuple(wh_[:3]), tuple(wh_[3:6]), wh_[6])
    C0 = Vector(wh_[:3]); L0 = Vector(wh_[3:6])

    def up(t):
        Q = P0.copy(); Q[:, 2] += amp * np.sin(1.05 * X - TAU * t) + .42 * fin ** 1.3 * math.sin(TAU * t + .9)
        b.data.vertices.foreach_set('co', Q.reshape(-1)); b.data.update()
        g.location = G0 + Vector((0, 0, .12 * wave(t, 1, .1))); g.rotation_euler = (R0.x + rad(2.5 * wave(t, 1, .2)), R0.y + rad(2 * wave(t, 1)), R0.z)
        d['calf'].location = c0 + Vector((.15 * wave(t, 1, .3), 0, .16 * wave(t, 1, .55)))
        F.blink(max(pulse(t, .45, .045), pulse(t, .54, .04)))
        c = C0 + Vector((.55 * wave(t, 1, -.25), 0, .12 * wave(t, 1))); cam_.location = c; cam_.rotation_euler = (L0 - c).to_track_quat('-Z', 'Y').to_euler()
    return 120, up


if __name__ == '__main__':
    a = argv()
    hold = 'E:/ClaudeWork/airplane-mode/space/hold'      # another job of mine wants the graphics card for a moment (tallfinals.py)
    if os.path.exists(hold) and 'space/frames' in a[0]:
        open(hold[:-4] + 'held', 'w').close()
        while os.path.exists(hold):
            time.sleep(1)
        os.remove(hold[:-4] + 'held')
    out, w, h, samples, when = a[0], int(a[1]), int(a[2]), int(a[3]), a[4]
    for name in a[5:]:
        try:
            t0 = time.time(); clear(); random.seed(7); setup(w, h, samples)
            bpy.context.scene.cycles.seed = 3
            frames, up = globals()['ch_' + name]()
            up(0.0); n_ = settle(); bpy.context.scene.cycles.debug_bvh_type = os.environ.get('BVH', 'DYNAMIC_BVH')
            print('AM_BUILT %s %.1fs %d frames, %d shapes from %d meshes' % (name, time.time() - t0, frames, n_[0], n_[1]), flush=True)
            os.makedirs(os.path.join(out, name), exist_ok=True)
            step = {'all': (0, 1), 'even': (0, 2), 'odd': (1, 2)}.get(when)
            if os.environ.get('DN') != 'hq':      # clean at this size, and half the time of the best setting
                bpy.context.scene.cycles.denoising_prefilter = 'FAST'; bpy.context.scene.cycles.denoising_quality = 'BALANCED'
            todo = [(i, i / frames) for i in range(step[0], frames, step[1])] if step else [(int(round(float(x) * frames)), float(x)) for x in when.split(',')]
            t1 = time.time(); k = 0
            for i, t in todo:
                p = os.path.join(out, name, '%03d.png' % i)
                if step and os.path.exists(p) and os.path.getsize(p) > 1000:
                    continue
                up(t); bpy.context.view_layer.update()
                bpy.context.scene.render.filepath = p
                t2 = time.time(); bpy.ops.render.render(write_still=True); k += 1; last = time.time() - t2
            print('AM_DONE %s %d frames %.2fs each, last %.2fs' % (name, k, (time.time() - t1) / max(1, k), last if k else 0), flush=True)
        except Exception:
            print('AM_FAIL', name, flush=True)
            traceback.print_exc()
