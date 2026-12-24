"""Renders every channel's frames, one Blender at a time: first each second frame of all shows, then the ones between.
Resumable: frames that exist are skipped, so just run it again after a stop.  py films.py [shows...]"""
import os, subprocess, sys, time
ART = 'E:/ClaudeWork/airplane-mode/space/art'

def blender(script, args):
    """Start Blender quietly and pass on only my own lines and errors."""
    exe = 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe'
    pr = subprocess.Popen([exe, '--background', '--factory-startup', '--python', ART + '/' + script, '--'] + args,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf8', errors='replace', creationflags=0x08000000 | 0x00008000)   # above normal: one busy thread, on a PC with much else to do
    for line in pr.stdout:
        if ('AM_' in line or 'Error' in line or 'Traceback' in line or 'File "E' in line) and 'CUEW' not in line:
            print(line.rstrip(), flush=True)
    pr.wait()


ALL = 'news gleeb cooking goodnight whale ride tuesday hat house soup sputter aerobics sitting pottery doug eye remote'.split()
FRAMES = {n: 96 for n in 'gleeb soup cooking tuesday house hat sitting pottery aerobics remote ride'.split()}
OUT = 'E:/ClaudeWork/airplane-mode/space/frames'
if __name__ == '__main__':
    todo = sys.argv[1:] or ALL
    for part in ('even', 'odd'):
        for n in todo:
            total = FRAMES.get(n, 120); want = range(0 if part == 'even' else 1, total, 2)
            for attempt in range(2):
                miss = [i for i in want if not os.path.exists('%s/%s/%03d.png' % (OUT, n, i))]
                if not miss: break
                t = time.time(); blender('channels.py', [OUT, '720', '1152', '48', part, n])
                left = [i for i in want if not os.path.exists('%s/%s/%03d.png' % (OUT, n, i))]
                print('FILM %s %s %d frames in %.0fs, %d missing' % (part, n, len(miss) - len(left), time.time() - t, len(left)), flush=True)
    print('FILMS_ALLDONE', flush=True)
