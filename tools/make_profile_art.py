"""Animated SVG art for the Pragya Innovation Labs GitHub profile (harshshah91011).

Look follows pragyailabs.com: slate "field" paper, navy ink, one orange accent
(#FA7A13), a geometric PRAGYA wordmark whose A's are open chevrons with an
orange dot, a particle-cloud प्रज्ञा, and a perspective grid floor.

GitHub shows SVGs in READMEs as images, so animation is CSS / SMIL only (no JS,
no web fonts). Elements rest in their final state, so viewers that don't
animate still see a finished picture. Every file is written twice: a light
version and a -dark version for <picture> + prefers-color-scheme.

Usage: python tools/make_profile_art.py [out_dir]   (default: assets)
"""
import math
import os
import random
import sys

SANS = "Montserrat, 'Segoe UI', -apple-system, Roboto, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, 'SF Mono', Menlo, Consolas, monospace"
DEVA = ("'Tiro Devanagari Sanskrit', 'Noto Serif Devanagari', 'Nirmala UI', "
        "'Kohinoor Devanagari', 'Devanagari MT', 'Noto Sans Devanagari', serif")
EASE = 'cubic-bezier(.16,1,.3,1)'
REDUCED = '@media (prefers-reduced-motion: reduce){*{animation:none!important}}'

THEMES = {
    'light': dict(bg='#E6E9EC', ink='#111A2E', accent='#FA7A13', glow='#F7F8FA', on_accent='#FFFFFF'),
    'dark': dict(bg='#0B1220', ink='#E6E9EC', accent='#FA7A13', glow='#18233D', on_accent='#FFFFFF'),
}

FIELDS = ['AI', 'Biology', 'Science', 'Defence', 'Mobility', 'Robotics', 'Sports', 'Social', 'Software']


# ---------------------------------------------------------------- helpers

def mix(a, b, t):
    """Hex colour t of the way from b to a (t=1 gives a)."""
    a, b = a.lstrip('#'), b.lstrip('#')
    out = []
    for i in (0, 2, 4):
        x, y = int(a[i:i + 2], 16), int(b[i:i + 2], 16)
        out.append(round(x * t + y * (1 - t)))
    return '#%02X%02X%02X' % tuple(out)


def palette(name):
    p = dict(THEMES[name])
    p['ink2'] = mix(p['ink'], p['bg'], .78)
    p['muted'] = mix(p['ink'], p['bg'], .58)
    p['rule'] = mix(p['ink'], p['bg'], .28)
    p['faint'] = mix(p['ink'], p['bg'], .12)
    return p


def f(x):
    return ('%.2f' % x).rstrip('0').rstrip('.')


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


BASE_CSS = f"""
.s{{font-family:{SANS}}}.m{{font-family:{MONO}}}.dv{{font-family:{DEVA}}}
.fade{{animation:fade 1s {EASE} both}}
.rise{{animation:rise 1s {EASE} both}}
.left{{animation:left .9s {EASE} both}}
.d{{stroke-dasharray:1 1;animation:draw 1.1s cubic-bezier(.65,0,.35,1) both}}
.pop{{transform-box:fill-box;transform-origin:center;animation:pop .7s cubic-bezier(.34,1.56,.64,1) both}}
.beat{{transform-box:fill-box;transform-origin:center;animation:beat 2.6s ease-in-out infinite}}
.blink{{animation:blink 1.6s ease-in-out infinite}}
.grow{{transform-box:fill-box;animation:grow .9s {EASE} both}}
.growr{{transform-box:fill-box;transform-origin:right;animation:grow .9s {EASE} both}}
.ping{{transform-box:fill-box;transform-origin:center;animation:ping 3s ease-out infinite}}
.f0{{animation:f0 7s ease-in-out infinite alternate}}
.f1{{animation:f1 9s ease-in-out infinite alternate}}
.f2{{animation:f2 6s ease-in-out infinite alternate}}
.f3{{animation:f3 11s ease-in-out infinite alternate}}
@keyframes fade{{from{{opacity:0}}}}
@keyframes rise{{from{{opacity:0;transform:translateY(16px)}}}}
@keyframes left{{from{{opacity:0;transform:translateX(-24px)}}}}
@keyframes draw{{from{{stroke-dashoffset:1}}}}
@keyframes pop{{from{{opacity:0;transform:scale(0)}}}}
@keyframes beat{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.3)}}}}
@keyframes blink{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
@keyframes grow{{from{{transform:scaleX(0)}}}}
@keyframes ping{{0%{{transform:scale(1);opacity:.55}}100%{{transform:scale(3);opacity:0}}}}
@keyframes f0{{to{{transform:translate(7px,-9px)}}}}
@keyframes f1{{to{{transform:translate(-8px,6px)}}}}
@keyframes f2{{to{{transform:translate(5px,8px)}}}}
@keyframes f3{{to{{transform:translate(-6px,-7px)}}}}
"""


