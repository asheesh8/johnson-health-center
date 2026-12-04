"""Placeholder dawn-over-Lake-Champlain scene, drawn from the logo's own palette.
Swapped for the commissioned artwork when it arrives."""
import math, random

W, H = 1600, 1200
HORIZON = 900


def fbm(seed, octaves, base_freq, rough=0.5):
    r = random.Random(seed)
    terms = []
    amp = 1.0
    f = base_freq
    for _ in range(octaves):
        terms.append((amp, f, r.uniform(0, math.tau)))
        amp *= rough
        f *= 2.03
    norm = sum(a for a, _, _ in terms)

    def fn(x):
        return sum(a * math.sin(x * fr + ph) for a, fr, ph in terms) / norm
    return fn


def ridge(seed, base, amp, step=7, octaves=5, freq=0.004, peaky=0.0, env=None):
    fn = fbm(seed, octaves, freq)
    pts = []
    x = -20
    while x <= W + 20 + step:
        v = fn(x)
        if peaky:
            v = (1 - peaky) * v + peaky * (1 - 2 * abs(fbm(seed + 9, 3, freq * 1.7)(x)))
        e = env(x) if env else 1
        pts.append((x, base - amp * (v * 0.5 + 0.5) * e))
        x += step
    return pts


def poly(pts, bottom):
    d = 'M%d %d' % (pts[0][0], bottom)
    d += ''.join('L%.0f %.1f' % p for p in pts)
    d += 'L%d %d Z' % (pts[-1][0], bottom)
    return d


def smooth(pts, bottom):
    d = 'M%d %d L%.0f %.1f' % (pts[0][0], bottom, pts[0][0], pts[0][1])
    for i in range(1, len(pts) - 1):
        mx = (pts[i][0] + pts[i + 1][0]) / 2
        my = (pts[i][1] + pts[i + 1][1]) / 2
        d += 'Q%.0f %.1f %.0f %.1f' % (pts[i][0], pts[i][1], mx, my)
    d += 'L%.0f %.1f L%d %d Z' % (pts[-1][0], pts[-1][1], pts[-1][0], bottom)
    return d


def conifer(x, y, h, r):
    w = h * r.uniform(0.26, 0.34)
    tiers = max(4, int(h / 11))
    d = 'M%.1f %.1f' % (x, y - h)
    left, right = [], []
    for i in range(1, tiers + 1):
        t = i / tiers
        ty = y - h + h * t
        tw = w * (0.18 + 0.82 * t) * r.uniform(0.85, 1.1)
        right.append('L%.1f %.1f L%.1f %.1f' % (x + tw, ty, x + tw * 0.45, ty - h / tiers * 0.28))
        left.append((x - tw, ty, x - tw * 0.45, ty - h / tiers * 0.28))
    d += ''.join(right)
    d += 'L%.1f %.1f L%.1f %.1f' % (x + 2, y, x - 2, y)
    for lx, ly, ix, iy in reversed(left):
        d += 'L%.1f %.1f L%.1f %.1f' % (ix, iy, lx, ly)
    return d + 'Z'


def interp(pts, x):
    for a, b in zip(pts, pts[1:]):
        if a[0] <= x <= b[0]:
            t = (x - a[0]) / (b[0] - a[0])
            return a[1] + (b[1] - a[1]) * t
    return pts[-1][1]


