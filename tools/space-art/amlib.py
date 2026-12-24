# Airplane Mode, space world: the little 3D studio every character, scene and channel is built with.
# Runs inside Blender (5.x, background mode). Everything is made from code: shapes, skins, fur, light.
import bpy, bmesh, math, os, random, sys, time
import numpy as np
from mathutils import Vector, Matrix, Euler, Quaternion

TAU = math.tau
rad = math.radians


# ---------- colour ----------
def lin(c):
    """'#RRGGBB' (or an sRGB tuple) to the linear RGBA Blender wants."""
    if isinstance(c, str):
        c = c.lstrip('#')
        c = tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda v: v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return tuple(f(v) for v in c[:3]) + (1.0,)


# ---------- scene ----------
def clear():
    for coll in (bpy.data.objects, bpy.data.meshes, bpy.data.curves, bpy.data.hair_curves, bpy.data.materials, bpy.data.lights,
                 bpy.data.cameras, bpy.data.images, bpy.data.textures, bpy.data.worlds, bpy.data.node_groups, bpy.data.actions,
                 bpy.data.volumes, bpy.data.metaballs):
        for b in list(coll):
            coll.remove(b)


def gpu():
    p = bpy.context.preferences.addons['cycles'].preferences
    p.compute_device_type = 'HIP'
    p.get_devices()
    for d in p.devices:
        d.use = d.type == 'HIP'


def setup(w=512, h=512, samples=96, look=None, view='Khronos PBR Neutral', exposure=0.0, transparent=False, bounces=8, engine='CYCLES'):
    s = bpy.context.scene
    s.render.engine = 'CYCLES' if engine == 'CYCLES' else 'BLENDER_EEVEE'
    if engine == 'CYCLES':
        gpu()
        c = s.cycles
        c.device = 'GPU'
        c.samples = samples
        c.use_adaptive_sampling = True
        c.adaptive_threshold = 0.02
        c.use_denoising = True
        c.denoiser = 'OPENIMAGEDENOISE'
        try:
            c.denoising_use_gpu = True
        except Exception:
            pass
        c.max_bounces = bounces
        c.transparent_max_bounces = 16
        c.transmission_bounces = 8
        c.sample_clamp_indirect = 6.0
        c.caustics_reflective = False
        c.caustics_refractive = False
    r = s.render
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    r.film_transparent = transparent
    r.use_persistent_data = True
    s.view_settings.view_transform = view
    try:
        s.view_settings.look = look or 'None'
    except TypeError:
        pass
    s.view_settings.exposure = exposure
    r.image_settings.file_format = 'PNG'
    r.image_settings.color_mode = 'RGBA' if transparent else 'RGB'
    r.image_settings.color_depth = '16'
    return s


def camera(loc=(0, -6, 0.2), look=(0, 0, 0), lens=70, fstop=None, focus=None):
    cd = bpy.data.cameras.new('cam')
    cd.lens = lens
    ob = bpy.data.objects.new('cam', cd)
    bpy.context.collection.objects.link(ob)
    ob.location = loc
    ob.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if fstop:
        cd.dof.use_dof = True
        cd.dof.aperture_fstop = fstop
        cd.dof.focus_distance = (Vector(focus if focus is not None else look) - Vector(loc)).length
    bpy.context.scene.camera = ob
    return ob


def area(loc, target=(0, 0, 0), size=2.0, power=300, color='#FFFFFF', shape='DISK', cam=False, shine=True):
    ld = bpy.data.lights.new('area', 'AREA')
    ld.shape = shape
    ld.size = size
    ld.energy = power
    ld.color = lin(color)[:3]
    ob = bpy.data.objects.new('area', ld)
    bpy.context.collection.objects.link(ob)
    ob.location = loc
    ob.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    ob.visible_camera = cam
    ob.visible_glossy = shine
    return ob


def point(loc, power=50, color='#FFFFFF', radius=0.1):
    ld = bpy.data.lights.new('point', 'POINT')
    ld.energy = power
    ld.color = lin(color)[:3]
    ld.shadow_soft_size = radius
    ob = bpy.data.objects.new('point', ld)
    bpy.context.collection.objects.link(ob)
    ob.location = loc
    return ob


def sun(direction=(0.4, 0.6, -0.7), power=3, color='#FFFFFF', angle=1.0):
    ld = bpy.data.lights.new('sun', 'SUN')
    ld.energy = power
    ld.color = lin(color)[:3]
    ld.angle = rad(angle)
    ob = bpy.data.objects.new('sun', ld)
    bpy.context.collection.objects.link(ob)
    ob.rotation_euler = Vector(direction).to_track_quat('-Z', 'Y').to_euler()
    return ob