def svg(w, h, body, p, css='', defs=''):
    card = (f'<rect width="{w}" height="{h}" rx="22" fill="{p["bg"]}"/>'
            f'<rect width="{w}" height="{h}" rx="22" fill="url(#glow)"/>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="21.5" fill="none" '
            f'stroke="{p["rule"]}" stroke-opacity=".55"/>')
    glow = (f'<radialGradient id="glow" cx=".72" cy=".25" r=".65">'
            f'<stop offset="0" stop-color="{p["glow"]}" stop-opacity=".9"/>'
            f'<stop offset="1" stop-color="{p["glow"]}" stop-opacity="0"/></radialGradient>')
    clip = f'<clipPath id="card"><rect width="{w}" height="{h}" rx="22"/></clipPath>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<style>{BASE_CSS}{css}{REDUCED}</style><defs>{glow}{clip}{defs}</defs>'
            f'{card}<g clip-path="url(#card)">{body}</g></svg>\n')


def delay(s):
    return f'animation-delay:{f(s)}s'


def eyebrow(x, y, text, p, d=0.1):
    return (f'<g class="fade" style="{delay(d)}"><rect x="{x}" y="{y - 9}" width="9" height="9" fill="{p["accent"]}"/>'
            f'<text class="m" x="{x + 18}" y="{y}" font-size="11.5" letter-spacing="2.2" fill="{p["muted"]}">'
            f'{esc(text)}</text></g>')


def particles(rnd, n, x0, y0, x1, y1, p, color=None, omin=.12, omax=.55, smin=1.4, smax=4.2):
    out = []
    for _ in range(n):
        s = rnd.uniform(smin, smax)
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        k = rnd.randrange(4)
        out.append(f'<rect class="f{k}" x="{f(x)}" y="{f(y)}" width="{f(s)}" height="{f(s)}" '
                   f'fill="{color or p["ink"]}" fill-opacity="{f(rnd.uniform(omin, omax))}" '
                   f'style="animation-delay:-{f(rnd.uniform(0, 9))}s"/>')
    return ''.join(out)


def grid_floor(p, x0, x1, top, bottom, vp_x, vp_y, uid, n_h=7, period=7.0, step=70, opacity=.5):
    """Perspective floor: lines run to a vanishing point, cross lines glide toward the viewer."""
    depth = bottom - top
    verts = []
    span = (x1 - x0)
    k = -int(span / step) - 6
    while k <= int(span / step) + 6:
        bx = vp_x + k * step
        verts.append(f'<line x1="{f(vp_x)}" y1="{f(vp_y)}" x2="{f(bx + (bx - vp_x) * 0.6)}" '
                     f'y2="{f(bottom + (bottom - vp_y) * 0.6)}"/>')
        k += 1
    hs = ''.join(
        f'<line class="h{uid}" x1="{x0}" y1="{top}" x2="{x1}" y2="{top}" style="animation-delay:-{f(i * period / n_h)}s"/>'
        for i in range(n_h))
    css = (f'.h{uid}{{animation:h{uid} {f(period)}s cubic-bezier(.55,0,1,.45) infinite}}'
           f'@keyframes h{uid}{{0%{{transform:translateY(0);opacity:0}}25%{{opacity:1}}'
           f'100%{{transform:translateY({depth + 4}px);opacity:1}}}}')
    defs = (f'<linearGradient id="fm{uid}" gradientUnits="userSpaceOnUse" x1="0" y1="{top}" x2="0" y2="{bottom}">'
            f'<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>'
            f'<mask id="m{uid}"><rect x="{x0}" y="{top}" width="{x1 - x0}" height="{depth}" fill="url(#fm{uid})"/></mask>'
            f'<clipPath id="c{uid}"><rect x="{x0}" y="{top}" width="{x1 - x0}" height="{depth}"/></clipPath>')
    body = (f'<g clip-path="url(#c{uid})"><g mask="url(#m{uid})" stroke="{p["ink"]}" stroke-opacity="{opacity}" '
            f'stroke-width="1" class="fade" style="{delay(.4)}">{"".join(verts)}{hs}</g></g>')
    return body, css, defs


# ---------------------------------------------------------------- wordmark

# Letters on a 100-unit-tall box, drawn as 14-unit strokes, clipped to the box so
# chevron feet and the Y's arms end flat like the Michroma logo on the site.
LETTERS = {
    'P': (78, ['M7 100V7H48A23 23 0 0 1 48 53H7']),
    'R': (82, ['M7 100V7H48A23 23 0 0 1 48 53H7', 'M42 53L82 108']),
    'A': (92, ['M0 108L46 9L92 108']),
    'G': (100, ['M85.2 25.3A43 43 0 1 0 93 50H56']),
    'Y': (90, ['M0 -6L45 50L90 -6', 'M45 50V100']),
}
GAP = 22


