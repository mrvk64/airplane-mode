# Is a show's loop seamless? Builds it and compares where everything is at the start and one step after the last frame.
# blender -b --factory-startup --python looptest.py -- shows...      (no rendering)
import os, sys, random, time, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import channels as C

def state():
    bpy.context.view_layer.update(); o_, m_ = {}, {}
    for o in bpy.context.scene.objects:
        sk = tuple(round(k.value, 3) for k in o.data.shape_keys.key_blocks) if o.type == 'MESH' and o.data.shape_keys else ()
        v = tuple(round(x, 3) for r in o.matrix_world for x in r)
        ex = (round(o.data.energy, 2), tuple(round(c, 3) for c in o.data.color)) if o.type == 'LIGHT' else (o.hide_render,)
        o_[o.name] = (o.data.name if o.data else '', v, sk, ex)
        if o.type == 'MESH' and len(o.data.vertices): o_[o.name] += (tuple(round(c, 3) for c in o.data.vertices[len(o.data.vertices) // 3].co),)
    for m in list(bpy.data.materials) + list(bpy.data.worlds):
        if m.node_tree:
            for n in m.node_tree.nodes:
                for i in n.inputs:
                    if hasattr(i, 'default_value') and not i.is_linked:
                        d = i.default_value; m_[(m.name, n.name, i.identifier)] = tuple(round(x, 3) for x in d) if hasattr(d, '__len__') and not isinstance(d, str) else (round(d, 3) if isinstance(d, float) else d)
    return o_, m_

for name in C.argv():
    try:
        t0 = time.time(); C.clear(); random.seed(7); C.setup(64, 96, 1); frames, up = getattr(C, 'ch_' + name)()
        up(0.0); a, am = state(); up(1.0 / frames); b, bm = state(); up(1.0 - 1.0 / frames); y, ym = state(); up(1.0); z, zm = state()
        places = {(v[0],) + v[1:] for v in a.values()}; jump = []
        for k in a:
            if k in z and a[k] != z[k] and z[k] not in places:      # an identical twin may have taken its place
                d = max(abs(p - q) for p, q in zip(a[k][1], z[k][1])); step = max(max(abs(p - q) for p, q in zip(a[k][1], b[k][1])), max(abs(p - q) for p, q in zip(y[k][1], z[k][1])))
                o = bpy.data.objects[k]; tiny = max(abs(s) for s in o.matrix_world.to_scale()) < .02
                jump.append((round(d, 3), k, o.type, 'step %.3f' % step, 'tiny' if tiny else '', 'at %.1f %.1f %.1f' % tuple(o.matrix_world.translation), 'other' if d < .002 else ''))
        mj = [(k, am[k], zm[k]) for k in am if k in zm and am[k] != zm[k]]
        jump.sort(reverse=True)
        print('AM_LOOP %-9s %s  %d objects, %d jump, %d colors jump  (%.0fs)' % (name, 'SEAMLESS' if not jump and not mj else 'LOOK', len(a), len(jump), len(mj), time.time() - t0), flush=True)
        for j in jump[:7]: print('AM_    ', *j, flush=True)
        for j in mj[:5]: print('AM_     color', j, flush=True)
    except Exception:
        print('AM_FAIL', name, flush=True); traceback.print_exc()