# ---------- shader helpers ----------
class N:
    """A thin wrapper that makes node graphs readable: n = N(tree); n.noise(vec, scale=3) ..."""

    def __init__(self, tree):
        self.t = tree
        self.nodes = tree.nodes
        self.links = tree.links

    def new(self, kind, **kw):
        nd = self.nodes.new(kind)
        for k, v in kw.items():
            setattr(nd, k, v)
        return nd

    def put(self, sock, v):
        if v is None:
            return
        if hasattr(v, 'is_output') or hasattr(v, 'links'):
            self.links.new(v, sock)
        else:
            try:
                sock.default_value = v
            except Exception:
                sock.default_value = tuple(v) + (1.0,) if len(tuple(v)) == 3 else v

    def coord(self, kind='Object'):
        return self.new('ShaderNodeTexCoord').outputs[kind]

    def mapping(self, vec, scale=(1, 1, 1), loc=(0, 0, 0), rot=(0, 0, 0)):
        m = self.new('ShaderNodeMapping')
        self.links.new(vec, m.inputs['Vector'])
        m.inputs['Scale'].default_value = scale
        m.inputs['Location'].default_value = loc
        m.inputs['Rotation'].default_value = rot
        return m.outputs[0]

    def noise(self, vec=None, scale=3.0, detail=6, rough=0.55, distort=0.0, w=None, out=0):
        nd = self.new('ShaderNodeTexNoise')
        if w is not None:
            nd.noise_dimensions = '4D'
            self.put(nd.inputs['W'], w)
        if vec is not None:
            self.links.new(vec, nd.inputs['Vector'])
        self.put(nd.inputs['Scale'], scale)
        nd.inputs['Detail'].default_value = detail
        nd.inputs['Roughness'].default_value = rough
        self.put(nd.inputs['Distortion'], distort)
        return nd.outputs[out]

    def voronoi(self, vec=None, scale=5.0, feature='F1', out='Distance', rand=1.0):
        nd = self.new('ShaderNodeTexVoronoi', feature=feature)
        if vec is not None:
            self.links.new(vec, nd.inputs['Vector'])
        self.put(nd.inputs['Scale'], scale)
        if 'Randomness' in nd.inputs:
            nd.inputs['Randomness'].default_value = rand
        return nd.outputs[out]

    def math(self, op, a, b=None, c=None, clamp=False):
        nd = self.new('ShaderNodeMath', operation=op, use_clamp=clamp)
        self.put(nd.inputs[0], a)
        self.put(nd.inputs[1], b)
        self.put(nd.inputs[2], c)
        return nd.outputs[0]

    def vmath(self, op, a, b=None, out=0):
        nd = self.new('ShaderNodeVectorMath', operation=op)
        self.put(nd.inputs[0], a)
        self.put(nd.inputs[1], b)
        return nd.outputs[out]

    def ramp(self, fac, stops, interp='LINEAR'):
        nd = self.new('ShaderNodeValToRGB')
        cr = nd.color_ramp
        cr.interpolation = interp
        while len(cr.elements) < len(stops):
            cr.elements.new(0.5)
        for el, (p, c) in zip(cr.elements, stops):
            el.position = p
        for el, (p, c) in zip(cr.elements, stops):
            el.color = lin(c) if isinstance(c, str) else (c, c, c, 1) if isinstance(c, (int, float)) else c
        self.put(nd.inputs[0], fac)
        return nd.outputs[0]

    def mix(self, fac, a, b, blend='MIX'):
        nd = self.new('ShaderNodeMix', data_type='RGBA', blend_type=blend)
        self.put(nd.inputs[0], fac)
        self.put(nd.inputs[6], lin(a) if isinstance(a, str) else a)
        self.put(nd.inputs[7], lin(b) if isinstance(b, str) else b)
        return nd.outputs[2]

    def maprange(self, v, a, b, c=0.0, d=1.0, smooth=False):
        nd = self.new('ShaderNodeMapRange')
        if smooth:
            nd.interpolation_type = 'SMOOTHSTEP'
        self.put(nd.inputs[0], v)
        for i, x in enumerate((a, b, c, d)):
            nd.inputs[i + 1].default_value = x
        return nd.outputs[0]

    def sep(self, vec):
        nd = self.new('ShaderNodeSeparateXYZ')
        self.links.new(vec, nd.inputs[0])
        return nd.outputs

    def comb(self, x=0.0, y=0.0, z=0.0):
        nd = self.new('ShaderNodeCombineXYZ')
        self.put(nd.inputs[0], x); self.put(nd.inputs[1], y); self.put(nd.inputs[2], z)
        return nd.outputs[0]

    def fresnel(self, ior=1.4):
        nd = self.new('ShaderNodeFresnel')
        nd.inputs['IOR'].default_value = ior
        return nd.outputs[0]

    def facing(self, blend=0.5):
        nd = self.new('ShaderNodeLayerWeight')
        nd.inputs['Blend'].default_value = blend
        return nd.outputs['Facing']

    def bump(self, h, strength=0.3, dist=0.05, normal=None):
        nd = self.new('ShaderNodeBump')
        nd.inputs['Strength'].default_value = strength
        nd.inputs['Distance'].default_value = dist
        self.links.new(h, nd.inputs['Height'])
        if normal is not None:
            self.links.new(normal, nd.inputs['Normal'])
        return nd.outputs[0]


PRIN = {'color': 'Base Color', 'rough': 'Roughness', 'metal': 'Metallic', 'ior': 'IOR', 'alpha': 'Alpha', 'sss': 'Subsurface Weight',
        'sssr': 'Subsurface Radius', 'sscale': 'Subsurface Scale', 'spec': 'Specular IOR Level', 'trans': 'Transmission Weight',
        'coat': 'Coat Weight', 'coatr': 'Coat Roughness', 'sheen': 'Sheen Weight', 'sheenr': 'Sheen Roughness', 'sheent': 'Sheen Tint',
        'emit': 'Emission Color', 'estr': 'Emission Strength', 'film': 'Thin Film Thickness', 'filmior': 'Thin Film IOR', 'normal': 'Normal',
        'aniso': 'Anisotropic'}