def wordmark(x, y, scale, p, start=0.3, uid='wm'):
    paths, dots = [], []
    cx = 0
    for i, ch in enumerate('PRAGYA'):
        w, ds = LETTERS[ch]
        for j, d in enumerate(ds):
            paths.append(f'<path class="d" pathLength="1" d="{d}" transform="translate({cx} 0)" '
                         f'style="{delay(start + i * .16 + j * .22)}"/>')
        if ch == 'A':
            dots.append(cx + 46)
        cx += w + GAP
    total = cx - GAP
    dot_svg = ''.join(
        f'<g class="pop" style="{delay(start + 1.35 + k * .15)}"><circle class="beat" cx="{dx}" cy="76" r="8.5" '
        f'fill="{p["accent"]}" style="animation-delay:{f(3 + k * 1.3)}s"/></g>' for k, dx in enumerate(dots))
    clip = f'<clipPath id="{uid}"><rect width="{total}" height="100"/></clipPath>'
    body = (f'<g transform="translate({f(x)} {f(y)}) scale({f(scale)})">'
            f'<g clip-path="url(#{uid})" fill="none" stroke="{p["ink"]}" stroke-width="14" stroke-miterlimit="10">'
            f'{"".join(paths)}</g>{dot_svg}</g>')
    return body, clip, total * scale


# ---------------------------------------------------------------- hero

def hero(p):
    W, H = 1000, 520
    rnd = random.Random(11)
    body, css, defs = [], '', ''

    # floor first so everything sits on it
    floor, fcss, fdefs = grid_floor(p, 0, W, 432, H, 500, 300, 'h', opacity=.45)
    body.append(floor)
    css += fcss
    defs += fdefs

    # top row
    body.append(eyebrow(50, 62, 'RESEARCH & DEVELOPMENT LAB', p))
    body.append(f'<text class="s fade" x="950" y="62" text-anchor="end" font-size="12.5" fill="{p["muted"]}" '
                f'word-spacing="9" style="{delay(.3)}">{" ".join(FIELDS)}</text>')

    # wordmark + INNOVATION LABS
    wm, wclip, ww = wordmark(50, 100, .72, p)
    defs += wclip
    body.append(wm)
    mid = 50 + ww / 2
    body.append(f'<rect class="growr" x="50" y="203" width="70" height="2.5" fill="{p["accent"]}" style="{delay(1.9)}"/>')
    body.append(f'<rect class="grow" x="{f(50 + ww - 70)}" y="203" width="70" height="2.5" fill="{p["accent"]}" style="{delay(1.9)}"/>')
    body.append(f'<text class="s fade" x="{f(mid)}" y="211" text-anchor="middle" font-size="15.5" font-weight="500" '
                f'textLength="{f(ww - 180)}" lengthAdjust="spacing" fill="{p["ink"]}" style="{delay(1.8)}">INNOVATION LABS</text>')

    # tagline + copy
    body.append(f'<text class="s rise" x="50" y="276" font-size="38" font-weight="700" fill="{p["ink"]}" '
                f'letter-spacing="-.5" style="{delay(2.1)}">Make human life easy.</text>')
    lines = ['Research and development across artificial intelligence,',
             'biology, physical sciences, defence, mobility, robotics,',
             'sports science, social science and everyday software.']
    for i, t in enumerate(lines):
        body.append(f'<text class="s rise" x="50" y="{312 + i * 22}" font-size="15" fill="{p["ink2"]}" '
                    f'style="{delay(2.3 + i * .08)}">{esc(t)}</text>')

    # buttons (the whole image links to the site in the README)
    body.append(f'<g class="rise" style="{delay(2.7)}">'
                f'<rect x="50" y="378" width="206" height="42" rx="5" fill="{p["ink"]}"/>'
                f'<text class="s" x="153" y="404" text-anchor="middle" font-size="14.5" font-weight="600" fill="{p["bg"]}">'
                f'See what we work on</text>'
                f'<rect x="268" y="378.5" width="188" height="41" rx="5" fill="none" stroke="{p["ink"]}" stroke-width="1.3"/>'
                f'<text class="s" x="362" y="404" text-anchor="middle" font-size="14.5" font-weight="600" fill="{p["ink"]}">'
                f'Read our research</text></g>')

    # particle glyph
    tile = 15
    sq = []
    for _ in range(11):
        s = rnd.uniform(1.1, 3.0)
        sq.append(f'<rect x="{f(rnd.uniform(0, tile - s))}" y="{f(rnd.uniform(0, tile - s))}" width="{f(s)}" '
                  f'height="{f(s)}" fill-opacity="{f(rnd.uniform(.35, .95))}"/>')
    defs += (f'<pattern id="pts" width="{tile}" height="{tile}" patternUnits="userSpaceOnUse">'
             f'<g fill="{p["ink"]}">{"".join(sq)}</g>'
             f'<animateTransform attributeName="patternTransform" type="translate" from="0 0" to="{tile} {tile}" '
             f'dur="7s" repeatCount="indefinite"/></pattern>')
    gx, gy = 752, 292
    body.append(f'<g class="fade" style="animation-duration:2.2s;{delay(.6)}">'
                f'<text class="dv" x="{gx}" y="{gy}" text-anchor="middle" font-size="168" font-weight="600" '
                f'fill="{p["ink"]}" fill-opacity=".1">प्रज्ञा</text>'
                f'<text class="dv" x="{gx}" y="{gy}" text-anchor="middle" font-size="168" font-weight="600" '
                f'fill="url(#pts)">प्रज्ञा</text></g>')
    body.append(f'<g class="fade" style="{delay(.9)}">{particles(rnd, 70, 560, 120, 960, 350, p, omax=.42)}</g>')

    # annotations, like the site's pra / jñā callouts
    for (lx, label, sub, tx, ty, d) in [(612, 'pra', 'forth, beyond', 688, 222, 2.6),
                                        (872, 'jñā', 'to know', 812, 222, 2.8)]:
        body.append(f'<g class="fade" style="{delay(d)}">'
                    f'<text class="s" x="{lx}" y="104" text-anchor="middle" font-size="15" font-weight="700" fill="{p["ink"]}">{label}</text>'
                    f'<text class="s" x="{lx}" y="122" text-anchor="middle" font-size="12.5" fill="{p["muted"]}">{sub}</text></g>')
        body.append(f'<path class="d" pathLength="1" d="M{lx} 138L{tx} {ty}" stroke="{p["ink"]}" stroke-width="1" '
                    f'fill="none" style="{delay(d + .1)}"/>')
        body.append(f'<g class="pop" style="{delay(d + .9)}"><rect x="{tx - 4}" y="{ty - 4}" width="8" height="8" '
                    f'fill="{p["bg"]}" stroke="{p["ink"]}" stroke-width="1.2"/></g>')

    body.append(f'<text class="s fade" x="600" y="392" font-size="13.5" fill="{p["ink2"]}" style="{delay(3.1)}">'
                f'<tspan class="dv" font-weight="700" fill="{p["ink"]}">प्रज्ञा</tspan> '
                f'<tspan font-style="italic">(prajñā)</tspan> is Sanskrit for insight:</text>')
    body.append(f'<text class="s fade" x="600" y="412" font-size="13.5" fill="{p["ink2"]}" style="{delay(3.2)}">'
                f'understanding that comes from seeing a thing clearly.</text>')
    return svg(W, H, ''.join(body), p, css, defs)


