"""The galaxy picture, computed on the processor without Blender: py galaxy2d.py [tall] [wide] [scale=1.0] [out=folder]
A spiral disc seen at an angle: warm middle, blue arms full of young stars, dark dust along their inner edges, pink
clouds where stars are being born, and some 150,000 single stars. Also writes the distances for the tall version."""
import math, os, sys, time
import numpy as np, cv2

FIN = 'E:/ClaudeWork/airplane-mode/space/final/'; TALL = 'E:/ClaudeWork/airplane-mode/space/final_tall/'
PITCH = math.radians(17.5); COT = 1 / math.tan(PITCH)
N = 2048


def tile(beta, seed, lo=1.5):
    """Cloudy noise that repeats without a seam, 0..1, middle .5."""
    rng = np.random.default_rng(seed)
    f = np.fft.rfft2(rng.normal(size=(N, N)).astype(np.float32))
    ky = np.fft.fftfreq(N, 1 / N)[:, None]; kx = np.fft.rfftfreq(N, 1 / N)[None, :]
    k = np.sqrt(ky * ky + kx * kx); k[0, 0] = 1
    a = np.fft.irfft2(f * np.where(k < lo, 0, k ** (-beta / 2)), s=(N, N)).astype(np.float32)
    a /= a.std()
    return np.clip(a / 6 + .5, 0, 1).astype(np.float32)


def look(t, u, v):
    """The noise at tile positions u, v (1 = one whole tile)."""
    return cv2.remap(t, np.mod(u, 1).astype(np.float32) * N, np.mod(v, 1).astype(np.float32) * N, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)


def ridge(n, w=.09):
    return np.exp(-((n - .5) / w) ** 2)


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


class View:
    """Where a pixel lands on the disc, and back. The disc has radius 1, its far side is up before the roll."""
    def __init__(s, w, h, cx, cy, radius, incl, roll, dist=3.4):
        s.w, s.h, s.cx, s.cy, s.R, s.D = w, h, cx * w, cy * h, radius, dist
        s.si, s.ci = math.sin(math.radians(incl)), math.cos(math.radians(incl)); s.cr, s.sr = math.cos(math.radians(roll)), math.sin(math.radians(roll))

    def plane(s):
        y, x = np.mgrid[0:s.h, 0:s.w].astype(np.float32)
        x = (x + .5 - s.cx) / s.R; y = -(y + .5 - s.cy) / s.R
        a = x * s.cr + y * s.sr; b = -x * s.sr + y * s.cr
        Y = b * s.D / np.maximum(s.D * s.ci - b * s.si, .05); X = a * (s.D + Y * s.si) / s.D
        return X, Y, a, b

    def screen(s, X, Y, Z=0):
        k = s.D / (s.D + Y * s.si - Z * s.ci); a = X * k; b = (Y * s.ci + Z * s.si) * k
        x = a * s.cr - b * s.sr; y = a * s.sr + b * s.cr
        return s.cx + x * s.R, s.cy - y * s.R, k


def arms(r, th, warp):
    """How much of an arm there is (0..1), and the dust lane along its inner edge."""
    psi = th + COT * np.log(r + .015) + warp
    c2 = np.cos(2 * psi); c4 = np.cos(4 * psi + 1.1)
    main = np.exp(1.9 * (c2 - 1)); side = np.exp(2.8 * (c4 - 1)) * ss(.26, .60, r) * .62
    lane = np.exp(6.5 * (np.cos(2 * (psi + .40)) - 1))
    return np.maximum(main, side), lane, psi


def splat(im, xs, ys, cols, sig):
    """Soft round lights of one size: put as points, then blurred together."""
    h, w = im.shape[:2]; f = max(1, int(sig / 2.5)); hh, ww = h // f + 2, w // f + 2
    p = np.zeros((hh, ww, 3), np.float32); ix = np.round(xs / f).astype(int); iy = np.round(ys / f).astype(int)
    ok = (ix >= 0) & (ix < ww) & (iy >= 0) & (iy < hh)
    np.add.at(p, (iy[ok], ix[ok]), cols[ok])
    p = cv2.GaussianBlur(p, (0, 0), sig / f) * (2 * math.pi * (sig / f) ** 2)
    im += cv2.warpAffine(p, np.float32([[f, 0, 0], [0, f, 0]]), (w, h), flags=cv2.INTER_LINEAR)


