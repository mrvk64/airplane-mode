"""Turns the finished renders into the files the app uses (site/space): export.py [stills|faces|tall ...]
Pictures get the finishing glow, portraits also a tight crop of the face for the small round pictures."""
import os, sys, cv2, numpy as np
from concurrent.futures import ThreadPoolExecutor
from grade import finish, load, save
FIN = 'E:/ClaudeWork/airplane-mode/space/final/'; OUT = 'M:/Airplane Mode/site/space/'
SCENES = 'diner sofa whale market mushrooms islands desert beach donut coffee cocktail pancakes hats spoon tuesday picnic snowglobe eyeflowers trophy laundry singularity giant eclipse wormkit wormafter pudding gravball rings nebula galaxy station rocketlot spaghetti void rave poster clones lecture marathon tvwall portal alley lesson'.split()
# where the face is in each portrait: middle x, middle y, size (all as a part of the picture)
FACE = dict(edna=(.5, .47, .74), blorp=(.5, .5, .72), hollis=(.5, .46, .60), gorb=(.49, .47, .62), zib=(.5, .43, .60), wub=(.5, .42, .62), vanta=(.5, .39, .68), brock=(.47, .42, .60),
    solenne=(.5, .5, .68), trip=(.5, .46, .68), fib=(.5, .43, .74), doug=(.5, .40, .56), jar=(.5, .47, .60), hayley=(.5, .52, .64), iris=(.5, .5, .78), soup=(.5, .46, .62),
    sputter=(.5, .52, .54), weather=(.5, .52, .64), thad=(.5, .42, .46), zaz=(.5, .38, .54), gill=(.5, .46, .54), fenn=(.5, .36, .62), gleeb=(.51, .43, .60), wta=(.5, .38, .54), remote=(.5, .5, .70),
    p_blip=(.5, .5, .74), p_noodle=(.5, .42, .58), p_moss=(.5, .48, .70), p_lava=(.5, .47, .76), p_astro=(.5, .47, .66), p_ghost=(.5, .49, .70), p_cubo=(.5, .50, .66), p_octo=(.5, .46, .64),
    p_cactus=(.5, .46, .68), p_moon=(.5, .48, .66), p_frog=(.5, .43, .62), p_tricat=(.5, .42, .62))


def still(n):
    im = load(FIN + n + '.png')[..., :3]
    return 's_%s %.0f KB q%d' % ((n,) + save(finish(im, .5, .16, 1.05), OUT + 's_%s.webp' % n, 88, 150))


def face(n):
    im = finish(load(FIN + n + '.png')[..., :3], .45, .10, 1.05); out = 'overheard' if n == 'remote' else n
    a = save(im, OUT + 'p_%s.webp' % out, 88, 70)
    h, w = im.shape[:2]; x, y, s = FACE[n]; s = min(s, 1); x0 = min(max(x - s / 2, 0), 1 - s); y0 = min(max(y - s / 2, 0), 1 - s)
    c = im[round(y0 * h):round((y0 + s) * h), round(x0 * w):round((x0 + s) * w)]
    c = cv2.resize(c, (256, 256), interpolation=cv2.INTER_AREA if c.shape[0] > 256 else cv2.INTER_CUBIC)
    b = save(c, OUT + 'a_%s.webp' % out, 84, 24)
    return '%s p %.0f KB, a %.0f KB' % (out, a[0], b[0])


def tall(n):
    src, dst, w, q, kb = {'harbor': ('harbor', 't_harbor', 1080, 88, 330), 'elsewhere': ('elsewhere', 't_elsewhere', 1080, 88, 330), 'wall': ('wallpaper', 'wall', 900, 78, 170)}[n]
    im = load(FIN + src + '.png')[..., :3]; h = round(im.shape[0] * w / im.shape[1]); im = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
    return '%s %.0f KB q%d' % ((dst,) + save(finish(im, .30 if n == 'harbor' else .5, .10, 1.05), OUT + dst + '.webp', q, kb))



# The channels' tall pictures (v_) and how far away everything in them is (d_, white is near)
VERT = 'E:/ClaudeWork/airplane-mode/space/final_tall/'


def vert(n, src=VERT):
    from depthmap import depthmap
    im = load(src + n + '.png')[..., :3]
    if im.shape[1] != 1080: im = cv2.resize(im, (1080, 1728), interpolation=cv2.INTER_CUBIC)
    a = save(finish(im, .5, .10, 1.05), OUT + 'v_%s.webp' % n, 86, 190)
    cv2.imwrite(OUT + 'd_%s.webp' % n, depthmap(src + n + '_z.npy'), [cv2.IMWRITE_WEBP_QUALITY, 88])
    return 'v_%s %.0f KB q%d, d_ %.1f KB' % (n, a[0], a[1], os.path.getsize(OUT + 'd_%s.webp' % n) / 1024)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); jobs = sys.argv[1:] or ['stills', 'faces', 'tall']; todo = []; only = [x for x in jobs if x not in ('stills', 'faces', 'tall', 'channels')]   # names: just these
    if 'stills' in jobs: todo += [(still, n) for n in SCENES if not only or n in only]
    if 'faces' in jobs: todo += [(face, n) for n in FACE]
    if 'tall' in jobs: todo += [(tall, n) for n in ('harbor', 'elsewhere', 'wall')]
    if 'channels' in jobs: todo += [(vert, f[:-4]) for f in sorted(os.listdir(VERT)) if f.endswith('.png') and (not only or f[:-4] in only)]
    cv2.setNumThreads(1)
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda j: j[0](j[1]), todo):
            print(r, flush=True)
    fs = [OUT + f for f in os.listdir(OUT)]; print(len(fs), 'files, %.1f MB' % (sum(map(os.path.getsize, fs)) / 1e6))
