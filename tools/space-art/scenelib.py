# Bigger building blocks for scenes: land, planets, black holes, crystals, trees, neon.
from amlib import *
from cast_c import text, plate, swirl, disk_ob, foil


# ---------- numbers ----------
def vnoise(x, y, seed=0):
    xi, yi = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64)
    xf, yf = x - xi, y - yi
    u, v = xf * xf * (3 - 2 * xf), yf * yf * (3 - 2 * yf)

    def h(a, b):
        n = (a * 374761393 + b * 668265263 + seed * 1442695041) & 0xFFFFFFFF
        n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
        return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0
    return (h(xi, yi) * (1 - u) + h(xi + 1, yi) * u) * (1 - v) + (h(xi, yi + 1) * (1 - u) + h(xi + 1, yi + 1) * u) * v


def fbm(x, y, octaves=5, seed=0, gain=.5):
    s, a, t = 0, 1.0, 0
    for i in range(octaves):
        s = s + a * vnoise(x, y, seed + i * 17)
        t += a
        a *= gain
        x, y = x * 2.03 + 3.1, y * 2.03 + 1.7
    return s / t


def terrain(w, d, res, h, m, loc=(0, 0, 0)):
    nx, ny = res, max(2, int(res * d / w))
    X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, nx) + loc[0], np.linspace(-d / 2, d / 2, ny) + loc[1])
    Z = h(X, Y) + loc[2]
    co = np.stack([X, Y, Z], -1).reshape(-1, 3).astype(np.float32)
    i = np.arange((ny - 1) * nx).reshape(ny - 1, nx)[:, :-1].reshape(-1)
    quads = np.stack([i, i + 1, i + nx + 1, i + nx], 1).astype(np.int32)
    me = bpy.data.meshes.new('land')
    me.vertices.add(len(co)); me.vertices.foreach_set('co', co.reshape(-1))
    me.loops.add(quads.size); me.loops.foreach_set('vertex_index', quads.reshape(-1))
    me.polygons.add(len(quads)); me.polygons.foreach_set('loop_start', np.arange(0, quads.size, 4, dtype=np.int32))
    me.polygons.foreach_set('use_smooth', [True] * len(quads))
    me.update(calc_edges=True); me.validate()
    me.materials.append(m)
    return link(bpy.data.objects.new('land', me))


def copy(ob, loc=None, scale=None, rot=None):
    o = ob.copy()
    link(o)
    if loc is not None:
        o.location = loc
    if scale is not None:
        o.scale = scale if hasattr(scale, '__len__') else (scale,) * 3
    if rot is not None:
        o.rotation_mode = 'XYZ'
        o.rotation_euler = tuple(rad(a) for a in rot)
    return o


def group(obs, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0):
    """Put finished objects under one handle and place it."""
    r = empty()
    bpy.context.view_layer.update()
    for o in obs:
        if o is not None and o.parent is None:
            o.parent = r
    r.location = loc
    r.rotation_euler = tuple(rad(a) for a in rot)
    r.scale = (scale,) * 3
    return r