def mat(name='m', build=None, **kw):
    """A Principled material. Keyword values may be numbers, '#hex' colours or node sockets (from build)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n = N(m.node_tree)
    bsdf = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED')
    if build:
        kw = dict(kw, **(build(n) or {}))
    for k, v in kw.items():
        if k == 'disp':
            continue
        sock = bsdf.inputs[PRIN[k]]
        n.put(sock, lin(v) if isinstance(v, str) else v)
    if 'emit' in kw and 'estr' not in kw:
        bsdf.inputs['Emission Strength'].default_value = 1.0
    return m


def skin(color, color2=None, rough=0.38, sss=0.35, coat=0.35, bump=0.12, bscale=14, spots=None, spot_scale=4.0, belly=None, scale=0.12, film=0, freckle=None):
    """Soft vinyl-toy skin: light goes a little way in, a wet coat on top, a gentle gradient and optional spots."""
    def build(n):
        co = n.coord('Object')
        x, y, z = n.sep(co)
        col = lin(color)
        base = None
        if color2:
            base = n.ramp(n.maprange(z, -1.1, 1.1, 0, 1), [(0.15, color2), (0.8, color)])
        if belly:
            front = n.maprange(n.math('ADD', n.math('MULTIPLY', y, -1.0), n.math('MULTIPLY', z, -0.55)), 0.35, 0.95, 0, 1, True)
            base = n.mix(front, base if base is not None else col, belly)
        if spots:
            v = n.voronoi(n.mapping(co, (1, 1, 1), (3.1, 1.7, 0.4)), spot_scale, rand=0.9)
            m = n.ramp(v, [(0.22, 1.0), (0.27, 0.0)])
            base = n.mix(m, base if base is not None else col, spots)
        h = n.noise(co, bscale, 8, 0.6)
        out = {'color': base if base is not None else col, 'normal': n.bump(h, bump, 0.02)}
        return out
    c = lin(color)
    return mat('skin', build, rough=rough, sss=sss, sssr=(max(c[0], .2), max(c[1] * .7, .12), max(c[2] * .7, .12)), sscale=scale, coat=coat, coatr=0.12, film=film)


def glow(color, strength=5.0):
    m = bpy.data.materials.new('glow')
    m.use_nodes = True
    n = N(m.node_tree)
    for x in list(n.nodes):
        n.nodes.remove(x)
    e = n.new('ShaderNodeEmission')
    e.inputs[0].default_value = lin(color)
    e.inputs[1].default_value = strength
    o = n.new('ShaderNodeOutputMaterial')
    n.links.new(e.outputs[0], o.inputs[0])
    return m


def glass(color='#FFFFFF', rough=0.0, ior=1.25, film=0):
    return mat('glass', color=color, rough=rough, trans=1.0, ior=ior, film=film, filmior=1.33 if film else 1.33)


def thin(color='#FFFFFF', refl=1.0, blend=.22, tint_edge=None):
    """Glass that light passes straight through (no dark insides): clear in the middle, shiny toward the edge."""
    m = bpy.data.materials.new('thin')
    m.use_nodes = True
    n = N(m.node_tree)
    for x in list(n.nodes):
        n.nodes.remove(x)
    f = n.facing(blend)
    tr = n.new('ShaderNodeBsdfTransparent')
    n.put(tr.inputs[0], n.mix(f, lin(color), lin(tint_edge)) if tint_edge else lin(color))
    gl = n.new('ShaderNodeBsdfAnisotropic') if hasattr(bpy.types, 'ShaderNodeBsdfAnisotropic') else n.new('ShaderNodeBsdfGlossy')
    gl.inputs['Roughness'].default_value = .02
    mx = n.new('ShaderNodeMixShader')
    n.links.new(n.math('ADD', n.math('MULTIPLY', n.math('POWER', f, 1.6), .85 * refl), .045 * refl, clamp=True), mx.inputs[0])
    n.links.new(tr.outputs[0], mx.inputs[1])
    n.links.new(gl.outputs[0], mx.inputs[2])
    o = n.new('ShaderNodeOutputMaterial')
    n.links.new(mx.outputs[0], o.inputs[0])
    return m


# ---------- objects ----------
def link(ob):
    bpy.context.collection.objects.link(ob)
    return ob


def mesh_ob(name, verts, faces, m=None, smooth=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    me.update()
    ob = link(bpy.data.objects.new(name, me))
    if smooth:
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    if m:
        me.materials.append(m)
    return ob


def bm_ob(name, bm, m=None, smooth=True):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = link(bpy.data.objects.new(name, me))
    if smooth:
        me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    if m:
        me.materials.append(m)
    return ob


def ball(loc=(0, 0, 0), r=1.0, m=None, scale=(1, 1, 1), rot=(0, 0, 0), seg=48):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1.0)
    ob = bm_ob('ball', bm, m)
    ob.location = loc
    ob.scale = tuple(r * s for s in (scale if hasattr(scale, '__len__') else (scale,) * 3))
    ob.rotation_euler = tuple(rad(a) for a in rot)
    return ob


def box(loc=(0, 0, 0), size=(1, 1, 1), m=None, bevel=0.08, rot=(0, 0, 0), seg=4):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    ob = bm_ob('box', bm, m)
    ob.location = loc
    ob.rotation_euler = tuple(rad(a) for a in rot)
    if bevel:
        md = ob.modifiers.new('b', 'BEVEL')
        md.width = bevel
        md.segments = seg
        md.limit_method = 'NONE'
    return ob


def cyl(loc=(0, 0, 0), r=0.5, h=1.0, m=None, rot=(0, 0, 0), r2=None, seg=64, bevel=0.03, cap=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=cap, cap_tris=False, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    ob = bm_ob('cyl', bm, m)
    ob.location = loc
    ob.rotation_euler = tuple(rad(a) for a in rot)
    if bevel:
        md = ob.modifiers.new('b', 'BEVEL')
        md.width = bevel
        md.segments = 3
        md.angle_limit = rad(40)
    return ob


def torus(loc=(0, 0, 0), R=1.0, r=0.2, m=None, rot=(0, 0, 0), seg=96, rseg=24, scale=(1, 1, 1)):
    vs, fs = [], []
    for i in range(seg):
        a = TAU * i / seg
        for j in range(rseg):
            b = TAU * j / rseg
            d = R + r * math.cos(b)
            vs.append((d * math.cos(a), d * math.sin(a), r * math.sin(b)))
    for i in range(seg):
        for j in range(rseg):
            a, b = i * rseg + j, ((i + 1) % seg) * rseg + j
            c, d = ((i + 1) % seg) * rseg + (j + 1) % rseg, i * rseg + (j + 1) % rseg
            fs.append((a, b, c, d))
    ob = mesh_ob('torus', vs, fs, m)
    ob.location = loc
    ob.rotation_euler = tuple(rad(a) for a in rot)
    ob.scale = scale
    return ob


def lathe(profile, m=None, loc=(0, 0, 0), seg=96, rot=(0, 0, 0), scale=(1, 1, 1), smooth=True):
    """Spin a list of (radius, z) points around Z: bowls, jars, hats, bottles."""
    vs, fs = [], []
    k = len(profile)
    for i in range(seg):
        a = TAU * i / seg
        for (r, z) in profile:
            vs.append((r * math.cos(a), r * math.sin(a), z))
    for i in range(seg):
        for j in range(k - 1):
            a, b = i * k + j, ((i + 1) % seg) * k + j
            fs.append((a, b, b + 1, a + 1))
    ob = mesh_ob('lathe', vs, fs, m, smooth)
    ob.location = loc
    ob.rotation_euler = tuple(rad(a) for a in rot)
    ob.scale = scale
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data)
    bm.free()
    return ob


def smooth_path(pts, k=12):
    """Catmull-Rom through the points (each may carry a radius as a 4th number)."""
    p = [np.array(q, float) for q in pts]
    p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out = []
    for i in range(1, len(p) - 2):
        for j in range(k):
            t = j / k
            a, b, c, d = p[i - 1], p[i], p[i + 1], p[i + 2]
            out.append(0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
    out.append(p[-2])
    return out


def tube(pts, r=0.1, m=None, k=12, seg=20, cap=True, name='tube'):
    """A soft tube through points. Points may be (x, y, z) or (x, y, z, radius)."""
    pts = [tuple(p) if len(p) == 4 else tuple(p) + (r,) for p in pts]
    path = smooth_path(pts, k)
    vs, fs = [], []
    prev_n = None
    m_ = len(path)
    for i, q in enumerate(path):
        c = Vector(q[:3])
        t = (Vector(path[min(i + 1, m_ - 1)][:3]) - Vector(path[max(i - 1, 0)][:3]))
        t = t.normalized() if t.length > 1e-9 else Vector((0, 0, 1))
        if prev_n is None:
            prev_n = t.orthogonal().normalized()
        n_ = (prev_n - t * prev_n.dot(t))
        n_ = n_.normalized() if n_.length > 1e-6 else t.orthogonal().normalized()
        prev_n = n_
        b = t.cross(n_)
        rr = max(q[3], 1e-4)
        for j in range(seg):
            a = TAU * j / seg
            vs.append(c + (n_ * math.cos(a) + b * math.sin(a)) * rr)
    for i in range(m_ - 1):
        for j in range(seg):
            fs.append((i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j))
    if cap:
        # round the ends off with little domes
        for end, sgn in ((0, -1), (m_ - 1, 1)):
            q = path[end]
            c = Vector(q[:3])
            t = (Vector(path[1][:3]) - Vector(path[0][:3])) if end == 0 else (Vector(path[-1][:3]) - Vector(path[-2][:3]))
            t = t.normalized() * sgn
            ring = [Vector(vs[end * seg + j]) for j in range(seg)]
            base = end * seg
            last = list(range(base, base + seg))
            for s in range(1, 5):
                th = s / 5 * math.pi / 2
                idx = []
                for j in range(seg):
                    vs.append(c + (ring[j] - c) * math.cos(th) + t * max(q[3], 1e-4) * math.sin(th))
                    idx.append(len(vs) - 1)
                for j in range(seg):
                    fs.append((last[j], last[(j + 1) % seg], idx[(j + 1) % seg], idx[j]))
                last = idx
            vs.append(c + t * max(q[3], 1e-4))
            tip = len(vs) - 1
            for j in range(seg):
                fs.append((last[j], last[(j + 1) % seg], tip))
    ob = mesh_ob(name, vs, fs, m)
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(ob.data)
    bm.free()
    return ob


def baked(ob):
    """The object's mesh with modifiers and transform applied, as a fresh mesh in world space."""
    dg = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(dg)
    me = bpy.data.meshes.new_from_object(ev, depsgraph=dg)
    me.transform(ob.matrix_world)
    return me