def points(im, xs, ys, cols):
    """Single stars, spread over the four nearest pixels."""
    h, w = im.shape[:2]; x0 = np.floor(xs).astype(int); y0 = np.floor(ys).astype(int); fx = (xs - x0)[:, None]; fy = (ys - y0)[:, None]
    for dx, dy, k in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
        x, y = x0 + dx, y0 + dy; ok = (x >= 0) & (x < w) & (y >= 0) & (y < h)
        np.add.at(im, (y[ok], x[ok]), (cols * k)[ok].astype(np.float32))


def paint(w, h, cx, cy, radius, incl, roll, seed=4, grain=1.0):
    """The light, linear, as RGB."""
    V = View(w, h, cx, cy, radius, incl, roll); X, Y, a, b = V.plane(); px = 1 / radius
    r = np.sqrt(X * X + Y * Y); th = np.arctan2(Y, X); lr = np.log(r + .015)
    soft, fine, fil = tile(3.4, seed), tile(2.5, seed + 1), tile(2.9, seed + 2)
    warp = (look(soft, X * .42 + .3, Y * .42) - .5) * 1.7 + (look(fine, X * .9, Y * .9 + .4) - .5) * .34
    arm, lane, psi = arms(r, th, warp)
    tau = 2 * math.pi
    along = lambda t, n, e, o=0.: look(t, lr * n / (e * math.sin(PITCH) ** 2 * tau) + o, psi / tau * n)      # stretched e times along the arms
    clump = along(soft, 3, 3.0); streak = along(fine, 4, 4.5, .37); puff = look(fine, X * 1.7 + .1, Y * 1.7 + .6); tiny = look(tile(1.9, seed + 3), X * 2.6, Y * 2.6)
    edge = 1 - ss(.72, 1.12, r + (clump - .5) * .5)
    disc = np.exp(-r / .30)
    # the arms: brighter where the noise clumps, thinner towards the outside
    cl = np.clip((clump - .5) * 2.2 + (streak - .5) * 2.0 + (puff - .5) * 1.6 + .50, 0, None)
    A = arm * (cl ** 1.7) * np.exp(-r / .50) * ss(.05, .20, r) * edge
    smooth = disc * edge * (.42 + .30 * puff + .35 * arm)
    # dust: a main lane along each arm, thin threads everywhere, feathers that leave the arms at a steeper angle
    psi2 = th + 1.25 * lr + warp * 1.6
    feather = ridge(look(fil, lr * 1.1 + .2, psi2 / tau * 3), .035) * ridge(look(soft, X * 1.1 + .7, Y * 1.1), .16)
    thread = ridge(along(fil, 3, 5.0, .11), .030) + .8 * ridge(along(fil, 5, 5.0, .63), .028)
    rough = np.clip(.35 + 1.5 * (along(fine, 6, 4.0, .81) - .25), 0, 2)
    dust = (2.0 * lane * rough + 1.45 * thread * (.25 + .75 * np.exp(-((r - .32) / .30) ** 2)) + 1.1 * feather) * ss(.045, .13, r) * (1 - ss(.70, 1.0, r))
    dust *= .55 + .9 * (tiny - .2)
    near = ss(.10, -.16, Y)[..., None]                                                     # the near side lies in front of the bright middle
    ext = np.float32([.62, .95, 1.45])
    T = np.exp(-dust[..., None] * ext)
    warm, cream, blue, deep, violet = (np.float32(c) for c in ((1.0, .62, .27), (1.0, .76, .47), (.36, .60, 1.0), (.17, .30, 1.0), (.50, .20, .95)))
    k = ss(.10, .55, r)[..., None]
    L = smooth[..., None] * (cream * (1 - k) + (blue * .45 + violet * .62) * k) * 1.10
    kk = ss(.25, .85, r)[..., None]
    L += A[..., None] * (blue * (1 - kk) + deep * kk) * 5.2
    L += (A ** 2.2)[..., None] * np.float32([.70, .86, 1.0]) * 2.6
    L *= T
    # the middle: a round, warm glow that gets steeply brighter
    rb = np.sqrt(a * a + (b * 1.30) ** 2)
    bulge = 6.0 * np.exp(-rb / .020) + 2.6 * np.exp(-rb / .058) + .80 * np.exp(-rb / .155)
    B = bulge[..., None] * (np.float32([1.0, .86, .60]) * np.exp(-rb / .07)[..., None] + warm * 1.05 * (1 - np.exp(-rb / .07)[..., None]))
    L += B * (T * near + (T * .35 + .65) * (1 - near))
    # a faint veil around everything
    L += (.026 * np.exp(-r / .50))[..., None] * np.float32([.50, .34, 1.0])

    rng = np.random.default_rng(seed + 9)
    def onarms(n, lo, hi, spread, off=0.):
        q = rng.uniform(lo ** .8, hi ** .8, n) ** 1.25; t = -COT * np.log(q + .015) + rng.integers(0, 2, n) * math.pi + rng.normal(off, spread, n)
        x, y = q * np.cos(t), q * np.sin(t); u, v, _ = V.screen(x, y); ui = np.clip(u, 0, w - 1).astype(int); vi = np.clip(v, 0, h - 1).astype(int)
        # the warp that bends the arms moves these along with them
        t = t - warp[vi, ui]; return q, *V.screen(q * np.cos(t), q * np.sin(t))
    glow = np.zeros((h, w, 3), np.float32)
    # pink clouds where stars are born, with a hot white-blue heart
    for n, sig, amp in ((420, .0021, 1.9), (170, .0038, 1.5), (60, .0066, 1.0), (16, .0115, .45)):
        q, u, v, z = onarms(n, .17, .86, .10, -.05); e = rng.lognormal(0, .5, n)[:, None] * amp * np.exp(-q / .9)[:, None]
        splat(glow, u, v, np.float32([1.0, .10, .34]) * e, max(.8, sig * radius)); splat(glow, u, v, np.float32([.85, .70, 1.0]) * e * .7, max(.6, sig * .32 * radius))
    # knots of young blue stars
    for n, sig, amp in ((1500, .0014, .62), (520, .0030, .42), (120, .0075, .22)):
        q, u, v, z = onarms(n, .12, 1.0, .17); e = rng.lognormal(0, .6, n)[:, None] * amp * np.exp(-q / .8)[:, None]
        splat(glow, u, v, np.float32([.52, .74, 1.0]) * e, max(.6, sig * radius))
    L += glow * (.35 + .65 * T) * np.clip(.35 + 1.7 * (tiny + puff - .75), .12, 2.0)[..., None]
    # single stars: everywhere in the disc, most of them in the arms, some above and below it
    n = int(150000 * grain); q = rng.exponential(.27, n); t = rng.uniform(0, tau, n); x, y = q * np.cos(t), q * np.sin(t); zz = rng.normal(0, .012 + .05 * np.exp(-q / .1), n)
    u, v, z = V.screen(x, y, zz); ui, vi = np.floor(u).astype(int), np.floor(v).astype(int); ok = (ui >= 0) & (ui < w) & (vi >= 0) & (vi < h) & (q < 1.15)
    u, v, q, ui, vi = u[ok], v[ok], q[ok], ui[ok], vi[ok]; keep = rng.random(len(u)) < .22 + .78 * arm[vi, ui]
    u, v, q, ui, vi = u[keep], v[keep], q[keep], ui[keep], vi[keep]
    e = np.minimum(rng.pareto(1.55, len(u)) + .25, 26)[:, None] * .17 * (px / .0010) ** -.5
    tint = np.where(rng.random((len(u), 1)) < np.clip(1.1 - 2.2 * q, .08, .9)[:, None], np.float32([1.0, .72, .40]), np.float32([.52, .72, 1.0]))
    st = np.zeros((h, w, 3), np.float32); points(st, u, v, tint * e * T[vi, ui].mean(1, keepdims=True) ** .5)
    L += st
    # far away: other galaxies, and the stars of our own neighborhood in front of everything
    m = int(900 * w * h / 1.9e6 * (1.9e6 / (w * h)) ** .5); st = np.zeros((h, w, 3), np.float32)
    points(st, rng.uniform(0, w - 2, m), rng.uniform(0, h - 2, m), np.minimum(rng.pareto(1.2, m) + .15, 14)[:, None] * .30 * np.float32([.86, .92, 1.0]))
    L += cv2.GaussianBlur(st, (0, 0), max(.55, .00055 * radius)) * 2.2
    return L, V, r, Y