# ---------------------------------------------------------------- marquee

def marquee(p):
    W, H, fs = 1000, 84, 28
    items = ['Artificial intelligence', 'BIOLOGY', 'Physical sciences', 'DEFENCE', 'Mobility',
             'ROBOTICS', 'Sports science', 'SOCIAL SCIENCE', 'Everyday software']
    seq, x, y = [], 0.0, 53
    for s in items:
        caps = s.isupper()
        w = len(s) * fs * (.86 if caps else .465)
        style = ('font-weight="700" letter-spacing="4"' if caps else 'font-style="italic" font-weight="400"')
        seq.append(f'<text x="{f(x)}" y="{y}" font-size="{fs}" {style} textLength="{f(w)}" lengthAdjust="spacing" '
                   f'fill="{p["ink"]}">{s}</text>')
        x += w + 28
        seq.append(f'<circle cx="{f(x)}" cy="{y - 9}" r="4.5" fill="{p["accent"]}"/>')
        x += 32
    sw = x
    seq = ''.join(seq)
    track = ''.join(f'<g transform="translate({f(i * sw)} 0)">{seq}</g>' for i in range(3))
    css = (f'.trk{{animation:trk {f(sw / 70)}s linear infinite}}'
           f'@keyframes trk{{to{{transform:translateX(-{f(sw)}px)}}}}')
    defs = ('<linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            '<stop offset=".07" stop-color="#fff"/><stop offset=".93" stop-color="#fff"/>'
            '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<mask id="em"><rect width="{W}" height="{H}" fill="url(#edge)"/></mask>')
    body = (f'<line x1="0" y1="12.5" x2="{W}" y2="12.5" stroke="{p["rule"]}"/>'
            f'<line x1="0" y1="{H - 12.5}" x2="{W}" y2="{H - 12.5}" stroke="{p["rule"]}"/>'
            f'<g mask="url(#em)"><g class="s trk">{track}</g></g>')
    return svg(W, H, body, p, css, defs)