def fuse(obs, m=None, voxel=0.035, smooth=12, subsurf=1, factor=0.5):
    """Melt several shapes into one soft body (voxel remesh, then smoothing): the clay look."""
    bpy.context.view_layer.update()
    bm = bmesh.new()
    for o in obs:
        me = baked(o)
        bm.from_mesh(me)
        bpy.data.meshes.remove(me)
    for o in obs:
        bpy.data.objects.remove(o)
    ob = bm_ob('body', bm, None)
    a = ob.modifiers.new('r', 'REMESH')
    a.mode = 'VOXEL'
    a.voxel_size = voxel
    a.use_smooth_shade = True
    if smooth:
        b = ob.modifiers.new('s', 'SMOOTH')
        b.factor = factor
        b.iterations = smooth
    if subsurf:
        c = ob.modifiers.new('u', 'SUBSURF')
        c.levels = c.render_levels = subsurf
    bpy.context.view_layer.update()
    me = baked(ob)
    bpy.data.objects.remove(ob)
    me.materials.clear()
    if m:
        me.materials.append(m)
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return link(bpy.data.objects.new('body', me))


def carve(body, cutter, inner):
    """Cut a hole (a mouth, a pocket) with a second object and line it with another material."""
    if inner.name not in [x.name for x in body.data.materials if x]:
        body.data.materials.append(inner)
    cutter.data.materials.clear()
    cutter.data.materials.append(inner)
    md = body.modifiers.new('cut', 'BOOLEAN')
    md.operation = 'DIFFERENCE'
    md.object = cutter
    try:
        md.solver = 'MANIFOLD'
    except Exception:
        md.solver = 'EXACT'
    try:
        md.material_mode = 'TRANSFER'
    except Exception:
        pass
    bpy.context.view_layer.update()
    me = baked(body)
    me.transform(body.matrix_world.inverted())
    body.modifiers.remove(md)
    old = body.data
    body.data = me
    bpy.data.meshes.remove(old)
    bpy.data.objects.remove(cutter)
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return body


