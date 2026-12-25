# Tall versions of the scenes for the channels.  tallshots.py -- <out dir> <width> <height> <samples> <cpu|gpu> name[:key=value,...] ...
# Each scene is built as for its wide picture, then gets a camera of its own from TALL (or the wide one, a little wider).
import sys, os, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from amlib import *
from tallcams import TALL, dress


AIR = ('stm', 'cone')     # steam and light beams: made of a solid material that is mostly clear
SOLID = ('lesson',)       # scenes whose clear glass counts after all: a jar close by, with a wall far behind it


def depth(path, solid=False):
    """How far away everything is, as a small 32-bit picture (0 = nothing there). See-through things don't count."""
    s = bpy.context.scene
    m = bpy.data.materials.new('depth')
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    d, e, o = t.nodes.new('ShaderNodeCameraData'), t.nodes.new('ShaderNodeEmission'), t.nodes.new('ShaderNodeOutputMaterial')
    t.links.new(d.outputs['View Z Depth'], e.inputs['Strength'])
    t.links.new(e.outputs[0], o.inputs['Surface'])
    for ob in s.objects:
        if ob.type == 'LIGHT':
            ob.hide_render = True
        for sl in ob.material_slots:
            nt = sl.material and sl.material.node_tree
            if nt and any(n.bl_idname in ('ShaderNodeBsdfTransparent', 'ShaderNodeVolumePrincipled', 'ShaderNodeVolumeScatter', 'ShaderNodeEmission') and n.bl_idname != 'ShaderNodeEmission' for n in nt.nodes) and not (solid and sl.material.name.split('.')[0] == 'thin'):
                ob.hide_render = True
            if sl.material and sl.material.name.split('.')[0] in AIR:
                ob.hide_render = True
    s.view_layers[0].material_override = m
    if s.world and s.world.node_tree:
        for n in s.world.node_tree.nodes:
            if n.bl_idname == 'ShaderNodeBackground':
                for l in list(n.inputs['Strength'].links):
                    s.world.node_tree.links.remove(l)
                n.inputs['Strength'].default_value = 0
    c = s.cycles
    c.samples, c.use_denoising, c.use_adaptive_sampling, c.max_bounces, c.sample_clamp_direct = 4, False, False, 0, 0
    s.camera.data.dof.use_dof = False
    r = s.render
    r.resolution_x, r.resolution_y, r.filter_size = 405, 648, .5
    v = s.view_settings
    v.view_transform, v.look, v.exposure, v.gamma = 'Raw', 'None', 0, 1
    f = r.image_settings
    f.file_format, f.color_depth = 'OPEN_EXR', '32'
    r.filepath = path
    bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(path)                       # my picture tools can't read this format, numpy files they can
    px = np.empty(len(im.pixels), np.float32)
    im.pixels.foreach_get(px)
    np.save(path[:-4] + '.npy', px.reshape(im.size[1], im.size[0], -1)[::-1, :, 0])
    os.remove(path)


MODS = [__import__(m) for m in ('scenes_a', 'scenes_b', 'scenes_c', 'scenes_d')]
a = argv()
zonly = 'zonly' in a                                    # only the distances, the picture itself exists already
a = [x for x in a if x != 'zonly']
out, w, h, samples, dev = a[0], int(a[1]), int(a[2]), int(a[3]), a[4]
os.makedirs(out, exist_ok=True)
for name in a[5:]:
    try:
        t = time.time()
        clear()
        random.seed(7)
        setup(w, h, samples)
        s = bpy.context.scene
        if dev == 'cpu':
            s.cycles.device = 'CPU'
            s.cycles.denoising_use_gpu = False
        fn = next(getattr(m, name) for m in MODS if hasattr(m, name))
        own = 'tall' in fn.__code__.co_varnames[:fn.__code__.co_argcount]   # has a tall version of its own
        fn(tall=True) if own else fn()
        cam = s.camera
        dress(name)
        c = TALL.get(name)
        if own and c is None:
            c = 1.0
        if isinstance(c, (int, float)) or c is None:
            cam.data.lens *= (c or .85)
        else:
            old = cam
            cam = camera(*c)
            if len(c) < 4 and old.data.dof.use_dof:
                cam.data.dof.use_dof = True
                cam.data.dof.aperture_fstop = old.data.dof.aperture_fstop
                cam.data.dof.focus_distance = old.data.dof.focus_distance
        print('AM_BUILT %s %.1fs' % (name, time.time() - t), flush=True)
        t = time.time()
        if not zonly:
            still(os.path.join(out, name + '.png'))
        depth(os.path.join(out, name + '_z.exr'), name in SOLID)
        print('AM_TALL %s %.1fs' % (name, time.time() - t), flush=True)
    except Exception:
        print('AM_FAIL', name, flush=True)
        traceback.print_exc()
