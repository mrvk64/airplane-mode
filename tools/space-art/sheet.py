# sheet.py <out.jpg> <columns> <cell width> files...   a contact sheet for looking at many pictures at once
import sys
from PIL import Image, ImageDraw
out, cols, cw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
import glob, os
fs = [f for a in sys.argv[4:] for f in (sorted(glob.glob(a)) if '*' in a else [a])]
ims = []
for f in fs:
    im = Image.open(f)
    if im.mode.startswith('I'):
        im = im.point(lambda v: v / 256)
    im = im.convert('RGB')
    im = im.resize((cw, round(im.height * cw / im.width)), Image.LANCZOS)
    ims.append((os.path.splitext(os.path.basename(f))[0], im))
ch = max(i.height for _, i in ims) + 14
rows = -(-len(ims) // cols)
sh = Image.new('RGB', (cols * cw, rows * ch), '#101018')
d = ImageDraw.Draw(sh)
for k, (n, im) in enumerate(ims):
    x, y = k % cols * cw, k // cols * ch
    sh.paste(im, (x, y))
    d.text((x + 4, y + ch - 13), n, fill='#fff')
sh.save(out, quality=90)
print(sh.size)