# ---------- sky ----------
def planet(loc, r, cols=('#F2C28A', '#D9743F', '#FFE9C8'), kind='gas', atmo='#FFC89A', tilt=(20, 0, 0), ring=None, seed=0.0, sun_dir=(-.6, -.6, .5), rough=.8, bands=3.2, glow_s=1.0, emit=0.0, seg=128):
    def f(n):
        co = n.coord('Object')
        x, y, z = n.sep(co)
        if kind == 'gas':
            w = n.noise(n.mapping(co, (1.2, 1.2, 5.0), (seed, seed, seed)), 1.6, 9, .62, .8)
            w2 = n.noise(n.mapping(co, (2.2, 2.2, 11.0), (seed + 3, 0, seed)), 2.6, 9, .6, 1.4)
            t = n.noise(n.comb(seed, 0.0, n.math('ADD', n.math('MULTIPLY', z, bands), n.math('ADD', n.math('MULTIPLY', w, .55), n.math('MULTIPLY', w2, .22)))), 1.7, 5, .7)
            col = n.ramp(t, [(.28, cols[1]), (.42, cols[0]), (.52, cols[2]), (.62, cols[0]), (.75, cols[1])])
            out = {'color': col}
        else:
            v = n.mapping(co, (1, 1, 1), (seed, seed * 2, seed * .7))
            h = n.noise(v, 1.7, 12, .60, .5)
            land = n.maprange(h, .50, .515, 0, 1, True)
            lc = n.ramp(h, [(.50, cols[1]), (.62, cols[2]), (.72, '#FFFFFF')])
            cl = n.maprange(n.noise(n.mapping(co, (1, 1, 1.8), (seed + 7, 2, 1)), 2.1, 11, .66, 1.2), .54, .68, 0, 1, True)
            col = n.mix(land, cols[0], lc)
            out = {'color': n.mix(cl, col, '#FFFFFF'), 'normal': n.bump(n.math('ADD', n.math('MULTIPLY', h, land), n.math('MULTIPLY', cl, .1)), .5, .12)}
        if emit:
            out['emit'] = out['color']; out['estr'] = emit
        return out
    p = ball(loc, r, mat('planet', f, rough=rough), rot=tilt, seg=seg)
    out = [p]
    if atmo:
        def a(n):
            fc = n.facing(.5)
            g = n.new('ShaderNodeNewGeometry')
            d = n.vmath('DOT_PRODUCT', g.outputs['Normal'], tuple(Vector(sun_dir).normalized()), out='Value')
            lit = n.maprange(d, -.35, .55, 0, 1, True)
            k = n.math('MULTIPLY', n.maprange(fc, .30, .74, 0, 1, True), n.maprange(fc, .74, 1.0, 1, 0, True))
            return {'color': '#000000', 'emit': atmo, 'estr': n.math('MULTIPLY', lit, 1.6 * glow_s), 'alpha': n.math('MULTIPLY', n.math('MULTIPLY', k, lit), .95)}
        s = ball(loc, r * 1.035, mat('atmo', a, rough=1, spec=0), seg=seg)
        s.visible_shadow = False
        out.append(s)
    if ring:
        out.append(ringdisk(loc, r * ring.get('a', 1.35), r * ring.get('b', 2.3), ring.get('cols', ('#E8C89A', '#8A6A5A', '#FFF1D8')), rot=ring.get('rot', (68, 0, 20)), seed=seed, dens=ring.get('dens', 1.0)))
    return out


def ringdisk(loc, r0, r1, cols=('#E8C89A', '#8A6A5A', '#FFF1D8'), rot=(70, 0, 20), seed=0.0, dens=1.0, seg=256, rings=14, lines=26.0, emit=.0):
    vs, fs = [], []
    for i in range(rings + 1):
        r = r0 + (r1 - r0) * i / rings
        for j in range(seg):
            a = TAU * j / seg
            vs.append((r * math.cos(a), r * math.sin(a), 0))
    for i in range(rings):
        for j in range(seg):
            fs.append((i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j))

    def f(n):
        x, y, z = n.sep(n.coord('Object'))
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
        t = n.maprange(r, r0, r1, 0, 1)
        s = n.noise(n.comb(n.math('MULTIPLY', t, lines), seed, 0.0), 1.0, 8, .72)
        s2 = n.noise(n.comb(n.math('MULTIPLY', t, lines * .22), seed + 4, 0.0), 1.0, 4, .6)
        col = n.ramp(n.math('ADD', n.math('MULTIPLY', s, .6), n.math('MULTIPLY', s2, .4)), [(.32, cols[1]), (.5, cols[0]), (.66, cols[2])])
        al = n.math('MULTIPLY', n.maprange(s, .30, .55, .12, 1, True), n.math('MULTIPLY', n.maprange(t, 0, .06, 0, 1, True), n.maprange(t, .90, 1.0, 1, 0, True)))
        gap = n.maprange(n.math('ABSOLUTE', n.math('SUBTRACT', t, .62)), .012, .03, .08, 1, True)
        out = {'color': col, 'alpha': n.math('MULTIPLY', n.math('MULTIPLY', al, gap), dens)}
        if emit:
            out['emit'] = col; out['estr'] = emit
        return out
    o = mesh_ob('ring', vs, fs, mat('ring', f, rough=.8, sss=.0))
    o.location = loc
    o.rotation_euler = tuple(rad(a) for a in rot)
    return o