# ---------------------------------------------------------------- junctions

def junctions(p):
    W, H = 1000, 500
    rnd = random.Random(5)
    body, css, defs = [], '', ''
    body.append(eyebrow(50, 72, 'HOW WE WORK', p))
    for i, t in enumerate(['Most labs pick a lane.', 'We work at the junctions.']):
        body.append(f'<text class="s rise" x="50" y="{122 + i * 40}" font-size="31" font-weight="700" '
                    f'letter-spacing="-.4" fill="{p["ink"] if i == 0 else p["accent"]}" style="{delay(.2 + i * .12)}">{t}</text>')
    para = ['A robot needs a model to see, a material to stand',
            'on and a battery to move. An athlete needs biology,',
            'sensors and software at once.',
            '',
            'Breakthroughs rarely respect department lines, so',
            'we put people from all of those fields in one lab,',
            'at the same table, on the same problems.']
    for i, t in enumerate(para):
        if t:
            body.append(f'<text class="s rise" x="50" y="{212 + i * 23}" font-size="15" fill="{p["ink2"]}" '
                        f'style="{delay(.45 + i * .06)}">{esc(t)}</text>')
    for i, (num, lab) in enumerate([('9', 'fields'), ('1', 'lab'), ('1', 'aim: make human life easy')]):
        x = 50 + i * 100
        body.append(f'<g class="rise" style="{delay(1 + i * .12)}">'
                    f'<text class="s" x="{x}" y="420" font-size="44" font-weight="700" fill="{p["accent"]}">{num}</text>'
                    f'<text class="m" x="{x}" y="446" font-size="11.5" letter-spacing="1" fill="{p["muted"]}">{esc(lab)}</text></g>')

    # network
    cx, cy, r = 742, 238, 150
    pts = []
    for k in range(9):
        a = math.radians(-90 + k * 40)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a), a))
    chords = []
    for i in range(9):
        for j in range(i + 1, 9):
            chords.append(f'<line x1="{f(pts[i][0])}" y1="{f(pts[i][1])}" x2="{f(pts[j][0])}" y2="{f(pts[j][1])}"/>')
    body.append(f'<g class="fade" style="{delay(.3)}" stroke="{p["rule"]}" stroke-width="1" stroke-opacity=".7">{"".join(chords)}</g>')

    pairs = [(0, 1), (5, 0), (6, 1), (4, 8), (3, 5), (7, 8), (2, 4), (6, 0)]
    slot, n = 2.0, len(pairs)
    T = slot * n
    w = 100 / n
    css += (f'.hl{{opacity:0;animation:hl {f(T)}s linear infinite both}}'
            f'@keyframes hl{{0%{{opacity:0}}{f(w * .18)}%{{opacity:1}}{f(w * .82)}%{{opacity:1}}{f(w)}%{{opacity:0}}100%{{opacity:0}}}}'
            f'.flow{{stroke-dasharray:5 6;animation:hl {f(T)}s linear infinite both,flow .7s linear infinite}}'
            f'@keyframes flow{{to{{stroke-dashoffset:-11}}}}')
    for idx, (i, j) in enumerate(pairs):
        d0 = 1.2 + idx * slot
        (x1, y1, _), (x2, y2, _) = pts[i], pts[j]
        f0, f1 = idx / n, (idx + 1) / n
        body.append(f'<line class="flow" x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{p["accent"]}" '
                    f'stroke-width="2.4" style="opacity:0;animation-delay:{f(d0)}s,0s"/>')
        for (px, py, _) in (pts[i], pts[j]):
            body.append(f'<circle class="hl" cx="{f(px)}" cy="{f(py)}" r="12" fill="none" stroke="{p["accent"]}" '
                        f'stroke-width="2" style="{delay(d0)}"/>')
        kt = f'0;{f(f0)};{f(f1)};1'
        body.append(f'<circle r="4.5" fill="{p["accent"]}" opacity="0">'
                    f'<animateMotion dur="{f(T)}s" begin="1.2s" repeatCount="indefinite" calcMode="linear" '
                    f'keyPoints="0;0;1;1" keyTimes="{kt}" path="M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}"/>'
                    f'<animate attributeName="opacity" dur="{f(T)}s" begin="1.2s" repeatCount="indefinite" '
                    f'calcMode="discrete" values="0;1;0" keyTimes="0;{f(f0)};{f(f1)}"/></circle>')
        body.append(f'<text class="s hl" x="{cx}" y="{H - 30}" text-anchor="middle" font-size="17" font-weight="700" '
                    f'fill="{p["ink"]}" style="{delay(d0)}">{FIELDS[i]}<tspan fill="{p["accent"]}" dx="8">×</tspan>'
                    f'<tspan dx="8">{FIELDS[j]}</tspan></text>')

    for k, (x, y, a) in enumerate(pts):
        body.append(f'<g class="pop" style="{delay(.3 + k * .07)}">'
                    f'<circle class="ping" cx="{f(x)}" cy="{f(y)}" r="6" fill="none" stroke="{p["ink"]}" '
                    f'style="animation-delay:{f(k * .33)}s"/>'
                    f'<circle cx="{f(x)}" cy="{f(y)}" r="6" fill="{p["ink"]}"/></g>')
        lx, ly = cx + (r + 22) * math.cos(a), cy + (r + 22) * math.sin(a)
        c = math.cos(a)
        anchor = 'start' if c > .3 else 'end' if c < -.3 else 'middle'
        ly += 5 + (8 if math.sin(a) > .5 else -4 if math.sin(a) < -.5 else 0)
        body.append(f'<text class="s fade" x="{f(lx)}" y="{f(ly)}" text-anchor="{anchor}" font-size="14" '
                    f'font-weight="600" fill="{p["ink"]}" style="{delay(.5 + k * .07)}">{FIELDS[k]}</text>')
    body.append(f'<text class="m fade" x="{cx}" y="{H - 10}" text-anchor="middle" font-size="10.5" letter-spacing="1.5" '
                f'fill="{p["muted"]}" style="{delay(1)}">PICK ANY TWO. THE PROBLEMS LIVE WHERE THEY MEET.</text>')
    body.append(f'<g class="fade" style="{delay(.8)}">{particles(rnd, 26, 560, 50, 960, 430, p, omax=.25)}</g>')
    return svg(W, H, ''.join(body), p, css, defs)


