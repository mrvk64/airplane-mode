"""Makes each channel's final 24-pictures-a-second film as soon as its last frame is there: py autofilm.py
Runs beside films.py and ends when every film is done. Grading runs early, encoding only when a show is complete."""
import os, subprocess, sys, time
from films import ALL, FRAMES, OUT as FR
SP = 'E:/ClaudeWork/airplane-mode/space'; DONE = SP + '/films_done.txt'; SITE = 'M:/Airplane Mode/site/space'
done = set(open(DONE).read().split()) if os.path.exists(DONE) else set()
t0 = time.time()
while len(done) < len(ALL) and time.time() - t0 < 4 * 3600:
    for n in ALL:
        if n in done: continue
        fs = ['%s/%s/%03d.png' % (FR, n, i) for i in range(FRAMES.get(n, 120))]
        if not all(os.path.exists(f) and os.path.getsize(f) > 1000 for f in fs): continue
        time.sleep(2)   # the last picture may still be being written
        r = subprocess.run([sys.executable, SP + '/art/film.py', n], capture_output=True, text=True, encoding='utf8', errors='replace', creationflags=0x08000000)
        ok = 'AM_' in r.stdout and os.path.getmtime('%s/c_%s.mp4' % (SITE, n)) > t0
        print(n, 'ok' if ok else 'PROBLEM', '%.0f KB' % (os.path.getsize('%s/c_%s.mp4' % (SITE, n)) / 1024), r.stdout.strip().replace('\n', ' | ')[-150:], r.stderr.strip()[-200:], flush=True)
        if ok:
            done.add(n); open(DONE, 'w').write(' '.join(sorted(done)))
        else: time.sleep(20)
    time.sleep(5)
print('AUTOFILM_ALLDONE', len(done), 'of', len(ALL), flush=True)