def blackhole(loc=(0, 0, 0), R=1.0, tilt=(14, -9, 0), power=1.0, face=0.0, outer=2.7, spin=None, hue=0, warm=True):
    """A black sphere, a burning disk with one side brighter, and the light bent up and over it."""
    A = ['#FFF6DC', '#FFD27A', '#FF8A3C', '#D93A5E', '#5A1F6E'] if warm else ['#FFFFFF', '#C8F4FF', '#5CC8FF', '#5A5CFF', '#4A1F8E']
    void = mat('void', color='#000000', rough=1.0, spec=0.0)
    root = empty()
    b = ball((0, 0, 0), .82, void, seg=96)

    def disk(n):
        x, y, z = n.sep(n.coord('Object'))
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
        a = n.math('ARCTAN2', y, x)
        sw = n.math('ADD', a, n.math('DIVIDE', 3.6, r))
        if spin is not None:
            sw = n.math('ADD', sw, spin(n) if callable(spin) else spin)
        v = n.comb(n.math('MULTIPLY', n.math('COSINE', sw), 1.4), n.math('MULTIPLY', n.math('SINE', sw), 1.4), n.math('MULTIPLY', r, 5.0))
        s = n.noise(v, 2.4, 11, .64)
        t = n.maprange(r, 1.0, outer, 0, 1)
        hot = n.ramp(t, [(0, A[0]), (.14, A[1]), (.40, A[2]), (.72, A[3]), (1, A[4])])
        edge = n.math('MULTIPLY', n.maprange(r, .98, 1.08, 0, 1, True), n.maprange(r, outer * .68, outer, 1, 0, True))
        den = n.math('MULTIPLY', edge, n.maprange(s, .34, .66, .06, 1, True))
        return {'color': '#000000', 'emit': hot, 'estr': n.math('MULTIPLY', n.math('MULTIPLY', n.maprange(r, 1.0, outer, 8.0, 1.1), n.maprange(x, -outer, outer, 1.8, .5)), power), 'alpha': den}

    def halo(n):
        x, y, z = n.sep(n.coord('Object'))
        r = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', y, y)))
        a = n.math('ARCTAN2', y, x)
        if spin is not None:
            a = n.math('ADD', a, spin(n) if callable(spin) else spin)
        s = n.noise(n.comb(n.math('MULTIPLY', n.math('COSINE', a), 2.0), n.math('MULTIPLY', n.math('SINE', a), 2.0), n.math('MULTIPLY', r, 9.0)), 2.6, 9, .62)
        band = n.math('MULTIPLY', n.maprange(r, .835, .875, 0, 1, True), n.maprange(r, .90, 1.24, 1, 0, True))
        return {'color': '#000000', 'emit': n.ramp(n.maprange(r, .84, 1.18, 0, 1), [(0, A[0]), (.3, A[1]), (.7, A[2]), (1, A[3])]), 'estr': n.math('MULTIPLY', n.maprange(r, .84, 1.1, 10.0, 1.3), power), 'alpha': n.math('MULTIPLY', band, n.maprange(s, .3, .7, .25, 1, True))}

    def ann(r0, r1, k, m, S=200):
        vs, fs = [], []
        for i in range(k + 1):
            r = r0 + (r1 - r0) * i / k
            for j in range(S):
                a = TAU * j / S
                vs.append((r * math.cos(a), r * math.sin(a), 0))
        for i in range(k):
            for j in range(S):
                fs.append((i * S + j, i * S + (j + 1) % S, (i + 1) * S + (j + 1) % S, (i + 1) * S + j))
        return mesh_ob('ann', vs, fs, m)
    d1 = ann(.96, outer, 24, mat('disk', disk, rough=1, spec=0))
    d1.rotation_euler = tuple(rad(a) for a in tilt)
    h1 = ann(.82, 1.26, 12, mat('halo', halo, rough=1, spec=0))
    h1.rotation_euler = (rad(90 + face), 0, 0)
    for o in (b, d1, h1):
        o.parent = root
    root.location = loc
    root.scale = (R, R, R)
    return dict(root=root, body=b, disk=d1, halo=h1)


def rockmat(a='#3A2F4A', b='#7A6A8C', bump=.8, rough=.9, scale=2.2, top=None):
    def f(n):
        co = n.coord('Object')
        h = n.noise(co, scale, 12, .64, .4)
        c = n.ramp(h, [(.34, a), (.66, b)])
        if top:
            g = n.new('ShaderNodeNewGeometry')
            z = n.sep(g.outputs['Normal'])[2]
            c = n.mix(n.maprange(n.math('ADD', z, n.math('MULTIPLY', n.math('SUBTRACT', h, .5), .8)), .45, .75, 0, 1, True), c, top)
        return {'color': c, 'normal': n.bump(n.math('ADD', h, n.math('MULTIPLY', n.voronoi(co, scale * 2.2), .5)), bump, .12)}
    return mat('rock', f, rough=rough)