# ---------------------------------------------------------------- bench

BENCH = [
    ('PUBLISHED', 'Phase-Associative Memory', 'AI',
     'A language model with no attention: each new word costs the same, however long the text.',
     'arXiv 2604.05030'),
    ('BUILDING', 'Small models on the phone', 'AI · Software',
     'How small can a language model be and still do real work, with nothing sent to a server?',
     'LinkVault'),
    ('IN USE', 'Agents for business software', 'AI · Software',
     "AI agents inside shared software, with each company's keys and data kept apart.",
     'nexus-enterprise-agent'),
    ('BUILDING', 'Voice agents on everyday phone lines', 'AI · Software · Social',
     'AI phone calls for any small business, in Indian languages, at an everyday cost.',
     'Vadati AI'),
    ('BUILDING', 'Work chat the company owns', 'Software · Social',
     'The company controls work conversations; personal chats stay private from everyone.',
     'BizChat'),
    ('BUILDING', 'AI in freight operations', 'AI · Mobility · Software',
     "Answers from a transport company's real records, and never makes a change on its own.",
     'Pragya TMS'),
    ('EXPLORING', 'AI in the hospital day', 'AI · Biology · Software',
     'Takes paperwork off doctors, with a clinician reviewing everything it drafts.',
     'Pragya HMS'),
]


