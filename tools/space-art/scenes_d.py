# Scenes with writing in Wherish: the rainy street Zib found, and Professor Jar's language lesson.
from amlib import *
from scenelib import *
from scenes_b import person, wood, every
import cast_b, cast_c, players
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wherish.ttf')     # drawn by make-font.py


def signs(s, loc, size=.4, m=None, rot=(90, 0, 0), extrude=.010, align='CENTER', bevel=.005):
    """Text in the alien alphabet. An oo is one sign, a pair of eyes."""
    ob = cast_c.text(s.replace('oo', chr(0xE000)), loc, size, m, rot, extrude, align, bevel)
    ob.data.font = bpy.data.fonts.load(FONT, check_existing=True)
    ob.data.space_word = .8
    bpy.context.view_layer.update()
    return ob


def rounded(x, y, z, w, h, r, m, th=.016):
    """A neon tube around a sign."""
    pts = []
    for cx, cz, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        pts += [(x + cx + r * math.cos(rad(a0 + k * 30)), y, z + cz + r * math.sin(rad(a0 + k * 30)), th) for k in range(4)]
    return tube(pts + pts[:1], m=m, k=3, seg=8)


def neon_sign(rows, x, y, z, size, color, frame=None, wall=0, s=11, power=60, upright=False, back='#100A22'):
    """One sign over the street: rows of words (or one word written downwards), a dark board, a tube around it, and an arm to its wall."""
    m, dy, obs = glow(color, s), size * (1.12 if not upright else .86), []
    if upright:
        one = rows[0].replace('oo', chr(0xE000))
        obs = [signs(c, (x, y, z + ((len(one) - 1) / 2 - i) * dy), size, m) for i, c in enumerate(one)]
    else:
        obs = [signs(t, (x, y, z + ((len(rows) - 1) / 2 - i) * dy), size, m) for i, t in enumerate(rows)]
    w = max(o.dimensions[0] for o in obs) + size * .75
    h = dy * (len(obs) - 1) + size * 1.25
    box((x, y + .10, z), (w, .10, h), mat('sb', color=back, rough=.55), .05)
    if frame:
        rounded(x, y - .01, z, w - .10, h - .10, .10, glow(frame, s * .8), .013)
    if wall:
        for dz in (-.28, .28):
            x0 = x + (w / 2 if wall > 0 else -w / 2)
            cyl(((x0 + wall) / 2, y + .10, z + dz * h), .022, abs(wall - x0) + .05, mat('arm', color='#2A2440', rough=.35, metal=.8), (0, 90, 0), seg=16, bevel=0)
    point((x, y - .55, z - .1), power, color, .35).visible_glossy = False      # the letters are what shines in the puddles
    return w, h


def umbrella(x, y, z, r, color, tilt=(0, 0), down=1.0):
    """Eight ribs, eight panels, no wind."""
    d = lathe([(.001, .40 * r), (.30 * r, .37 * r), (.62 * r, .25 * r), (.88 * r, .09 * r), (r, -.02 * r), (.985 * r, -.03 * r), (.86 * r, .07 * r), (.60 * r, .225 * r), (.30 * r, .345 * r), (.001, .375 * r)],
              mat('um', color=color, rough=.22, coat=.9, sss=.3, emit=color, estr=.22), seg=8, smooth=False)
    st = tube([(0, 0, .50 * r, .010), (0, 0, -down, .010)], m=mat('st', color='#1A1428', rough=.3, metal=.6), k=2, seg=8)
    return group([d, st], (x, y, z), (tilt[0], tilt[1], 22))