def boulder(loc=(0, 0, 0), r=1.0, m=None, scale=(1, 1, 1), seed=1, amp=.32, flat=None, sub=5, freq=1.3, rot=(0, 0, 0)):
    from mathutils import noise as mn
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
    off = Vector((seed * 3.7, seed * 1.9, seed * 5.3))
    for v in bm.verts:
        d = mn.fractal(v.co * freq + off, 1.0, 2.1, 5)
        c = mn.cell(v.co * freq * 1.7 + off)
        v.co *= 1 + amp * d + amp * .12 * c
        if flat is not None and v.co.z > flat:
            v.co.z = flat + (v.co.z - flat) * .06
    ob = bm_ob('rock', bm, m)
    ob.location = loc
    ob.scale = tuple(r * s for s in scale)
    ob.rotation_euler = tuple(rad(a) for a in rot)
    return ob


def cloud(m, seed=0, k=16, w=1.5, d=.6, voxel=.05, puff=.13):
    """A real cloud shape: big puffs, small puffs, and little billows all over."""
    from mathutils import noise as mn
    r = random.Random(seed)
    bs = []
    for i in range(k):
        x = r.uniform(-w, w)
        e = 1 - (abs(x) / w) ** 2
        R = r.uniform(.28, .50) * (.45 + .75 * e)
        bs.append(ball((x, r.uniform(-d, d) * (.4 + .6 * e), R * .55 + r.uniform(0, .55) * e), R, seg=24))
    o = fuse(bs, m, voxel=voxel, smooth=2)

    def bill(P, M):
        t = np.empty(len(P))
        for i, p in enumerate(P):
            v = Vector(p) * 2.6 + Vector((seed * 3.1, 0, 0))
            t[i] = (1 - abs(mn.noise(v)) * 2) * .62 + (1 - abs(mn.noise(v * 2.3)) * 2) * .28 + (1 - abs(mn.noise(v * 5.1)) * 2) * .10
        k_ = np.clip((P[:, 2] + .15) / .35, .15, 1)
        return P + M * (puff * t * k_)[:, None]
    displace(o, bill)
    return o


def crystal(loc, h=1.0, r=.16, m=None, rot=(0, 0, 0), sides=6):
    vs, fs = [], []
    for z, k in ((0, .82), (h * .72, 1.0)):
        for j in range(sides):
            a = TAU * j / sides + .3
            vs.append((r * k * math.cos(a), r * k * math.sin(a), z))
    vs.append((r * .15, 0, h)); vs.append((0, 0, 0))
    for j in range(sides):
        fs.append((j, (j + 1) % sides, sides + (j + 1) % sides, sides + j))
        fs.append((sides + j, sides + (j + 1) % sides, 2 * sides))
        fs.append(((j + 1) % sides, j, 2 * sides + 1))
    o = mesh_ob('crystal', vs, fs, m, False)
    o.location = loc
    o.rotation_euler = tuple(rad(a) for a in rot)
    return o


