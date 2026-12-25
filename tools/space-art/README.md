# How the space pictures and films are made

Everything in `site/space/` comes from these scripts: models, light and cameras are code, rendered with Cycles in
Blender 5.3. Nothing here is needed to build or run the app, only to change or add a picture.

The scripts keep their working files in `E:/ClaudeWork/airplane-mode/space` and write the finished files to
`M:/Airplane Mode/site/space`. Those two paths are at the top of each script; change them on another computer. They
were run from `E:/ClaudeWork/airplane-mode/space/art`, a copy of this folder. Python needs `numpy`, `opencv-python`
and `Pillow`. Only render with one Blender at a time: three at once made the graphics driver give up.

| Script | What it does |
| --- | --- |
| `amlib.py`, `scenelib.py` | The toolbox: shapes, fur, eyes, mouths, materials, lights, planets, cameras |
| `cast_a.py`, `cast_b.py`, `cast_c.py`, `players.py` | The 25 characters and the 12 aliens a player can be |
| `scenes_a.py`, `scenes_b.py`, `scenes_c.py`, `scenes_d.py` | The scenes in the feed, one function each; `scenes_d.py` has the two with alien writing in them |
| `make-font.py`, `wherish.ttf` | The alien alphabet: draws every sign, and writes the font for Blender and the smaller one for the app (`src/wherish.woff2`). Needs `fonttools`, `skia-pathops` and `brotli` |
| `channels.py` | The 17 animated shows, one function each (`ch_news`, `ch_soup`, ...) |
| `tallcams.py`, `tallshots.py` | Tall versions of the scenes for the channels, with a map of how near everything is |
| `portraits.py`, `shots.py` | Render portraits and scenes |
| `galaxy2d.py` | The galaxy picture, computed point by point without Blender |
| `finals.py`, `tallfinals.py`, `films.py` | Render everything that is still missing at full size; safe to stop and start again |
| `grade.py`, `depthmap.py`, `export.py` | The finishing glow, and the small WebP files for the app |
| `encode.py`, `film.py`, `autofilm.py` | Turn finished frames into H.264 films with a first picture |
| `looptest.py` | Checks without rendering that a show starts again without a jump: everything must stand where it stood |
| `render.sh` | Starts Blender in the background with one of these scripts and shows only their own lines |
| `tallprev.sh`, `chprev.py`, `sheet.py` | Rough previews on the processor (tall pictures, moments of a show), and many pictures on one sheet for looking. A tall phone cuts 11 to 14 % off each side of a tall picture: keep lettering away from the sides |

With `AM_CPU=1` in front, `shots.py` renders on the processor instead of the graphics card: slower (4 to 8 minutes for a
scene at full size), but it bothers nobody.

To change a scene: edit its function, look at it with `tallprev.sh 4 station`, delete its old picture from the
`final` or `final_tall` folder, run `finals.py scenes` or `tallfinals.py station`, then `export.py stills station` or
`export.py channels station`, and build the app. The build gives the new picture a new name, so phones fetch only that one.