def spikes(im, xs, ys, size, col):
    """A few near stars with the fine cross a telescope gives them."""
    h, w = im.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    for u, v, s, c in zip(xs, ys, size, col):
        dx, dy = np.abs(x - u) / s, np.abs(y - v) / s
        k = 1.5 * np.exp(-(dx * dx + dy * dy) * 9) + .20 / (1 + (dx * dx + dy * dy) * 60) * np.exp(-(dx + dy) * .8)
        k += .50 * (np.exp(-dx * 11 - dy * 1.15) + np.exp(-dy * 11 - dx * 1.15))
        im += k[..., None] * np.float32(c)


def develop(L, expo=1.0):
    """From light to a picture: bright parts roll off softly and lose color only slowly."""
    L = np.maximum(L * expo, 0); lum = (L @ np.float32([.2126, .7152, .0722]))[..., None]
    c = 1 - np.exp(-L); m = L / np.maximum(lum, 1e-5) * (1 - np.exp(-lum))
    o = np.clip(.52 * c + .48 * np.clip(m, 0, 1), 0, 1)
    o = np.maximum(o - .0035, 0) * 1.0035 + np.float32([.0012, .0010, .0042])
    return np.where(o <= .0031308, o * 12.92, 1.055 * o ** (1 / 2.4) - .055)


