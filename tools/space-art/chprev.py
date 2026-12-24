# Quick look at moments of the moving shows on the processor, so that a render on the graphics card isn't disturbed.
# blender -b --factory-startup --python chprev.py -- <out> <w> <h> <samples> name:0.2,0.6 ...
import os, sys, random, time, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import channels as C

a = C.argv(); out, w, h, samples = a[0], int(a[1]), int(a[2]), int(a[3])
os.makedirs(out, exist_ok=True)
for job in a[4:]:
    name, when = job.split(':')
    try:
        t0 = time.time(); C.clear(); random.seed(7); C.setup(w, h, samples)
        sc = bpy.context.scene; sc.cycles.seed = 3; sc.cycles.device = 'CPU'; sc.cycles.max_bounces = 5
        sc.render.threads_mode = 'FIXED'; sc.render.threads = max(4, (os.cpu_count() or 8) // 2)
        frames, up = getattr(C, 'ch_' + name)(); up(0.0); C.settle()
        for x in when.split(','):
            up(float(x)); bpy.context.view_layer.update()
            sc.render.filepath = os.path.join(out, '%s_%s.png' % (name, x.replace('.', '')))
            bpy.ops.render.render(write_still=True)
        print('AM_PREVIEW', name, '%.0fs' % (time.time() - t0), flush=True)
    except Exception:
        print('AM_FAIL', name, flush=True); traceback.print_exc()