def bench(p):
    W, top, row = 1000, 136, 66
    H = top + row * len(BENCH) + 26
    body = [eyebrow(50, 62, 'ON OUR BENCH', p)]
    body.append(f'<text class="s rise" x="50" y="104" font-size="28" font-weight="700" letter-spacing="-.3" '
                f'fill="{p["ink"]}" style="{delay(.15)}">Open questions, some already in people’s hands.</text>')
    for i, (status, title, tags, q, out) in enumerate(BENCH):
        y = top + i * row
        d = .35 + i * .12
        g = [f'<line x1="50" y1="{y}" x2="950" y2="{y}" stroke="{p["rule"]}" stroke-opacity=".8"/>']
        py = y + 15
        if status == 'PUBLISHED':
            g.append(f'<rect x="50" y="{py}" width="104" height="24" rx="12" fill="{p["ink"]}"/>'
                     f'<text class="m" x="102" y="{py + 16}" text-anchor="middle" font-size="10.5" font-weight="700" '
                     f'letter-spacing="1.2" fill="{p["bg"]}">PUBLISHED</text>')
        elif status == 'IN USE':
            g.append(f'<rect x="50" y="{py}" width="104" height="24" rx="12" fill="{p["accent"]}"/>'
                     f'<circle class="blink" cx="68" cy="{py + 12}" r="3.5" fill="{p["on_accent"]}"/>'
                     f'<text class="m" x="110" y="{py + 16}" text-anchor="middle" font-size="10.5" font-weight="700" '
                     f'letter-spacing="1.2" fill="{p["on_accent"]}">IN USE</text>')
        elif status == 'BUILDING':
            g.append(f'<rect x="50.6" y="{py + .6}" width="102.8" height="22.8" rx="11.4" fill="none" '
                     f'stroke="{p["accent"]}" stroke-width="1.2"/>'
                     f'<circle class="blink" cx="66" cy="{py + 12}" r="3.5" fill="{p["accent"]}" '
                     f'style="animation-delay:-{f(i * .4)}s"/>'
                     f'<text class="m" x="108" y="{py + 16}" text-anchor="middle" font-size="10.5" font-weight="700" '
                     f'letter-spacing="1.2" fill="{p["accent"]}">BUILDING</text>')
        else:
            g.append(f'<rect x="50.6" y="{py + .6}" width="102.8" height="22.8" rx="11.4" fill="none" '
                     f'stroke="{p["muted"]}" stroke-width="1.2" stroke-dasharray="3 3"/>'
                     f'<text class="m" x="102" y="{py + 16}" text-anchor="middle" font-size="10.5" font-weight="700" '
                     f'letter-spacing="1.2" fill="{p["muted"]}">EXPLORING</text>')
        g.append(f'<text class="s" x="176" y="{y + 30}" font-size="16.5" font-weight="700" fill="{p["ink"]}">{esc(title)}</text>'
                 f'<text class="s" x="176" y="{y + 51}" font-size="13" fill="{p["muted"]}">{esc(q)}</text>'
                 f'<text class="m" x="950" y="{y + 30}" text-anchor="end" font-size="12.5" font-weight="600" '
                 f'fill="{p["accent"]}">{esc(out)} →</text>'
                 f'<text class="m" x="950" y="{y + 51}" text-anchor="end" font-size="10.5" letter-spacing=".5" '
                 f'fill="{p["muted"]}">{esc(tags.upper())}</text>')
        body.append(f'<g class="left" style="{delay(d)}">{"".join(g)}</g>')
    yb = top + row * len(BENCH)
    body.append(f'<line class="grow" x1="50" y1="{yb}" x2="950" y2="{yb}" stroke="{p["rule"]}" style="{delay(1.3)}"/>')
    # a slow scan line across the table
    css = (f'.scan{{animation:scan 9s ease-in-out 2s infinite}}'
           f'@keyframes scan{{0%{{transform:translateY(0);opacity:0}}10%{{opacity:.9}}90%{{opacity:.9}}'
           f'100%{{transform:translateY({row * len(BENCH)}px);opacity:0}}}}')
    body.append(f'<rect class="scan" x="40" y="{top}" width="3" height="{row - 10}" rx="1.5" fill="{p["accent"]}" opacity="0"/>')
    return svg(W, H, ''.join(body), p, css)


# ---------------------------------------------------------------- process

STEPS = [('Ask', 'Start from a problem someone', 'actually has, stated plainly.'),
         ('Model', 'Simulate, calculate and argue', 'before cutting metal.'),
         ('Build', 'The smallest real version that', 'can fail and teach us.'),
         ('Field-test', 'Out to farms, roads, factories,', 'hospitals and grounds.'),
         ('Hand over', 'Transfer, license or spin out,', 'with the builders close.')]


def process(p):
    W, H = 1000, 270
    body = [eyebrow(50, 62, 'HOW A QUESTION BECOMES A WORKING THING', p)]
    xs = [100 + i * 200 for i in range(5)]
    y = 128
    T, travel = 10.0, .8
    body.append(f'<line class="grow" x1="{xs[0]}" y1="{y}" x2="{xs[-1]}" y2="{y}" stroke="{p["rule"]}" '
                f'stroke-width="2" style="{delay(.3)}"/>')
    css = (f'.prog{{stroke-dasharray:1 1;animation:prog {f(T)}s linear 1.5s infinite both}}'
           f'@keyframes prog{{0%{{stroke-dashoffset:1;opacity:1}}{f(travel * 100)}%{{stroke-dashoffset:0;opacity:1}}'
           f'92%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}'
           f'.runner{{animation:run {f(T)}s linear 1.5s infinite both}}'
           f'@keyframes run{{0%{{transform:translateX(0);opacity:1}}{f(travel * 100)}%{{transform:translateX({xs[-1] - xs[0]}px);opacity:1}}'
           f'92%{{opacity:1;transform:translateX({xs[-1] - xs[0]}px)}}100%{{opacity:0;transform:translateX({xs[-1] - xs[0]}px)}}}}')
    body.append(f'<path class="prog" pathLength="1" d="M{xs[0]} {y}H{xs[-1]}" stroke="{p["accent"]}" stroke-width="2.5"/>')
    for i, (name, l1, l2) in enumerate(STEPS):
        x = xs[i]
        t = travel * 100 * i / 4
        on = f(max(t - .01, 0))
        css += (f'.n{i}{{animation:n{i} {f(T)}s linear 1.5s infinite both}}'
                f'@keyframes n{i}{{0%{{fill:{p["bg"]}}}{on}%{{fill:{p["bg"]}}}{f(t + .8)}%{{fill:{p["accent"]}}}'
                f'94%{{fill:{p["accent"]}}}100%{{fill:{p["bg"]}}}}}')
        d = .3 + i * .15
        body.append(f'<g class="pop" style="{delay(d)}"><circle class="n{i}" cx="{x}" cy="{y}" r="11" fill="{p["bg"]}" '
                    f'stroke="{p["ink"]}" stroke-width="2"/></g>')
        body.append(f'<g class="rise" style="{delay(d + .2)}">'
                    f'<text class="m" x="{x}" y="{y - 26}" text-anchor="middle" font-size="12" font-weight="700" '
                    f'fill="{p["accent"]}">0{i + 1}</text>'
                    f'<text class="s" x="{x}" y="{y + 42}" text-anchor="middle" font-size="17" font-weight="700" '
                    f'fill="{p["ink"]}">{name}</text>'
                    f'<text class="s" x="{x}" y="{y + 66}" text-anchor="middle" font-size="12.5" fill="{p["muted"]}">{esc(l1)}</text>'
                    f'<text class="s" x="{x}" y="{y + 84}" text-anchor="middle" font-size="12.5" fill="{p["muted"]}">{esc(l2)}</text></g>')
    body.append(f'<g class="runner"><circle cx="{xs[0]}" cy="{y}" r="5" fill="{p["accent"]}"/>'
                f'<circle class="ping" cx="{xs[0]}" cy="{y}" r="5" fill="none" stroke="{p["accent"]}" stroke-width="1.5"/></g>')
    return svg(W, H, ''.join(body), p, css)


