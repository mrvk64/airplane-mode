# Renders every final still that is not there yet at its final size. Safe to run again after a stop.
# finals.py [scenes|tall|cast|last ...]   (one Blender at a time)
import os, subprocess, sys
from PIL import Image
ART = 'E:/ClaudeWork/airplane-mode/space/art'; FIN = 'E:/ClaudeWork/airplane-mode/space/final'
SCENES = 'diner sofa whale market mushrooms islands desert beach donut coffee cocktail pancakes hats spoon tuesday picnic snowglobe eyeflowers trophy laundry singularity giant eclipse wormkit wormafter pudding gravball rings nebula galaxy station rocketlot spaghetti void rave poster clones lecture marathon alley lesson'.split()
CAST = 'edna blorp hollis gorb zib wub vanta brock solenne trip fib doug jar hayley iris soup sputter weather thad zaz gill fenn gleeb wta remote'.split()
PLAYERS = 'p_blip p_noodle p_moss p_lava p_astro p_ghost p_cubo p_octo p_cactus p_moon p_frog p_tricat'.split()
JOBS = {
    'scenes': ('shots.py', ['960', '720', '96'], (960, 720), SCENES),
    'tall': ('shots.py', ['1080', '2106', '96'], (1080, 2106), ['harbor', 'wallpaper']),
    'cast': ('portraits.py', ['640', '96'], (640, 640), CAST + PLAYERS),
    'last': ('shots.py', ['960', '720', '96'], (960, 720), ['tvwall', 'portal']),
    'gate': ('shots.py', ['1080', '2106', '96'], (1080, 2106), ['elsewhere']),
}
def blender(script, args):
    """Start Blender quietly and pass on only my own lines and errors."""
    exe = 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe'
    pr = subprocess.Popen([exe, '--background', '--factory-startup', '--python', ART + '/' + script, '--'] + args,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf8', errors='replace', creationflags=0x08000000)
    for line in pr.stdout:
        if ('AM_' in line or 'Error' in line or 'Traceback' in line or 'File "E' in line) and 'CUEW' not in line:
            print(line.rstrip(), flush=True)
    pr.wait()


for j in (sys.argv[1:] or ['scenes', 'tall', 'cast', 'last', 'gate']):
    script, args, size, names = JOBS[j]; todo = []
    for n in names:
        p = '%s/%s.png' % (FIN, n)
        try:
            ok = Image.open(p).size == size
        except Exception:
            ok = False
        if not ok:
            todo.append(n)
    print('AM_JOB', j, len(todo), 'to do', flush=True)
    for i in range(0, len(todo), 8):   # a fresh Blender every eight pictures keeps memory low
        blender(script, [FIN] + args + todo[i:i + 8])
print('AM_ALLDONE', flush=True)