def displace(ob, fn):
    """Move every point of a mesh: fn(points, normals) gives the new points. Reads all normals once (asking Blender per point is very slow)."""
    me = ob.data
    k = len(me.vertices)
    P, M = np.empty(k * 3, dtype=np.float32), np.empty(k * 3, dtype=np.float32)
    me.vertices.foreach_get('co', P)
    me.vertices.foreach_get('normal', M)
    Q = fn(P.reshape(-1, 3).astype(float), M.reshape(-1, 3).astype(float))
    me.vertices.foreach_set('co', Q.reshape(-1).astype(np.float32))
    me.update()
    return ob


def parent(children, p):
    bpy.context.view_layer.update()
    for c in children:
        if c is None or c is p:
            continue
        c.parent = p
        c.matrix_parent_inverse = p.matrix_world.inverted()


def empty(loc=(0, 0, 0)):
    ob = link(bpy.data.objects.new('empty', None))
    ob.location = loc
    return ob


# ---------- faces ----------
def eye_mat(iris='#2FB7C9', iris2=None, pupil=0.36, iris_r=0.72, white='#FFFFFF', slit=False, glow_s=0.0, dark_ring=True):
    """A wet eyeball looking along its own -Y: pupil, streaked iris, dark ring, white."""
    iris2 = iris2 or iris

    def build(n):
        co = n.coord('Object')
        d = n.vmath('NORMALIZE', co)
        x, y, z = n.sep(d)
        if slit:
            x = n.math('MULTIPLY', x, 2.6)
        r_ = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', x, x), n.math('MULTIPLY', z, z)))
        xs, ys, zs = n.sep(d)
        ri = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', xs, xs), n.math('MULTIPLY', zs, zs)))
        ang = n.math('ARCTAN2', zs, xs)
        streak = n.noise(n.comb(n.math('MULTIPLY', ang, 5.0), n.math('MULTIPLY', ri, 1.2), 0.0), 2.2, 4, 0.6)
        t = n.math('ADD', n.maprange(ri, pupil * 0.8, iris_r, 0, 1), n.math('MULTIPLY', n.math('SUBTRACT', streak, 0.5), 0.55))
        icol = n.ramp(t, [(0.0, iris2), (0.55, iris), (1.0, iris)])
        e = 0.018
        is_iris = n.maprange(ri, iris_r - e, iris_r + e, 1, 0, True)
        ring = n.maprange(ri, iris_r * 0.80, iris_r, 0, 0.75 if dark_ring else 0.0, True)
        icol = n.mix(ring, icol, '#0A0710')
        is_pupil = n.maprange(r_, pupil - e, pupil + e, 1, 0, True)
        front = n.math('LESS_THAN', y, 0.0)
        col = n.mix(n.math('MULTIPLY', is_iris, front), white, icol)
        col = n.mix(n.math('MULTIPLY', is_pupil, front), col, '#030206')
        out = {'color': col}
        if glow_s:
            out['emit'] = n.mix(n.math('MULTIPLY', n.math('SUBTRACT', is_iris, is_pupil), front), '#000000', icol)
            out['estr'] = glow_s
        return out
    return mat('eye', build, rough=0.12, coat=1.0, coatr=0.02, spec=0.6, sss=0.05, sscale=0.05)


def aim(ob, d):
    ob.rotation_mode = 'QUATERNION'
    ob.rotation_quaternion = Vector(d).normalized().to_track_quat('-Y', 'Z')


