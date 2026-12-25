"""Final tall pictures (1080 x 1728) with their distances, slipped in between two films: py tallfinals.py [names...]
Raises the hold flag, waits until the film queue pauses, renders what is missing, then lets the films go on."""
import os, sys, time
from films import blender
SP = 'E:/ClaudeWork/airplane-mode/space'; OUT = SP + '/final_tall'
NAMES = ('spoon tuesday void rocketlot poster station islands donut snowglobe laundry coffee pancakes beach eyeflowers clones gravball '
         'nebula galaxy giant singularity rings sofa market mushrooms desert cocktail trophy spaghetti rave lecture picnic portal lesson').split()
missing = lambda ns: [n for n in ns if not (os.path.exists('%s/%s.png' % (OUT, n)) and os.path.exists('%s/%s_z.npy' % (OUT, n)))]
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    want = sys.argv[1:] or NAMES
    open(SP + '/hold', 'w').close()
    try:
        t = time.time()
        while not os.path.exists(SP + '/held') and time.time() - t < 1500: time.sleep(1)
        print('AM_GO after waiting %.0fs, held: %s' % (time.time() - t, os.path.exists(SP + '/held')), flush=True)
        if os.path.exists(SP + '/held'):
            for attempt in range(2):
                todo = missing(want)
                for i in range(0, len(todo), 8): blender('tallshots.py', [OUT, '1080', '1728', '96', 'gpu'] + todo[i:i + 8])
    finally:
        os.remove(SP + '/hold')
    print('TALL_ALLDONE, missing:', missing(want), flush=True)
