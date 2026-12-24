"""Turns the raw distances (<name>_z.npy) into the small grey pictures the app uses: white is near, black is far away."""
import os, cv2, numpy as np


def depthmap(path, size=(270, 432)):
    z = np.load(path).astype(np.float32); there = z > .05
    z = cv2.medianBlur(np.where(there, z, 1e4).astype(np.float32), 5)          # specks of dust go
    there = z < 5e3
    if there.sum() < 400: return np.zeros(size[::-1], np.uint8)
    inv = np.where(there, 1 / np.maximum(z, .05), 0)
    near = np.percentile(inv[there], 98.5); far = 0 if (~there).mean() > .02 else np.percentile(inv[there], 1)
    d = np.clip((inv - far) / max(near - far, 1e-6), 0, 1)
    # near things grow by a hair so that their edges move with them, then everything is softened a little
    d = cv2.dilate(d, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    d = cv2.GaussianBlur(d, (0, 0), 2.6)
    return (cv2.resize(d, size, interpolation=cv2.INTER_AREA) * 255 + .5).astype(np.uint8)


if __name__ == '__main__':
    import sys
    for p in sys.argv[2:]:
        cv2.imwrite(sys.argv[1] + '/' + os.path.basename(p).replace('_z.npy', '_d.png'), depthmap(p))