def eye(loc, r=0.3, look=(0, -1, 0), m=None, lid=None, top=40, bottom=65, tilt=0, thick=0.10, squash=(1, 1, 1), **kw):
    """An eyeball with muppet eyelids. top/bottom = degrees the lids stay open above and below the middle."""
    m = m or eye_mat(**kw)
    e = ball(loc, r, m, seg=64)
    aim(e, look)
    parts = [e]
    if lid:
        for up, op in ((1, top), (-1, bottom)):
            if op is None or op >= 100:
                continue
            seg_u, seg_v = 48, 36
            vs, fs = [], []
            R = r * 1.03
            for i in range(seg_v + 1):
                ph = rad(op) + (math.pi - rad(op)) * i / seg_v   # around the X axis, from the front edge to the back
                for j in range(seg_u + 1):
                    th = math.pi * j / seg_u                      # from one corner of the eye to the other
                    x = math.cos(th)
                    s = math.sin(th)
                    vs.append((R * x, -R * s * math.cos(ph), up * R * s * math.sin(ph)))
            for i in range(seg_v):
                for j in range(seg_u):
                    a = i * (seg_u + 1) + j
                    fs.append((a, a + 1, a + seg_u + 2, a + seg_u + 1))
            l = mesh_ob('lid', vs, fs, lid)
            sd = l.modifiers.new('t', 'SOLIDIFY')
            sd.thickness = r * thick
            sd.offset = 1.0
            sb = l.modifiers.new('b', 'BEVEL')
            sb.width = r * thick * 0.45
            sb.segments = 3
            l.location = loc
            q = Vector((look[0] * 0.35, look[1], look[2] * 0.25)).normalized().to_track_quat('-Y', 'Z')
            l.rotation_mode = 'QUATERNION'
            l.rotation_quaternion = q @ Quaternion((0, 1, 0), rad(tilt * (1 if up > 0 else 0.4)))
            l['lid'] = up
            l['op'] = float(op)
            parts.append(l)
    for p in parts:
        p.scale = tuple(a * b for a, b in zip(p.scale, squash))
    return parts


def mouth(body, loc, w=0.5, h=0.25, d=0.35, rot=(0, 0, 0), inner='#5A0F24', tongue='#FF6F86', teeth=None, tcol='#FFF8EC', smile=0.35, tooth_h=0.32):
    """Carve a real open mouth into the body, with a tongue and optional teeth. teeth = (top count, bottom count, pointy)."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=32, radius=1.0)
    for v in bm.verts:
        # flatten the top edge and bend the shape into a smile
        z = v.co.z
        if z > 0:
            z *= 0.35
        z += smile * (v.co.x ** 2) * 0.9 - smile * 0.35
        v.co = Vector((v.co.x * w, v.co.y * d, z * h))
    cut = bm_ob('mouthcut', bm)
    cut.location = loc
    cut.rotation_euler = tuple(rad(a) for a in rot)
    bpy.context.view_layer.update()
    mw = cut.matrix_world.copy()
    inn = mat('mouth', color=inner, rough=0.35, coat=0.5, sss=0.2, sscale=0.05)
    carve(body, cut, inn)
    parts = []
    if tongue:
        t = ball((0, 0, 0), 1.0, mat('tongue', color=tongue, rough=0.3, coat=0.6, sss=0.4, sscale=0.06), scale=(w * 0.55, d * 0.62, h * 0.42))
        t.matrix_world = mw @ Matrix.Translation((0, d * 0.12, -h * 0.72)) @ Matrix.Diagonal((w * 0.55, d * 0.62, h * 0.42, 1))
        parts.append(t)
    if teeth:
        tm = mat('teeth', color=tcol, rough=0.2, coat=0.8, sss=0.3, sscale=0.04)
        for k, (cnt, up) in enumerate(((teeth[0], 1), (teeth[1], -1))):
            for i in range(cnt):
                u = (i + 0.5) / cnt * 2 - 1
                x = u * w * 0.80
                zz = smile * (u * 0.8) ** 2 * 0.9 - smile * 0.35
                z = (zz + (0.30 if up > 0 else -0.80)) * h
                tw = w * 0.80 / cnt * 0.95
                th = h * tooth_h * (1.0 if not teeth[2] else 1.35)
                y = -d * 0.55 * math.sqrt(max(0.05, 1 - (u * 0.85) ** 2))
                if teeth[2]:
                    o = cyl((0, 0, 0), tw * 0.95, th * 1.7, tm, r2=0.002, seg=16, bevel=0)
                    flip = Matrix.Rotation(math.pi, 4, 'X') if up > 0 else Matrix.Identity(4)
                else:
                    o = box((0, 0, 0), (tw * 1.86, tw * 1.1, th * 1.7), tm, bevel=tw * 0.45)
                    flip = Matrix.Identity(4)
                o.matrix_world = mw @ Matrix.Translation((x, y, z)) @ flip
                parts.append(o)
    return parts


def smile_line(pts, r=0.02, color='#2A1022'):
    return tube(pts, r, mat('line', color=color, rough=0.35, coat=0.4))


# ---------- fur ----------
def surface_points(ob, count, seed=1, keep=None):
    """Random points and normals spread evenly over an object's surface."""
    me = baked(ob)
    me.calc_loop_triangles()
    nv = len(me.vertices)
    co = np.empty(nv * 3)
    me.vertices.foreach_get('co', co)
    co = co.reshape(-1, 3)
    no = np.empty(nv * 3)
    me.vertices.foreach_get('normal', no)
    no = no.reshape(-1, 3)
    nt = len(me.loop_triangles)
    tri = np.empty(nt * 3, dtype=np.int32)
    me.loop_triangles.foreach_get('vertices', tri)
    tri = tri.reshape(-1, 3)
    a, b, c = co[tri[:, 0]], co[tri[:, 1]], co[tri[:, 2]]
    ar = np.linalg.norm(np.cross(b - a, c - a), axis=1)
    rg = np.random.default_rng(seed)
    idx = rg.choice(nt, size=count, p=ar / ar.sum())
    u, v = rg.random(count), rg.random(count)
    f = u + v > 1
    u[f], v[f] = 1 - u[f], 1 - v[f]
    w = 1 - u - v
    P = a[idx] * w[:, None] + b[idx] * u[:, None] + c[idx] * v[:, None]
    M = no[tri[idx, 0]] * w[:, None] + no[tri[idx, 1]] * u[:, None] + no[tri[idx, 2]] * v[:, None]
    M /= np.linalg.norm(M, axis=1)[:, None] + 1e-9
    bpy.data.meshes.remove(me)
    if keep is not None:
        k = keep(P, M)
        P, M = P[k], M[k]
    return P, M