def make(kind, scale, out):
    t = time.time(); sup = 1.6 if scale >= .99 else 1.25
    W, H = (1080, 1728) if kind == 'tall' else SIZE
    W, H = round(W * scale), round(H * scale); w, h = round(W * sup), round(H * sup)
    if kind == 'tall': L, V, r, Y = paint(w, h, .47, .455, .80 * h / 2 * 1.18, 50, 56)
    else: L, V, r, Y = paint(w, h, .50, .47, .57 * w, 56, 17)
    f = sup * scale * (1.0 if kind == 'tall' else SIZE[0] / 1080)
    if kind == 'tall': spikes(L, [.84 * w, .13 * w, .70 * w], [.115 * h, .80 * h, .93 * h], [15 * f, 10 * f, 7 * f], [(.75, .88, 1.0), (1.0, .82, .60), (.8, .9, 1.0)])
    else: spikes(L, [.88 * w, .09 * w], [.16 * h, .82 * h], [12 * f, 8 * f], [(.75, .88, 1.0), (1.0, .82, .60)])
    im = cv2.resize(develop(L, 1.12).astype(np.float32), (W, H), interpolation=cv2.INTER_AREA)
    os.makedirs(out, exist_ok=True)
    cv2.imwrite(out + 'galaxy.png', (np.clip(im[..., ::-1], 0, 1) * 65535 + .5).astype(np.uint16))
    if kind == 'tall' and scale >= .99:
        inv = 1 / (V.D + Y * V.si) * (1 - ss(.45, 1.35, r)); inv = cv2.resize(inv.astype(np.float32), (W, H), interpolation=cv2.INTER_AREA)
        z = np.where(inv > .012, 1 / np.maximum(inv, 1e-3), 0).astype(np.float32); old = np.load(TALL + 'galaxy_z.npy') if os.path.exists(TALL + 'galaxy_z.npy') else None
        if old is not None and old.shape != z.shape: z = cv2.resize(z, old.shape[::-1], interpolation=cv2.INTER_NEAREST)
        np.save(out + 'galaxy_z.npy', z)
    print('AM_GALAXY %s %dx%d in %.0fs' % (kind, W, H, time.time() - t), flush=True)


SIZE = (1200, 900)
if __name__ == '__main__':
    a = sys.argv[1:]; opt = dict(x.split('=', 1) for x in a if '=' in x); kinds = [x for x in a if '=' not in x] or ['tall', 'wide']
    p = FIN + 'galaxy.png'
    if os.path.exists(p): SIZE = cv2.imread(p, cv2.IMREAD_UNCHANGED).shape[1::-1]
    for k in kinds: make(k, float(opt.get('scale', 1)), opt['out'].rstrip('/') + '/' + k + '/' if 'out' in opt else TALL if k == 'tall' else FIN)
