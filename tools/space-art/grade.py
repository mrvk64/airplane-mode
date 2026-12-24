# grade.py <in.png> <out.webp|png> [w=960] [bloom=.5] [q=82] [vig=.16] [sat=1.05] [grain=.0] [maxkb=0]
# The finishing pass: light spills softly out of everything bright, a gentle vignette, then a small WebP.
import sys, os
import numpy as np, cv2


def srgb2lin(x):
    return np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055) ** 2.4)


def lin2srgb(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= .0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - .055)


def finish(im, bloom=.5, vig=.16, sat=1.05, thr=.62, grain=.0, seed=1):
    """im: float32 BGR 0..1 (display values). Returns the same."""
    h, w = im.shape[:2]
    L = srgb2lin(im.astype(np.float32)).astype(np.float32)
    lum = L @ np.array([.0722, .7152, .2126], np.float32)
    mx = L.max(2)
    k = np.clip((np.maximum(lum, mx * .72) - thr) / (1 - thr), 0, 1)[..., None]
    hot = L * k * (1 + 1.6 * k)
    glow = np.zeros_like(L)
    for s, a in ((.004, .34), (.012, .28), (.032, .22), (.080, .10)):
        glow += a * cv2.GaussianBlur(hot, (0, 0), max(.6, s * w))
    out = 1 - (1 - np.clip(L, 0, 1)) * (1 - np.clip(glow * bloom, 0, 1))
    if sat != 1:
        g = (out @ np.array([.0722, .7152, .2126], np.float32))[..., None]
        out = np.clip(g + (out - g) * sat, 0, 1)
    if vig:
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((x / w - .5) / .72) ** 2 + ((y / h - .5) / .72) ** 2)
        out *= (1 - vig * np.clip(d, 0, 1.2) ** 2.4)[..., None]
    o = lin2srgb(out)
    if grain:
        o = o + np.random.default_rng(seed).normal(0, grain, (h, w, 1))
    return np.clip(o, 0, 1).astype(np.float32)


def load(p):
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    im = im.astype(np.float32) / (65535. if im.dtype == np.uint16 else 255.)
    return im


def save(im, path, q=82, maxkb=0):
    a = im
    # a pinch of noise before rounding to 8 bits keeps dark gradients from banding
    b = np.clip(a * 255 + np.random.default_rng(3).uniform(-.5, .5, a.shape), 0, 255).round().astype(np.uint8)
    while True:
        cv2.imwrite(path, b, [cv2.IMWRITE_WEBP_QUALITY, q] if path.endswith('.webp') else [])
        kb = os.path.getsize(path) / 1024
        if not maxkb or kb <= maxkb or q <= 50:
            return kb, q
        q -= 4


if __name__ == '__main__':
    src, dst = sys.argv[1:3]
    o = dict(a.split('=') for a in sys.argv[3:])
    im = load(src)
    al = im[..., 3:] if im.shape[2] == 4 else None
    im = im[..., :3]
    if 'w' in o:
        w = int(o['w'])
        im = cv2.resize(im, (w, round(im.shape[0] * w / im.shape[1])), interpolation=cv2.INTER_AREA)
    im = finish(im, float(o.get('bloom', .5)), float(o.get('vig', .16)), float(o.get('sat', 1.05)), float(o.get('thr', .62)), float(o.get('grain', 0)))
    print(os.path.basename(dst), '%.0f KB q%d' % save(im, dst, int(o.get('q', 82)), int(o.get('maxkb', 0))))
