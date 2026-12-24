# Renders scenes.  shots.py -- <out dir> <width> <height> <samples> name name ...
import sys, os, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from amlib import *
MODS = []
for m in ('scenes_a', 'scenes_b', 'scenes_c'):
    try:
        MODS.append(__import__(m))
    except ModuleNotFoundError as e:
        if m not in str(e):
            raise
a = argv()
out, w, h, samples = a[0], int(a[1]), int(a[2]), int(a[3])
os.makedirs(out, exist_ok=True)
for name in a[4:]:
    try:
        t = time.time()
        clear()
        random.seed(7)
        setup(w, h, samples)
        next(getattr(m, name) for m in MODS if hasattr(m, name))()
        print('AM_BUILT %s %.1fs' % (name, time.time() - t), flush=True)
        still(os.path.join(out, name + '.png'))
    except Exception:
        print('AM_FAIL', name, flush=True)
        traceback.print_exc()