def mushroom(loc, h=1.0, r=.5, cap='#FF6FB5', cap2='#FFE27A', gl='#7FF0FF', estr=1.0, bend=.12, seed=0, dots=True):
    rg = random.Random(seed)
    bx, by = rg.uniform(-bend, bend) * h, rg.uniform(-bend, bend) * h
    st = tube([(0, 0, -.05, r * .22), (bx * .3, by * .3, h * .4, r * .15), (bx, by, h, r * .17)], m=mat('stem', lambda n: {'emit': n.ramp(n.maprange(n.sep(n.coord('Object'))[2], 0, h), [(0, '#1E2B5A'), (1, gl)]), 'estr': n.maprange(n.sep(n.coord('Object'))[2], 0, h, .02, .55 * estr)}, color='#E8F6FF', rough=.4, sss=.6, sscale=.1 * h, coat=.3))

    def cp(n):
        co = n.coord('Object')
        x, y, z = n.sep(co)
        c = n.ramp(n.maprange(z, 0, r * .62), [(0, cap2), (.45, cap), (1, cap)])
        o = {'color': c, 'emit': c, 'estr': .10 * estr}
        if dots:
            v = n.voronoi(n.mapping(co, (1, 1, 1), (seed, seed, 0)), 3.4 / r, rand=.8)
            d = n.ramp(v, [(.20, 1.0), (.26, 0.0)])
            o['color'] = n.mix(d, c, '#FFFFFF')
        return o
    ca = lathe([(.001, r * .60), (r * .30, r * .57), (r * .62, r * .44), (r * .88, r * .22), (r, 0), (r * .97, -r * .06), (r * .86, -r * .02)], mat('cap', cp, rough=.25, sss=.5, sscale=.15 * r, coat=.8), (bx, by, h - r * .02), seg=64, rot=(rg.uniform(-9, 9), rg.uniform(-9, 9), 0))

    def gi(n):
        x, y, z = n.sep(n.coord('Object'))
        a = n.math('ARCTAN2', y, x)
        s = n.math('SINE', n.math('MULTIPLY', a, 44.0))
        return {'color': '#FFFFFF', 'emit': gl, 'estr': n.math('MULTIPLY', n.maprange(s, -1, 1, .35, 1.3), 1.7 * estr)}
    g = lathe([(r * .92, -r * .03), (r * .55, r * .05), (r * .16, -r * .02)], mat('gills', gi), (bx, by, h - r * .02), seg=64)
    g.rotation_euler = ca.rotation_euler
    return [st, ca, g]


def puff_tree(loc, h=1.4, r=.5, leaf='#FF8FC0', leaf2='#FFD0E8', trunk='#7A4A5A', seed=0):
    rg = random.Random(seed)
    t = tube([(0, 0, 0, .09 * h), (rg.uniform(-.1, .1), 0, h * .5, .06 * h), (rg.uniform(-.15, .15), 0, h, .04 * h)], m=mat('trunk', color=trunk, rough=.8))
    m = mat('leaf', lambda n: {'color': n.ramp(n.maprange(n.sep(n.coord('Object'))[2], h * .7, h * 1.5), [(0, leaf), (1, leaf2)]), 'normal': n.bump(n.noise(n.coord('Object'), 22, 6, .7), .9, .05)}, rough=.8, sss=.4, sscale=.1)
    b = fuse([ball((rg.uniform(-.5, .5) * r, rg.uniform(-.5, .5) * r, h + rg.uniform(-.2, .55) * r), r * rg.uniform(.5, .8)) for _ in range(7)], m, voxel=max(.03, r * .09), smooth=3)
    return group([t, b], loc)


def neon(pts, color='#FF3D81', r=.02, s=9.0, k=8):
    return tube(pts, r, glow(color, s), k=k, seg=8)


def neon_text(s, loc, size=.3, color='#FF3D81', strength=9, rot=(90, 0, 0), extrude=.01):
    return text(s, loc, size, glow(color, strength), rot, extrude, bevel=.006)


def stars3d(n=300, box_=((-12, 12), (2, 20), (-7, 7)), smax=.03, seed=1, cols=('#FFFFFF', '#BFE0FF', '#FFE2B8')):
    """Real little lights at different distances."""
    rg = random.Random(seed)
    ms = [glow(c, 9) for c in cols]
    base = [ball((0, 0, -999), 1, m, seg=8) for m in ms]
    out = []
    for _ in range(n):
        s = smax * (.25 + .75 * rg.random() ** 4)
        out.append(copy(base[rg.randrange(len(base))], tuple(rg.uniform(*b) for b in box_), s))
    return out


def dust(n=200, box_=((-3, 3), (-3, 3), (0, 2)), color='#FFE9A0', size=.012, strength=8, seed=2):
    rg = random.Random(seed)
    b = ball((0, 0, -999), 1, glow(color, strength), seg=8)
    return [copy(b, tuple(rg.uniform(*q) for q in box_), size * rg.uniform(.4, 1.5)) for _ in range(n)]


