# Renders character portraits.  blender -b --factory-startup --python portraits.py -- <out dir> <size> <samples> id id ...
import sys, os, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from amlib import *
import cast_a
MODS = [cast_a]
for extra in ('cast_b', 'cast_c', 'players'):
    try:
        MODS.append(__import__(extra))
    except ModuleNotFoundError:
        pass

# id: (camera height, look height, lens, backdrop inner, backdrop outer, rim, rim2, key, exposure)
LOOK = {
    'edna':   (0.15, 0.10, 78, '#8FE3E0', '#1B4E8C', '#FFD27A', '#7FF0FF', '#FFF1DE', 0.0),
    'blorp':  (0.10, 0.02, 74, '#FF9A6B', '#5A1E6E', '#FFE27A', '#4FF0FF', '#FFFFFF', 0.1),
    'hollis': (0.25, 0.22, 62, '#1B2A6E', '#04050F', '#FF8A3C', '#5A7BFF', '#FFE9C8', 0.0),
    'gorb':   (0.15, 0.05, 66, '#FFB65A', '#C2402F', '#FFF08A', '#7FE8FF', '#FFF1DE', 0.0),
}
LOOK.update({k: v for m in MODS for k, v in getattr(m, 'LOOK', {}).items()})


def shoot(cid, out, size, samples):
    t0 = time.time()
    clear()
    random.seed(7)
    setup(size, size, samples, **({'view': VIEW.split('|')[0], 'look': (VIEW.split('|') + [None])[1]} if VIEW else {}))
    fn = next(getattr(m, cid) for m in MODS if hasattr(m, cid))
    fn()
    ch, lh, lens, bi, bo, rim, rim2, key, ex = LOOK[cid]
    bpy.context.scene.view_settings.exposure = ex
    world_color('#0A1024', 0.35)
    camera((0.35, -8.2, ch + 0.35), (0, 0, lh), lens)
    backdrop(bi, bo, strength=0.9, seed=len(cid) * 1.3 + ord(cid[0]) * 0.1, size=14, radius=0.30)
    studio(key=key, rim=rim, rim2=rim2)
    print('AM_BUILT %s %.1fs' % (cid, time.time() - t0), flush=True)
    still(os.path.join(out, cid + '.png'))


a = argv()
VIEW = os.environ.get('AMVIEW')
out, size, samples = a[0], int(a[1]), int(a[2])
os.makedirs(out, exist_ok=True)
for cid in a[3:]:
    try:
        shoot(cid, out, size, samples)
    except Exception:
        print('AM_FAIL', cid, flush=True)
        traceback.print_exc()