# ---------------------------------------------------------------- contact

def contact(p):
    W, H = 1000, 330
    rnd = random.Random(3)
    body, css, defs = [], '', ''
    floor, fcss, fdefs = grid_floor(p, 0, W, 250, H, 760, 120, 'c', n_h=5, period=6, step=60, opacity=.35)
    body.append(floor)
    css += fcss
    defs += fdefs
    body.append(f'<g class="fade" style="{delay(.6)}">{particles(rnd, 40, 600, 30, 980, 220, p, omax=.3)}</g>')
    body.append(eyebrow(50, 62, 'WORK WITH US', p))
    body.append(f'<text class="s rise" x="50" y="112" font-size="40" font-weight="700" letter-spacing="-.6" '
                f'fill="{p["ink"]}" style="{delay(.15)}">Bring us a hard problem<tspan fill="{p["accent"]}">.</tspan></text>')
    cols = [('Partner with us', 'Industry, government and institutions', 'with a problem worth years of work.'),
            ('Join the lab', 'Researchers and engineers who would', 'rather not choose just one field.'),
            ('Everything else', 'Press, investors, students and', 'the simply curious.')]
    for i, (t, a, b) in enumerate(cols):
        x = 50 + i * 300
        body.append(f'<g class="rise" style="{delay(.4 + i * .12)}">'
                    f'<rect x="{x}" y="146" width="22" height="2.5" fill="{p["accent"]}"/>'
                    f'<text class="s" x="{x}" y="176" font-size="16.5" font-weight="700" fill="{p["ink"]}">{t}</text>'
                    f'<text class="s" x="{x}" y="199" font-size="13.5" fill="{p["ink2"]}">{esc(a)}</text>'
                    f'<text class="s" x="{x}" y="218" font-size="13.5" fill="{p["ink2"]}">{esc(b)}</text></g>')
    body.append(f'<g class="rise" style="{delay(.9)}">'
                f'<rect x="50" y="250" width="252" height="44" rx="22" fill="{p["accent"]}"/>'
                f'<text class="m" x="176" y="277" text-anchor="middle" font-size="14" font-weight="700" '
                f'fill="{p["on_accent"]}">hello@pragyailabs.com →</text></g>')
    body.append(f'<text class="m fade" x="950" y="276" text-anchor="end" font-size="11" letter-spacing="1" '
                f'fill="{p["muted"]}" style="{delay(1.1)}">© 2026 PRAGYA INNOVATION LABS PVT LTD</text>')
    body.append(f'<text class="s fade" x="950" y="296" text-anchor="end" font-size="13" font-style="italic" '
                f'fill="{p["ink2"]}" style="{delay(1.2)}">Make human life easy.</text>')
    return svg(W, H, ''.join(body), p, css, defs)


# ---------------------------------------------------------------- main

ART = {'hero': hero, 'fields': marquee, 'junctions': junctions, 'bench': bench,
       'process': process, 'contact': contact}


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'assets')
    os.makedirs(out, exist_ok=True)
    for theme in THEMES:
        p = palette(theme)
        for name, fn in ART.items():
            fname = f'{name}.svg' if theme == 'light' else f'{name}-dark.svg'
            with open(os.path.join(out, fname), 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(fn(p))
    print('wrote', len(ART) * len(THEMES), 'files to', os.path.abspath(out))


if __name__ == '__main__':
    main()