def alley():
    """A street where every sign is in Wherish. The pink one says coffee. The green one says not coffee."""
    sky([(0, '#5A2A8C'), (.10, '#2B2A78'), (.40, '#10123F'), (1, '#050618')], stars=.8, light=.35)
    planet((-3.3, 60, 32.1), 4.6, ('#FFE3EC', '#F2B8D0', '#FFFFFF'), 'rock', '#FFC8E0', (10, 20, 0), seed=2.3, sun_dir=(.6, -.7, .3), emit=.85)
    planet((8.4, 72, 36.6), 2.3, ('#A8ECFF', '#7FB4F0', '#FFFFFF'), 'rock', '#9FE0FF', (0, 0, 0), seed=7.7, sun_dir=(.6, -.7, .3), emit=.8)
    terrain(12, 50, 300, lambda x, y: .018 * fbm(x * 1.6, y * 1.6, 4, 3),
            mat('wet', lambda n: (lambda h: {'color': n.ramp(h, [(.35, '#0C0A1C'), (.7, '#1E1A34')]), 'rough': n.maprange(n.noise(n.coord('Object'), .85, 6, .6), .44, .58, .015, .30, True),
                                             'normal': n.bump(n.noise(n.coord('Object'), 11, 6, .6), .07, .03)})(n.noise(n.coord('Object'), 2.0, 8)), coat=1, coatr=.02), (0, 18, 0))
    r = random.Random(5)
    lit = ['#FFC46A', '#FFB04F', '#FFD9A0', '#8FD8FF', '#FF9AC8']
    wall_m = [mat('w', lambda n, c=c: {'color': n.ramp(n.noise(n.mapping(n.coord('Object'), (1, 1, .25)), 2.4, 8), [(.3, c), (.75, c2)]), 'normal': n.bump(n.noise(n.coord('Object'), 16, 5), .15, .02)}, rough=.42, coat=.35)
              for c, c2 in (('#221A44', '#3A2C66'), ('#172447', '#2A3F6E'), ('#331A3C', '#5A2C58'), ('#14303A', '#24505A'))]
    dark, frame_m = mat('dk', color='#0C0A18', rough=.4, coat=.4), mat('fr', color='#15102A', rough=.5)
    for side in (-1, 1):
        for i in range(8):
            y, x, h = 1.2 + i * 3.1 + (.5 if side > 0 else 0), side * (2.35 + r.uniform(0, .22)), r.uniform(5.2, 8.4)
            box((x + side * 1.4, y, h / 2), (2.8, 3.02, h), wall_m[(i + (side > 0)) % 4], .06)
            for fl in range(1, int(h / 1.35)):                                  # windows, some of them awake
                for wy in (-.75, .75):
                    if r.random() < .22:
                        continue
                    z = .75 + fl * 1.28
                    box((x + side * .02, y + wy, z), (.10, .78, .86), frame_m, .02)
                    on = r.random() < .62
                    box((x - side * .035, y + wy, z), (.03, .62, .70), glow(r.choice(lit), r.uniform(.9, 2.4)) if on else dark, .01)
                    if on and r.random() < .6:
                        box((x - side * .055, y + wy + r.choice((-.18, .18)), z), (.012, .26, .70), mat('cu', color=r.choice(['#C8506E', '#3F8FA0', '#D8A04F']), rough=.9, emit='#FF9A5F', estr=.12), .005)
            box((x - side * .05, y - 1.0, .95), (.10, .82, 1.9), frame_m, .03)                    # a door
            c = r.choice(lit)
            box((x - side * .10, y - 1.0, 1.18), (.03, .60, 1.14), mat('dg', lambda n, c=c: {'color': c, 'emit': c, 'estr': n.maprange(n.sep(n.coord('Object'))[2], -.55, .5, .10, 1.0, True)}, rough=.18, coat=1), .01)
            for bz in (.61, .98, 1.36, 1.75): box((x - side * .12, y - 1.0, bz), (.04, .64, .035), frame_m, .006)       # bars across the glass
            for by in (-.31, 0, .31): box((x - side * .12, y - 1.0 + by, 1.18), (.04, .032, 1.16), frame_m, .006)
            box((x - side * .11, y - 1.0, .32), (.03, .52, .40), mat('dp', color='#3A2C5E', rough=.4, coat=.6), .02)
            ball((x - side * .15, y - .70, .92), .035, mat('kn', color='#FFD9A0', rough=.2, metal=1), seg=16)
            if r.random() < .55:                                                  # a lamp over the door
                ball((x - side * .20, y - 1.0, 2.08), .075, mat('dl', color='#FFE2B0', rough=.6, emit=c, estr=5), (1, 1, .8), seg=20)
            tube([(x - side * .09, y + 1.38, 0, .045), (x - side * .09, y + 1.38, h, .045)], m=mat('pp', color='#2B2546', rough=.3, metal=.7), k=2, seg=10)
            if r.random() < .7:
                bz = 1.5 + r.randrange(1, 4) * 1.28 - .62
                ay = y + r.choice((-.75, .75))
                box((x - side * .22, ay, bz), (.40, .62, .36), mat('ac', color='#4A4668', rough=.5), .04)
                for k in range(4): box((x - side * .22, ay - .315, bz - .11 + k * .073), (.30, .012, .026), dark, .003)
                torus((x - side * .425, ay, bz), .125, .012, mat('fg', color='#8A86B0', rough=.3, metal=.6), (0, 90, 0), seg=32, rseg=8)
                cyl((x - side * .42, ay, bz), .115, .012, dark, (0, 90, 0), seg=28, bevel=0)
    for i in range(9):                                                            # cables across the street, with rain on them
        y0, z0 = 1.5 + i * 2.1, 4.1 + (i * 37 % 17) / 9
        tube([(-2.5 + 5 * k / 8, y0 + .25 * math.sin(k + i), z0 - .42 * math.sin(math.pi * k / 8), .010) for k in range(9)], m=dark, k=3, seg=6)
    W = 2.4
    neon_sign(['kofoo'], -1.06, 2.9, 3.25, .86, '#FF3D9A', '#FFC24F', -W, 12, 120)
    neon_sign(['nu', 'kofoo'], 1.42, 3.7, 3.05, .56, '#5CFF8A', '#5CFF8A', W, 10, 90)
    neon_sign(['hubba', 'hubba'], 1.24, 7.2, 5.60, .62, '#3FA8FF', '#BFE8FF', W, 11, 150)
    neon_sign(['pabba'], 2.02, 1.9, 3.62, .40, '#FF9A2E', '#FF5F3D', W, 11, 60, upright=True)
    neon_sign(['snorfla'], -1.75, 10.6, 6.60, .56, '#B77BFF', None, -W, 11, 160)
    neon_sign(['wim flib'], 1.95, 11.4, 2.95, .38, '#FFE04F', '#FF5FB0', W, 11, 90)
    neon_sign(['dimf'], -1.72, 13.6, 2.95, .58, '#4FF0E0', '#4FF0E0', -W, 11, 130)
    neon_sign(['tum'], .22, 25.0, 4.1, 1.2, '#FFD23F', '#FF7A45', 0, 12, 420)
    # a counter with something hot on it
    wd = wood('#5A2A14', '#A8602E')
    box((1.86, 1.15, .50), (.95, 1.7, 1.0), wd, .04); box((1.80, 1.15, 1.03), (1.15, 1.9, .07), wood('#7A3F1E', '#C8864A'), .02)
    box((2.02, 1.15, 1.98), (1.0, 2.1, .06), mat('aw', lambda n: {'color': n.mix(n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', n.sep(n.coord('Object'))[1], 2.4)), .5), '#E8325A', '#FFF1E0')}, rough=.5, sss=.2, coat=.6), .02, (0, -16, 0))
    for k, c in enumerate(('#FF7A5F', '#5CE8D8', '#FFD25F')):
        lathe([(.001, 0), (.09, 0), (.17, .13), (.155, .13), (.08, .02), (.001, .02)], mat('bw', color=c, rough=.15, coat=1), (1.48, .62 + k * .52, 1.065), seg=36)
        ball((1.48, .62 + k * .52, 1.15), .135, mat('sp', color='#FFB25F', rough=.2, coat=1, emit='#FF8A3D', estr=.7), (1, 1, .30), seg=24)
    ball((1.86, .30, 1.72), .13, mat('ln', color='#FFC24F', rough=.7, emit='#FFB23F', estr=4), (1, 1, .85), seg=28)
    point((1.35, .75, 1.75), 46, '#FFB45A', .2); point((1.0, 1.6, 1.7), 22, '#FFC88A', .2)
    # on the corner: somebody has lost a sock
    box((2.90, .14, 2.02), (.80, .03, 1.10), mat('pa', lambda n: {'color': n.ramp(n.noise(n.coord('Object'), 5, 5), [(.3, '#E8CFA0'), (.7, '#FFF0CC')])}, rough=.8), .008, (0, 3, 0))
    ink = mat('ink', color='#4A1F5E', rough=.7)
    signs('flib', (2.89, .115, 2.33), .235, ink, (90, 0, 0), .004, bevel=.001)
    sk = mat('so', lambda n: {'color': n.mix(n.math('GREATER_THAN', n.math('FRACT', n.math('MULTIPLY', n.sep(n.coord('Object'))[2], 7.0)), .55), '#FF5F3D', '#FFE9D0')}, rough=.85)
    tube([(2.86, .10, 2.18, .070), (2.86, .10, 2.05, .068), (2.865, .10, 1.93, .072), (2.92, .10, 1.86, .072), (3.02, .10, 1.845, .066), (3.07, .10, 1.85, .040)], m=sk, k=3, seg=20)
    for k in range(5): box((2.62 + k * .135, .115, 1.585), (.118, .006, .17), mat('st', color='#FFF6DC', rough=.8), .003, (0, (k * 37 % 9) - 4, 0))
    ball((2.90, -.02, 2.80), .10, mat('l2', color='#FFD9A0', rough=.6, emit='#FFC46A', estr=7), (1, 1, .85), seg=28)
    point((2.88, -.25, 2.72), 16, '#FFC98A', .12)
    for k, (c, z) in enumerate((('#FF5F9E', 2.86), ('#FFC24F', 2.44), ('#4FE0E8', 2.04))):         # and lanterns on the other one
        ball((-2.55, -.50, z), .135, mat('pl', color=c, rough=.7, emit=c, estr=2.6), (1, 1, .82), seg=28)
        for dz in (-.112, .112): cyl((-2.55, -.50, z + dz), .055, .022, dark, seg=20, bevel=0)
    tube([(-2.55, -.50, 3.9, .008), (-2.55, -.50, 1.92, .008)], m=dark, k=2, seg=6)
    point((-2.45, -.85, 2.4), 16, '#FFA8C8', .2)
    # people who live here
    for nm, px, py, s, rz, c, tl in (('p_octo', -.62, 3.1, .50, 196, '#FF5F8A', (4, -7)), ('p_blip', .42, 5.6, .44, 172, '#4FD8E8', (-3, 6)), ('p_ghost', -.95, 9.2, .48, 10, '#FFD24F', (2, 4)), ('p_noodle', .75, 11.8, .50, 190, '#9A7BFF', (0, -5))):
        d = getattr(players, nm)()
        group([o for o in d['all'] if o], (px, py, 1.55 * s), (0, 0, rz), s)
        umbrella(px + .10, py - .05, 3.05 * s + .12, .62 * (s / .48), c, tl, 1.15 * s / .48)
    # rain: thin streaks in the air, small rings on the ground
    st = cyl((0, 0, -60), 1, 1, mat('rn', color='#CFE4FF', rough=.1, emit='#BFD8FF', estr=.55), seg=6, bevel=0)
    for _ in range(420):
        y = r.uniform(-2.6, 15) if r.random() < .75 else r.uniform(-3.2, 2)
        k = .0016 + .0004 * max(0, y + 3)
        copy(st, (r.uniform(-2.3, 2.3), y, r.uniform(0, 6.4)), (k, k, r.uniform(.16, .34)), (0, 5, 0))
    rg = torus((0, 0, -60), 1, .035, mat('rg', color='#E8F2FF', rough=.05, coat=1), seg=40, rseg=8)
    for _ in range(90):
        q = r.uniform(.03, .13)
        copy(rg, (r.uniform(-2.1, 2.1), r.uniform(-3.2, 8), .012), (q, q, q * .35))
    haze(30, '#7A3FA8', .50, 0, 8, 60, 34); haze(14.8, '#3A3F9E', .20, 0, 7, 40, 30); haze(8.4, '#5A2F8E', .09, 0, 6, 40, 30)
    area((0, 6, 9), (0, 7, 0), 5, 190, '#8A9AFF', shine=False); area((0, -4.4, 3.6), (0, 3, 1), 2.4, 130, '#E8B0FF', shine=False)
    area((-1.6, .3, 2.7), (-.3, 3.6, 1.0), 1.0, 90, '#FF9AD0', shine=False); area((1.6, 2.4, 2.6), (-.2, 4.4, .9), 1.0, 90, '#8FF0FF', shine=False)
    camera((.18, -5.0, 1.32), (.02, 8, 2.72), 29, 4.5, (0, 3.4, 2.2))


def lesson(tall=False):
    """Wherish for Visitors, lesson one, again. Please don't ask about Fish. The tall one has a tall board: a phone cuts 14 % off each side."""
    world_color('#16222A', .5)
    box((0, 5, 1), (20, .2, 16 if tall else 9), mat('wl', lambda n: {'color': n.mix(n.math('GREATER_THAN', n.sep(n.coord('Object'))[2], -1.55), '#7A4526', '#2F7F86')}, rough=.8), 0)
    box((0, 1, -2.55), (20, 10, .1), wood('#5A2E16', '#A8683A', .3, .5, (.6, 6, 1)), 0)
    bx, bz, bw, bh = (.2, 1.95, 5.5, 5.7) if tall else (.55, .95, 6.2, 3.5)
    box((bx, 4.8, bz), (bw + .4, .16, bh + .4), wood('#4A2210', '#8C4F2B'), .06)
    box((bx, 4.71, bz), (bw, .06, bh), mat('bb', lambda n: {'color': n.ramp(n.noise(n.mapping(n.coord('Object'), (1, 1, 1.7)), 1.5, 10, .66, .6), [(.3, '#15242E'), (.7, '#2C4654')])}, rough=.85), .01)
    ck, yk, pk, bk = (mat('ck', color=c, rough=1, emit=c, estr=e) for c, e in (('#FFFFFF', .42), ('#FFE27A', .45), ('#FF9AC0', .45), ('#8FE8FF', .55)))
    Y = 4.665
    def chalk(t, x, z, s, m, al='LEFT'):
        return cast_c.text(t, (x, Y, z), s, m, (90, 0, 0), .001, al, 0)
    def glyphs(t, x, z, s, m, al='LEFT'):
        return signs(t, (x, Y, z), s, m, (90, 0, 0), .001, al, 0)
    # the alphabet on the wall, as in every classroom
    ink = mat('ink', color='#35204F', rough=.7)
    for i, g in enumerate('abdefghijk'):
        x, z, t = (bx - 3.01 + i * .67, bz + bh / 2 + .72, (i * 53 % 7) - 3)
        box((x, 4.86, z), (.57, .03, .72), mat('cd', color=('#FF9DB4', '#FFD66B', '#86E4D4', '#9CCEFF', '#CDB2FF')[i % 5], rough=.75), .012, (0, t, 0))
        signs(g, (x, 4.835, z), .50, ink, (90, 0, 0), .001, bevel=0)
    if tall:
        glyphs('wherish', -2.2, 4.12, .80, yk); chalk('LESSON ONE, AGAIN', -2.18, 3.36, .27, yk)
        tube([(-2.2, Y, 3.66, .016), (-.8, Y, 3.70, .016), (1.0, Y, 3.65, .016)], m=yk, k=4, seg=6)
        glyphs('plim', -2.2, 2.72, .54, bk); chalk('= HELLO', -.72, 2.72, .36, ck)
        glyphs('plim plim', -2.2, 2.12, .54, bk); chalk('= GOODBYE', .62, 2.12, .36, ck)
    else:
        glyphs('wherish', -2.28, 2.20, .52, yk); chalk('LESSON ONE, AGAIN', .62, 2.22, .20, yk)
        tube([(-2.28, Y, 1.87, .012), (-1.2, Y, 1.90, .012), (.2, Y, 1.86, .012)], m=yk, k=4, seg=6)
        glyphs('plim', -2.28, 1.46, .46, bk); chalk('= HELLO', -.92, 1.46, .30, ck)
        glyphs('plim plim', -2.28, .92, .46, bk); chalk('= GOODBYE', .28, .92, .30, ck)
    def ring(x, z, q, m=ck, th=.012):
        torus((x, Y, z), q, th, m, (90, 0, 0), seg=60, rseg=6)
    def moon(x, z, q=.17):
        ring(x, z, q); ring(x - q * .32, z + q * .28, q * .20, th=.008); ring(x + q * .30, z - q * .22, q * .28, th=.008)
    if tall:
        glyphs('wim', -2.2, 1.52, .54, bk); chalk('=', -.98, 1.52, .36, ck); moon(-.36, 1.54, .21)
        glyphs('wim wim', -2.2, .93, .54, bk); chalk('=', .12, .93, .36, ck)
        glyphs('glibb', -.30, .34, .54, bk); chalk('=', 1.30, .34, .36, ck)
    else:
        glyphs('wim', 1.15, .36, .42, bk); chalk('=', 2.12, .36, .30, ck); moon(2.62, .38)
        glyphs('wim wim', .62, -.12, .42, bk); chalk('=', 2.26, -.12, .30, ck)
        glyphs('glibb', 1.05, -.60, .42, bk); chalk('=', 2.26, -.60, .30, ck)
    mx, mz, fx, fz, k = (.74, .94, 1.72, .34, 1.28) if tall else (2.72, -.11, 2.58, -.60, 1)
    for dx, dz, q in ((0, 0, .14), (.29, .06, .095), (.53, -.03, .12), (.77, .05, .08)):
        moon(mx + dx * k, mz + dz * k, q * k)
    f = [(fx + .27 * k * (1 - math.cos(t)), Y, fz + .12 * k * math.sin(t), .012 * k) for t in [math.pi * j / 10 for j in range(11)]]     # a fish, as far as anybody knows
    tube(f, m=pk, k=2, seg=6); tube([(p[0], p[1], 2 * fz - p[2], p[3]) for p in f], m=pk, k=2, seg=6)
    tube([(fx + dx * k, Y, fz + dz * k, .012 * k) for dx, dz in ((.54, 0), (.72, .12), (.69, 0), (.72, -.12), (.54, 0))], m=pk, k=1, seg=6); ball((fx + .12 * k, Y, fz + .035 * k), .018 * k, pk, seg=12)
    box((bx, 4.62, -.92), (bw + .1, .22, .08), wood(), .01)
    [cyl((x, 4.55, -.85), .035, .28, m, (0, 90, 12), seg=16, bevel=.005) for x, m in ((-1.2, ck), (-.7, yk), (.4, bk), (2.4 - .3 * tall, pk))]
    box((0, .6, -1.68), (5.4, 1.7, .16), wood('#6B3416', '#C07A42', .25, .8, (.6, 6, 1)), .04); [box((sx * 2.3, .6, -2.15), (.22, 1.4, .8), wood(), .03) for sx in (-1, 1)]
    jx = -.72 if tall else -.95
    person(cast_b, 'jar', (jx, .45, -.62), 10, .72)
    point((jx - .4, -.35, .25), 26, '#FFF6E8', .15); point((jx + .4, .75, -.05), 16, '#A0F0FF', .15); point((jx, -.75, -.75), 14, '#FFF1DE', .2)
    # the mug that started it all, and the rings it left
    mg = mat('mug', color='#FF7A5F', rough=.18, coat=1)
    lathe([(.001, 0), (.17, 0), (.19, .03), (.19, .40), (.175, .42), (.16, .40), (.16, .05), (.001, .04)], mg, (.42, .10, -1.60), seg=60)
    torus((.62, .10, -1.39), .105, .028, mg, (90, 0, 0), seg=40, rseg=14); cyl((.42, .10, -1.24), .158, .01, mat('cf', color='#3A1A0C', rough=.05, coat=1), seg=48, bevel=0)
    wt = mat('wt', color='#4A2410', rough=.03, coat=1)
    torus((-.02, -.12, -1.597), .17, .012, wt, seg=60, rseg=8, scale=(1, 1, .4)); ball((.17, -.04, -1.597), .035, wt, (1, 1, .2), seg=20); torus((.30, -.20, -1.597), .15, .010, wt, seg=60, rseg=8, scale=(1, 1, .4))
    # a globe, of somewhere
    planet((1.95, .55, -1.10), .215, ('#FFB25F', '#E8703F', '#FFE9C8'), 'gas', '#FFC89A', (18, 12, 0), seed=3.3, ring=dict(rot=(74, 16, 0), cols=('#FFE2B0', '#C88A6A', '#FFFFFF')), glow_s=.4, sun_dir=(-.5, -.7, .5))
    lathe([(.001, 0), (.20, 0), (.21, .03), (.05, .06), (.028, .10), (.028, .30), (.001, .30)], mat('gd', color='#D8A84A', rough=.22, metal=1), (1.95, .55, -1.60), seg=50)
    r = random.Random(3)
    for i, c in enumerate(('#C8323F', '#E8B03F', '#2B8E8C')):
        box((2.42, 1.02, -1.525 + i * .15), (.62 - i * .05, .50, .14), mat('bk', color=c, rough=.5), .02, (0, 0, (i * 41) % 17 - 8))
    # somebody has a question about Fish
    d = players.p_octo(); group([o for o in d['all'] if o], (1.18, .25, -1.60 + 1.55 * .29), (0, 0, 14), .29); point((1.2, -.7, -.9), 9, '#FFE0F4', .2)
    area((-3.5, -4, 4), (0, 0, -.4), 2.2, 620, '#FFF1DE', shine=False); area((4, 1.5, 3), (0, 1, 0), 1.6, 380, '#5CD8E8', shine=False); area((0, 1.4, 6.9), (.2, 4.7, 2.2), 2.6, 760, '#FFF6E0', shine=False) if tall else area((0, 2.6, 4.6), (.5, 4.7, .9), 2.4, 330, '#FFF6E0', shine=False)
    camera((.06, -6.6, .45), (.06, 2, .45), 34, 3.6, (0, .3, 0)) if tall else camera((.35, -6.6, .45), (.12, 2, .15), 38, 3.6, (0, .3, 0))