def build():
    r = random.Random(11)
    sun_x, sun_y = 1010, 862
    o = []
    o.append('<svg class="scene__svg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">' % (W, H))
    o.append('''<defs>
<linearGradient id="sc-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BCC9E9"/><stop offset=".42" stop-color="#D8DAEE"/><stop offset=".68" stop-color="#EFD6D2"/><stop offset=".88" stop-color="#F0B9A8"/><stop offset="1" stop-color="#EBA898"/></linearGradient>
<radialGradient id="sc-glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF3CF" stop-opacity=".95"/><stop offset=".28" stop-color="#FEE7B5" stop-opacity=".55"/><stop offset="1" stop-color="#FEEDBD" stop-opacity="0"/></radialGradient>
<radialGradient id="sc-sun" cx=".5" cy=".5" r=".5"><stop offset=".3" stop-color="#FFF6DA"/><stop offset="1" stop-color="#F8E2A9"/></radialGradient>
<linearGradient id="sc-lake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EDB3A4"/><stop offset=".35" stop-color="#E9C9CC"/><stop offset="1" stop-color="#C3CDE6"/></linearGradient>
<linearGradient id="sc-path" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF1C9" stop-opacity=".9"/><stop offset="1" stop-color="#FFF1C9" stop-opacity="0"/></linearGradient>
<linearGradient id="sc-mist" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
</defs>''')
    o.append('<rect width="%d" height="%d" fill="url(#sc-sky)"/>' % (W, HORIZON + 4))
    # sun, glow and the logo's rays
    o.append('<g class="scene__sun">')
    o.append('<circle cx="%d" cy="%d" r="520" fill="url(#sc-glow)"/>' % (sun_x, sun_y))
    rays = []
    for i in range(13):
        a = math.pi + (i + 0.5) * math.pi / 13
        r1, r2 = 118, 118 + (64 if i % 2 else 104)
        rays.append('M%.1f %.1fL%.1f %.1f' % (sun_x + r1 * math.cos(a), sun_y + r1 * math.sin(a), sun_x + r2 * math.cos(a), sun_y + r2 * math.sin(a)))
    o.append('<path d="%s" stroke="#FFF3CF" stroke-width="3" stroke-linecap="round" opacity=".75" fill="none"/>' % ''.join(rays))
    o.append('<circle cx="%d" cy="%d" r="84" fill="url(#sc-sun)"/>' % (sun_x, sun_y))
    o.append('</g>')
    # Adirondacks across the lake
    layers = [
        (3, HORIZON - 34, 150, '#D3BFD3', 0.55, 0.0032),
        (8, HORIZON - 18, 120, '#B9AECD', 0.5, 0.0045),
        (21, HORIZON - 6, 84, '#9C9CC0', 0.4, 0.006),
        (34, HORIZON, 44, '#8189AD', 0.25, 0.009),
    ]
    for seed, base, amp, col, peaky, fr in layers:
        o.append('<path d="%s" fill="%s"/>' % (poly(ridge(seed, base, amp, peaky=peaky, freq=fr), HORIZON + 2), col))
    # lake
    o.append('<rect y="%d" width="%d" height="210" fill="url(#sc-lake)"/>' % (HORIZON, W))
    o.append('<path d="M%d %d L%d %d L%d %d L%d %d Z" fill="url(#sc-path)"/>' % (sun_x - 60, HORIZON, sun_x + 60, HORIZON, sun_x + 150, HORIZON + 200, sun_x - 150, HORIZON + 200))
    sh = []
    for i in range(46):
        y = HORIZON + 8 + r.random() ** 1.4 * 180
        x = r.uniform(0, W)
        ln = r.uniform(30, 150) * (0.5 + (y - HORIZON) / 180)
        sh.append('M%.0f %.0fh%.0f' % (x, y, ln))
    o.append('<path d="%s" stroke="#fff" stroke-opacity=".34" stroke-width="2" stroke-linecap="round" fill="none"/>' % ''.join(sh))
    o.append('<g class="scene__mist"><rect x="-200" y="%d" width="1100" height="16" rx="8" fill="url(#sc-mist)"/><rect x="760" y="%d" width="1000" height="12" rx="6" fill="url(#sc-mist)"/></g>' % (HORIZON - 12, HORIZON + 22))

    # Vermont shore: hills that open in the middle to show the water
    def valley(depth, centre=940, width=420):
        return lambda x: 1 - depth * math.exp(-((x - centre) / width) ** 2)

    def hills(seed, base, amp, depth, freq, centre=940, width=420):
        return ridge(seed, base, amp, step=40, octaves=3, freq=freq, env=valley(depth, centre, width))

    h1 = hills(5, 1040, 150, 0.95, 0.0031)
    h2 = hills(12, 1105, 150, 0.9, 0.0042, 900, 520)
    h3 = hills(19, 1190, 150, 0.72, 0.0036, 860, 640)
    o.append('<path d="%s" fill="#A6BA8A"/>' % smooth(h1, H))
    trees = []
    for i in range(70):
        x = r.choice([r.uniform(-10, 520), r.uniform(1290, 1610)])
        y = interp(h1, x) + 4
        trees.append(conifer(x, y, r.uniform(26, 52), r))
    o.append('<path d="%s" fill="#7F9A70"/>' % ''.join(trees))
    o.append('<path d="%s" fill="#86A073"/>' % smooth(h2, H))
    trees = []
    for i in range(56):
        x = r.choice([r.uniform(-10, 400), r.uniform(1360, 1610)])
        y = interp(h2, x) + 5
        trees.append(conifer(x, y, r.uniform(48, 96), r))
    o.append('<path d="%s" fill="#4F6F54"/>' % ''.join(trees))
    o.append('<path d="%s" fill="#5E7F5A"/>' % smooth(h3, H))
    trees = []
    for i in range(30):
        x = r.choice([r.uniform(-10, 250), r.uniform(1450, 1610)])
        y = interp(h3, x) + 6
        trees.append(conifer(x, y, r.uniform(90, 170), r))
    o.append('<path d="%s" fill="#2C4637"/>' % ''.join(trees))
    # the page's own paper rises as the last hill, so the scene pours into the page
    paper = ridge(27, 1178, 70, step=50, octaves=2, freq=0.0026)
    o.append('<path d="%s" fill="var(--paper)"/>' % smooth(paper, H + 2))
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    s = build()
    open('scene.svg', 'w').write(s.replace('var(--paper)', '#F8F1E3').replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" '))
    print(len(s))