def fur(ob, count=60000, length=0.14, color=None, root=0.0035, tip=0.0006, gravity=0.35, wild=0.25, clump=0.5, clump_scale=9.0, seed=1, keep=None, rough=0.35, steps=6, lenfn=None, comb=None):
    """Real fur as hair curves. color(P) gives an (n, 3) array of linear colours; comb(P, N) an extra direction."""
    P, M = surface_points(ob, count, seed, keep)
    n_ = len(P)
    rg = np.random.default_rng(seed + 7)
    L = length * rg.uniform(0.65, 1.15, n_)
    if lenfn is not None:
        L = L * lenfn(P)
    D = M + rg.normal(0, wild, (n_, 3)) * 0.5
    if comb is not None:
        D = D + comb(P, M)
    D /= np.linalg.norm(D, axis=1)[:, None] + 1e-9
    # clumps: hairs lean toward the nearest of a set of random guide points
    if clump:
        g = P[rg.choice(n_, size=max(40, n_ // 45), replace=False)]
        cell = {}
        from mathutils import kdtree
        kd = kdtree.KDTree(len(g))
        for i, q in enumerate(g):
            kd.insert(q, i)
        kd.balance()
        near = np.array([kd.find(q)[0] for q in P])
    pts = np.empty((n_, steps, 3))
    for s in range(steps):
        t = s / (steps - 1)
        q = P + D * (L * t)[:, None]
        q[:, 2] -= gravity * L * t * t
        if clump:
            q += (near + D * (L * t)[:, None] - q) * (clump * t * t)[..., None] if np.ndim(clump) else (near + D * (L * t)[:, None] * 1.0 - q) * (clump * t * t)
        pts[:, s] = q
    cu = bpy.data.hair_curves.new('fur')
    cu.add_curves([steps] * n_)
    cu.attributes['position'].data.foreach_set('vector', pts.reshape(-1).astype(np.float32))
    rad_ = np.tile(np.linspace(root, tip, steps), n_).astype(np.float32)
    ra = cu.attributes.get('radius') or cu.attributes.new('radius', 'FLOAT', 'POINT')
    ra.data.foreach_set('value', rad_)
    col = color(P) if color is not None else np.ones((n_, 3)) * 0.8
    col = np.clip(col * rg.uniform(0.82, 1.12, (n_, 1)), 0, 1)
    ca = cu.attributes.new('tint', 'FLOAT_COLOR', 'CURVE')
    ca.data.foreach_set('color', np.concatenate([col, np.ones((n_, 1))], axis=1).reshape(-1).astype(np.float32))
    m = bpy.data.materials.new('fur')
    m.use_nodes = True
    n = N(m.node_tree)
    for x in list(n.nodes):
        n.nodes.remove(x)
    at = n.new('ShaderNodeAttribute')
    at.attribute_name = 'tint'
    pb = n.new('ShaderNodeBsdfPrincipled')
    n.links.new(at.outputs['Color'], pb.inputs['Base Color'])
    pb.inputs['Roughness'].default_value = rough
    pb.inputs['Specular IOR Level'].default_value = 0.35
    pb.inputs['Sheen Weight'].default_value = 0.35
    tr = n.new('ShaderNodeBsdfTranslucent')
    n.links.new(at.outputs['Color'], tr.inputs['Color'])
    mx = n.new('ShaderNodeMixShader')
    mx.inputs[0].default_value = 0.38
    n.links.new(pb.outputs[0], mx.inputs[1])
    n.links.new(tr.outputs[0], mx.inputs[2])
    o = n.new('ShaderNodeOutputMaterial')
    n.links.new(mx.outputs[0], o.inputs[0])
    cu.materials.append(m)
    f = link(bpy.data.objects.new('fur', cu))
    return f


def lerpcol(a, b, t):
    a, b = np.array(lin(a)[:3]), np.array(lin(b)[:3])
    t = np.clip(t, 0, 1)[:, None]
    return a * (1 - t) + b * t


# ---------- backdrops ----------
def world_color(color='#05060F', strength=1.0):
    w = bpy.data.worlds.new('w')
    bpy.context.scene.world = w
    w.use_nodes = True
    bg = next(x for x in w.node_tree.nodes if x.type == 'BACKGROUND')
    bg.inputs[0].default_value = lin(color)
    bg.inputs[1].default_value = strength
    return w


def world_space(c1='#0B3B52', c2='#C2542B', c3='#FFC27A', base='#04060D', strength=1.0, stars=1.0, scale=1.4, seed=0.0, light=0.35, density=0.52, star_scale=260):
    """Deep space: a glowing gas cloud in two or three colours, with stars. The camera sees it at full strength;
    light bouncing around the scene gets less, so the studio lights stay in charge."""
    w = bpy.data.worlds.new('w')
    bpy.context.scene.world = w
    w.use_nodes = True
    n = N(w.node_tree)
    for x in list(n.nodes):
        n.nodes.remove(x)
    g = n.coord('Generated')
    v = n.mapping(g, (1, 1, 1), (seed, seed * 1.7, seed * 0.6))
    warp = n.noise(v, scale * 0.9, 5, 0.6, out=1)
    v2 = n.vmath('ADD', v, n.vmath('MULTIPLY', n.vmath('SUBTRACT', warp, (0.5, 0.5, 0.5)), (0.9, 0.9, 0.9)))
    f1 = n.noise(v2, scale, 10, 0.62)
    f2 = n.noise(n.mapping(v2, (1, 1, 1), (4.2, 1.3, 7.7)), scale * 1.6, 10, 0.6)
    a = n.maprange(f1, density - 0.08, density + 0.2, 0, 1, True)
    b = n.maprange(f2, density - 0.02, density + 0.22, 0, 1, True)
    col = n.mix(a, base, c1)
    col = n.mix(n.math('MULTIPLY', b, a), col, c2)
    core = n.math('MULTIPLY', n.maprange(f2, density + 0.10, density + 0.30, 0, 1, True), a)
    col = n.mix(core, col, c3)
    dust = n.maprange(n.noise(n.mapping(v2, (1, 1, 1), (9, 2, 1)), scale * 2.6, 9, 0.65), 0.46, 0.62, 0.0, 0.75, True)
    col = n.mix(n.math('MULTIPLY', dust, 0.7), col, base)
    if stars:
        d = n.voronoi(g, star_scale, rand=1.0)
        cr = n.voronoi(g, star_scale, out='Color', rand=1.0)
        r_, gg, bb = n.sep(cr)
        size = n.math('MULTIPLY', n.math('POWER', r_, 9.0), 0.20)
        s = n.math('LESS_THAN', d, n.math('ADD', size, 0.012))
        s = n.math('MULTIPLY', s, n.math('GREATER_THAN', gg, 0.55))
        tint = n.ramp(bb, [(0.0, '#9CC8FF'), (0.55, '#FFFFFF'), (1.0, '#FFD2A0')])
        sc = n.mix(1.0, tint, n.comb(n.math('MULTIPLY', s, 7.0 * stars), n.math('MULTIPLY', s, 7.0 * stars), n.math('MULTIPLY', s, 7.0 * stars)), 'MULTIPLY')
        col = n.mix(1.0, col, sc, 'ADD')
    lp = n.new('ShaderNodeLightPath')
    st = n.math('ADD', n.math('MULTIPLY', lp.outputs['Is Camera Ray'], strength * (1 - light)), strength * light)
    bg = n.new('ShaderNodeBackground')
    n.links.new(col, bg.inputs[0])
    n.links.new(st, bg.inputs[1])
    o = n.new('ShaderNodeOutputWorld')
    n.links.new(bg.outputs[0], o.inputs[0])
    return w


def backdrop(inner, outer, y=4.0, size=16, center=(0.0, 0.1), radius=0.42, strength=1.0, stars=True, seed=0):
    """A studio backdrop: a soft glow of colour behind the character, with a few out-of-focus stars."""
    m = bpy.data.materials.new('bd')
    m.use_nodes = True
    n = N(m.node_tree)
    for x in list(n.nodes):
        n.nodes.remove(x)
    co = n.coord('Object')
    x, yy, z = n.sep(co)
    dx = n.math('SUBTRACT', x, center[0] * size)
    dz = n.math('SUBTRACT', z, center[1] * size)
    d = n.math('SQRT', n.math('ADD', n.math('MULTIPLY', dx, dx), n.math('MULTIPLY', dz, dz)))
    t = n.maprange(d, 0.0, size * radius, 0, 1, True)
    wob = n.noise(n.mapping(co, (1, 1, 1), (seed, 0, seed * 2.0)), 0.35, 6, 0.6)
    t = n.math('ADD', t, n.math('MULTIPLY', n.math('SUBTRACT', wob, 0.5), 0.55), clamp=True)
    col = n.mix(t, inner, outer)
    if stars:
        v = n.voronoi(n.mapping(co, (1, 1, 1), (seed * 3.0, 0, 0)), 2.2)
        c2 = n.voronoi(n.mapping(co, (1, 1, 1), (seed * 3.0, 0, 0)), 2.2, out='Color')
        r_, g_, b_ = n.sep(c2)
        s = n.math('MULTIPLY', n.math('LESS_THAN', v, n.math('ADD', n.math('MULTIPLY', n.math('POWER', r_, 6.0), 0.09), 0.018)), n.math('GREATER_THAN', g_, 0.45))
        col = n.mix(n.math('MULTIPLY', s, 0.9), col, '#FFFFFF')
    e = n.new('ShaderNodeEmission')
    n.links.new(col, e.inputs[0])
    e.inputs[1].default_value = strength
    o = n.new('ShaderNodeOutputMaterial')
    n.links.new(e.outputs[0], o.inputs[0])
    s = size
    ob = mesh_ob('backdrop', [(-s, 0, -s), (s, 0, -s), (s, 0, s), (-s, 0, s)], [(0, 1, 2, 3)], m, False)
    ob.location = (0, y, 0)
    return ob


def studio(key='#FFF1DE', rim='#FF5E7E', rim2='#3FD8FF', kp=420, rp=900, r2p=700, fill=60, target=(0, 0, 0)):
    """Portrait lighting: a big soft key from the upper left, and two coloured lights from behind."""
    area((-2.6, -4.2, 3.4), target, 2.6, kp, key)
    area((3.0, 2.6, 1.8), target, 1.8, rp, rim)
    area((-3.2, 2.2, 0.6), target, 1.8, r2p, rim2)
    area((2.6, -4.0, -1.6), target, 3.0, fill, '#BFD8FF')


def still(path, engine=None):
    s = bpy.context.scene
    s.render.filepath = path
    t = time.time()
    bpy.ops.render.render(write_still=True)
    print('AM_DONE %s %.1fs' % (os.path.basename(path), time.time() - t), flush=True)


def argv():
    return sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
