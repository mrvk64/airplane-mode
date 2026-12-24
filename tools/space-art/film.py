"""film.py [even] shows... : grades a channel's frames (glow, vignette), saves the poster and encodes the film into the app.
With `even` only every second frame is used (12 pictures a second), for a first look while the others still render."""
import os, sys, subprocess, shutil, time, cv2
from concurrent.futures import ThreadPoolExecutor
from grade import finish, load, save
FR = 'E:/ClaudeWork/airplane-mode/space/frames/'; GR = 'E:/ClaudeWork/airplane-mode/space/graded/'; OUT = 'M:/Airplane Mode/site/space/'
EXE = 'C:/Program Files/Blender Foundation/Blender 5.3/blender.exe'
POSTER = dict(news=30, gleeb=20, cooking=60, tuesday=10, house=30, hat=20, sitting=60, pottery=40, aerobics=20, ride=30, goodnight=40, doug=10, eye=0, sputter=74, whale=36, soup=50, remote=20)
TIGHT = dict(remote='VERYLOW')   # flickering static: half the size, and nobody can see it in the noise


def one(j):
    n, f, w = j; src, dst = FR + n + '/' + f, GR + n + '/' + f
    if os.path.exists(dst) and os.path.getmtime(dst) > os.path.getmtime(src): return 0
    im = load(src)[..., :3]
    if im.shape[1] != w: im = cv2.resize(im, (w, round(im.shape[0] * w / im.shape[1])), interpolation=cv2.INTER_AREA)
    save(finish(im, .45, .12, 1.05), dst); return 1


if __name__ == '__main__':
    a = sys.argv[1:]; even = 'even' in a; crf = next((x[4:] for x in a if x.startswith('crf=')), None); shows = [x for x in a if x != 'even' and '=' not in x]
    cv2.setNumThreads(1)
    for n in shows:
        t = time.time(); os.makedirs(GR + n, exist_ok=True); fs = sorted(f for f in os.listdir(FR + n) if f.endswith('.png') and (not even or int(f[:3]) % 2 == 0))
        with ThreadPoolExecutor(3) as ex: k = sum(ex.map(one, [(n, f, 720) for f in fs]))
        use = GR + n
        if even:
            use = GR + n + '_even'; shutil.rmtree(use, ignore_errors=True); os.makedirs(use)
            for f in fs: os.link(GR + n + '/' + f, use + '/' + f)
        t1 = time.time(); tmp = GR + n + '.mp4'   # made beside the site folder, so that a build never picks up half a film
        pr = subprocess.run([EXE, '--background', '--factory-startup', '--python', 'E:/ClaudeWork/airplane-mode/space/art/encode.py', '--', use, tmp, '12' if even else '24', crf or TIGHT.get(n, 'MEDIUM')], capture_output=True, text=True, encoding='utf8', errors='replace', creationflags=0x08000000)
        print('\n'.join(l for l in pr.stdout.splitlines() + pr.stderr.splitlines() if 'AM_' in l or ('Error' in l and 'CUEW' not in l)) or 'no output', flush=True)
        if 'AM_FILM' not in pr.stdout: print(n, 'NOT MADE', flush=True); continue
        part = OUT + '../.film-part'; shutil.copyfile(tmp, part); os.replace(part, OUT + 'c_%s.mp4' % n); os.remove(tmp)
        L = 'E:/ClaudeWork/airplane-mode/space/standins.txt'; left = [x for x in open(L).read().split() if x != n] if os.path.exists(L) else []; open(L, 'w').write('\n'.join(left))
        p = '%03d.png' % min(POSTER.get(n, 0) // 2 * 2, (len(fs) * (2 if even else 1)) - 2); im = load(GR + n + '/' + p)[..., :3]
        print(n, '%d graded in %.0fs, film in %.0fs,' % (k, t1 - t, time.time() - t1), 'poster %.0f KB' % save(im, OUT + 'c_%s.webp' % n, 84, 110)[0], flush=True)