def haze(y, color='#2B6E8C', alpha=.25, z0=0.0, z1=3.0, w=60, h=30):
    """A thin sheet of coloured mist standing at a distance: cheap depth."""
    def f(n):
        z = n.sep(n.coord('Object'))[2]
        k = n.noise(n.coord('Object'), .25, 5, .6)
        return {'color': '#000000', 'emit': color, 'estr': 1.0, 'alpha': n.math('MULTIPLY', n.maprange(z, z0, z1, alpha, 0, True), n.maprange(k, .3, .7, .6, 1.1))}
    o = mesh_ob('haze', [(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [(0, 1, 2, 3)], mat('haze', f, rough=1, spec=0), False)
    o.location = (0, y, 0)
    o.visible_shadow = False
    return o


def sky(stops, stars=0.0, strength=1.0, light=1.0, sun=None):
    """A painted sky: colours by height (0 = horizon, 1 = straight up), with an optional soft sun."""
    w = bpy.data.worlds.new('w')
    bpy.context.scene.world = w
    w.use_nodes = True
    n = N(w.node_tree)
    for x in list(n.nodes):
        n.nodes.remove(x)
    g = n.coord('Generated')
    x, y, z = n.sep(g)
    zz = n.math('ADD', z, n.math('MULTIPLY', n.math('SUBTRACT', n.noise(n.mapping(g, (1, 1, 3)), 2.2, 6, .6), .5), .10))
    col = n.ramp(n.maprange(zz, -.05, .75, 0, 1), stops)
    if sun:
        d = n.vmath('DOT_PRODUCT', g, tuple(Vector(sun[0]).normalized()), out='Value')
        col = n.mix(n.math('MULTIPLY', n.math('POWER', n.math('MAXIMUM', d, 0.0), sun[2] if len(sun) > 2 else 60.0), .9), col, sun[1])
    if stars:
        dd = n.voronoi(g, 240)
        r_, gg, bb = n.sep(n.voronoi(g, 240, out='Color'))
        s = n.math('MULTIPLY', n.math('LESS_THAN', dd, n.math('ADD', n.math('MULTIPLY', n.math('POWER', r_, 8.0), .20), .012)), n.math('GREATER_THAN', gg, .5))
        s = n.math('MULTIPLY', s, n.maprange(z, .08, .5, 0, 5.0 * stars))
        col = n.mix(1.0, col, n.comb(s, s, s), 'ADD')
    lp = n.new('ShaderNodeLightPath')
    st = n.math('ADD', n.math('MULTIPLY', lp.outputs['Is Camera Ray'], strength - strength * light), strength * light)
    bg = n.new('ShaderNodeBackground')
    n.links.new(col, bg.inputs[0]); n.links.new(st, bg.inputs[1])
    o = n.new('ShaderNodeOutputWorld')
    n.links.new(bg.outputs[0], o.inputs[0])
    return w


def image_mat(path, estr=1.0, rough=.2, coat=1.0):
    """A picture that glows, like a screen or a window. Uses the object's generated coordinates (front faces -Y)."""
    img = bpy.data.images.load(path)

    def f(n):
        x, y, z = n.sep(n.coord('Generated'))
        t = n.new('ShaderNodeTexImage')
        t.image = img
        t.extension = 'EXTEND'
        n.links.new(n.comb(x, z, 0.0), t.inputs['Vector'])
        return {'color': '#000000', 'emit': t.outputs['Color'], 'estr': estr}
    return mat('img', f, rough=rough, coat=coat)


def water(a='#0E4A6E', b='#5CE1FF', scale=1.0, bump=.35, rough=.04, emit=None):
    def f(n):
        co = n.coord('Object')
        h = n.math('ADD', n.noise(n.mapping(co, (1, 2.2, 1)), 1.6 * scale, 6, .55, .4), n.math('MULTIPLY', n.noise(n.mapping(co, (1, 2.6, 1)), 6.5 * scale, 5, .6), .25))
        out = {'color': n.ramp(h, [(.35, a), (.85, b)]), 'normal': n.bump(h, bump, .3)}
        return out
    return mat('water', f, rough=rough, coat=1, spec=.6)


def metal(color='#D5DEE8', rough=.22, ribs=0, axis=2):
    if not ribs:
        return mat('metal', color=color, metal=1, rough=rough)
    return mat('metal', lambda n: {'normal': n.bump(n.math('SINE', n.math('MULTIPLY', n.sep(n.coord('Object'))[axis], ribs)), .6, .03)}, color=color, metal=1, rough=rough)


def checks(a='#FFFFFF', b='#16182B', k=2.0, rough=.12):
    def f(n):
        x, y, z = n.sep(n.coord('Object'))
        c = n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', n.math('ADD', n.math('FLOOR', n.math('MULTIPLY', x, k)), n.math('FLOOR', n.math('MULTIPLY', y, k))), .5)), .25)
        return {'color': n.mix(c, a, b)}
    return mat('checks', f, rough=rough, coat=.8)
