"""Animated SVG art for Harsh Shah's GitHub profile (harshshah91011).

Minimal, editorial "spec sheet" look: paper background, black type, hairline
rules, monospace labels and one cobalt accent. No gradients, no glow. Motion is
quiet: rules draw in, rows reveal, digits roll into place, a caret blinks.

GitHub shows README SVGs as images: animation is CSS / SMIL only, no JS, no web
fonts. Elements rest in their final state, so viewers that don't animate still
show a finished picture. Each file is written in a light and a -dark version.

Usage: python tools/make_art.py [out_dir]   (default: assets)
"""
import os
import sys

THEMES = {
    'light': dict(bg='#FAFAF8', ink='#111111', ink2='#3D3D3D', muted='#7A7A7A', rule='#E2E2DE',
                  accent='#2B50FF', box='#FFFFFF'),
    'dark': dict(bg='#0F0F10', ink='#EDEDED', ink2='#BDBDBD', muted='#8A8A8A', rule='#2A2A2D',
                 accent='#6A86FF', box='#151517'),
}

SANS = "Inter, 'Helvetica Neue', 'Segoe UI', -apple-system, Roboto, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SF Mono', 'Cascadia Mono', Menlo, Consolas, monospace"
OUT = 'cubic-bezier(.2,.7,.2,1)'
REDUCED = '@media (prefers-reduced-motion: reduce){*{animation:none!important}}'

CSS = f"""
.s{{font-family:{SANS}}}.m{{font-family:{MONO}}}
.up{{animation:up .8s {OUT} both}}
.in{{animation:in .8s {OUT} both}}
.ln{{transform-box:fill-box;transform-origin:left;animation:ln 1s cubic-bezier(.65,0,.35,1) both}}
.lv{{transform-box:fill-box;transform-origin:top;animation:lv .8s cubic-bezier(.65,0,.35,1) both}}
.caret{{animation:caret 1.1s steps(1) infinite}}
.dot{{animation:dot 2.4s ease-in-out infinite}}
.d{{stroke-dasharray:1 1;animation:dr 1s cubic-bezier(.65,0,.35,1) both}}
@keyframes up{{from{{opacity:0;transform:translateY(10px)}}}}
@keyframes in{{from{{opacity:0}}}}
@keyframes ln{{from{{transform:scaleX(0)}}}}
@keyframes lv{{from{{transform:scaleY(0)}}}}
@keyframes caret{{50%{{opacity:0}}}}
@keyframes dot{{0%,100%{{opacity:1}}50%{{opacity:.3}}}}
@keyframes dr{{from{{stroke-dashoffset:1}}}}
"""


def f(x):
    return ('%.2f' % x).rstrip('0').rstrip('.')


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def dl(s):
    return f'animation-delay:{f(s)}s'


def svg(w, h, body, p, css='', defs=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<style>{CSS}{css}{REDUCED}</style><defs>{defs}</defs>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{p["bg"]}" stroke="{p["rule"]}"/>'
            f'{body}</svg>\n')


def hline(x1, x2, y, p, delay=0.0, color=None):
    return (f'<rect class="ln" x="{f(x1)}" y="{f(y)}" width="{f(x2 - x1)}" height="1" '
            f'fill="{color or p["rule"]}" style="{dl(delay)}"/>')


def header(p, left, right, y=44, delay=0.0, w=1000):
    return (f'<text class="m in" x="40" y="{y}" font-size="11.5" letter-spacing="1.8" fill="{p["muted"]}" '
            f'style="{dl(delay)}">{esc(left)}</text>'
            f'<text class="m in" x="{w - 40}" y="{y}" text-anchor="end" font-size="11.5" letter-spacing="1.8" '
            f'fill="{p["muted"]}" style="{dl(delay + .1)}">{esc(right)}</text>'
            + hline(40, w - 40, y + 16, p, delay + .1))


def rolling(x, y, text, size, color, delay, uid):
    """Digits roll into place, odometer style."""
    cw = size * .56
    lh = size * 1.2
    out, css = [], ''
    defs = ''
    for i, ch in enumerate(text):
        cx = x + i * cw
        target = 10 + int(ch)
        cid = f'rc{uid}{i}'
        defs += (f'<clipPath id="{cid}"><rect x="{f(cx - 2)}" y="{f(y - size * .9)}" width="{f(cw + 4)}" '
                 f'height="{f(size * 1.1)}"/></clipPath>')
        col = ''.join(f'<tspan x="{f(cx)}" y="{f(y + k * lh)}">{k % 10}</tspan>' for k in range(target + 1))
        out.append(f'<g clip-path="url(#{cid})"><text class="s" font-size="{size}" font-weight="600" fill="{color}" '
                   f'letter-spacing="-1" transform="translate(0 {f(-target * lh)})" '
                   f'style="animation:ro{uid}{i} 1.6s cubic-bezier(.2,.8,.2,1) {f(delay + i * .1)}s both">{col}</text></g>')
        css += f'@keyframes ro{uid}{i}{{from{{transform:translate(0,0)}}}}'
    return ''.join(out), defs, css


# ---------------------------------------------------------------- hero

NOW = [('CURRENT', 'Pragya Innovation Labs'),
       ('FOCUS', 'ERPs, voice AI, messaging, on-device LLMs'),
       ('STUDY', 'MSc IT'),
       ('RULE', 'Every change ships with a test')]
FACTS = [('7', 'products'), ('16', 'repositories'), ('8', 'languages'), ('36', 'modules in the HMS')]


def hero(p):
    W, H = 1000, 420
    body, defs, css = [header(p, 'HARSH SHAH / SOFTWARE ENGINEER', 'PRAGYA INNOVATION LABS · 2026')], '', ''
    body.append(f'<text class="s up" x="37" y="166" font-size="78" font-weight="700" letter-spacing="-3.2" '
                f'fill="{p["ink"]}" textLength="412" lengthAdjust="spacingAndGlyphs" style="{dl(.2)}">Harsh Shah</text>')
    body.append(f'<rect class="caret" x="463" y="112" width="14" height="56" fill="{p["accent"]}" style="{dl(1)}"/>')
    for i, t in enumerate(['I build software for businesses: desk ERPs,',
                           'voice agents, encrypted chat and on-device AI.']):
        body.append(f'<text class="s up" x="40" y="{214 + i * 27}" font-size="18" fill="{p["ink2"]}" '
                    f'style="{dl(.4 + i * .08)}">{esc(t)}</text>')

    # "now" table
    x0, y0, rh = 590, 104, 40
    for i, (k, v) in enumerate(NOW):
        y = y0 + i * rh
        d = .5 + i * .1
        body.append(f'<g class="up" style="{dl(d)}"><rect x="{x0}" y="{y + 13}" width="5" height="5" fill="{p["accent"]}"/>'
                    f'<text class="m" x="{x0 + 14}" y="{y + 20}" font-size="10.5" letter-spacing="1.4" '
                    f'fill="{p["muted"]}">{k}</text>'
                    f'<text class="s" x="{x0 + 96}" y="{y + 20}" font-size="14.5" fill="{p["ink"]}">{esc(v)}</text></g>')
        body.append(hline(x0, 960, y + rh - 6, p, d + .05))

    # facts
    body.append(hline(40, 960, 290, p, .8))
    cw = 230
    for i, (n, label) in enumerate(FACTS):
        x = 40 + i * cw
        if i:
            body.append(f'<rect class="lv" x="{x - 1}" y="306" width="1" height="82" fill="{p["rule"]}" style="{dl(1 + i * .1)}"/>')
        nx = x + (24 if i else 0)
        num, nd, nc = rolling(nx, 354, n, 40, p['ink'], 1 + i * .15, i)
        defs += nd
        css += nc
        body.append(num)
        body.append(f'<text class="m up" x="{nx}" y="380" font-size="11" letter-spacing="1.2" fill="{p["muted"]}" '
                    f'style="{dl(1.2 + i * .15)}">{esc(label.upper())}</text>')
    return svg(W, H, ''.join(body), p, css, defs)


# ---------------------------------------------------------------- featured: TMS

NODES = {
    'site': (770, 108, 'tms-website', 'React 19 · public site'),
    'desk': (560, 190, 'tms-frontend', 'Vue 3 · Quasar desk'),
    'api': (770, 190, 'tms-backend', 'NestJS · Sequelize'),
    'qa': (560, 272, 'tms-auto-tester', 'Playwright'),
    'db': (770, 272, 'PostgreSQL', 'multi-tenant'),
}
NW, NH = 170, 50


def tms(p):
    W, H = 1000, 360
    body = [header(p, '01 — FEATURED', '4 REPOSITORIES')]
    body.append(f'<text class="s up" x="38" y="122" font-size="46" font-weight="700" letter-spacing="-1.6" '
                f'fill="{p["ink"]}" style="{dl(.2)}">TMS</text>')
    body.append(f'<text class="s up" x="40" y="150" font-size="16" fill="{p["muted"]}" style="{dl(.3)}">'
                f'Transport management SaaS</text>')
    for i, t in enumerate(['Multi-tenant transport management for freight',
                           'companies. A keyboard-first desk on Vue and',
                           'Quasar, a NestJS API on PostgreSQL, and a',
                           'Playwright robot that tests every screen.']):
        body.append(f'<text class="s up" x="40" y="{196 + i * 25}" font-size="15.5" fill="{p["ink2"]}" '
                    f'style="{dl(.4 + i * .07)}">{esc(t)}</text>')
    body.append(f'<text class="m up" x="40" y="318" font-size="12" fill="{p["muted"]}" style="{dl(.8)}">'
                + '<tspan fill="' + p['accent'] + '">■</tspan>  NestJS / Vue 3 / Quasar / PostgreSQL / Playwright</text>')

    def side(k, s):
        x, y = NODES[k][:2]
        return {'r': (x + NW, y + NH / 2), 'l': (x, y + NH / 2), 't': (x + NW / 2, y), 'b': (x + NW / 2, y + NH)}[s]
    edges = [(('desk', 'r'), ('api', 'l'), '/api', True),
             (('api', 'b'), ('db', 't'), 'sql', False),
             (('qa', 't'), ('desk', 'b'), 'drives', False)]
    for i, ((a, sa), (b, sb), label, both) in enumerate(edges):
        (x1, y1), (x2, y2) = side(a, sa), side(b, sb)
        path = f'M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}'
        d = 1.1 + i * .2
        body.append(f'<path class="d" pathLength="1" d="{path}" stroke="{p["ink"]}" stroke-width="1" fill="none" '
                    f'style="{dl(d)}"/>')
        if y1 == y2:
            body.append(f'<text class="m in" x="{f((x1 + x2) / 2)}" y="{f(y1 - 8)}" text-anchor="middle" font-size="10.5" '
                        f'fill="{p["muted"]}" style="{dl(d + .3)}">{label}</text>')
        else:
            body.append(f'<text class="m in" x="{f(x1 + 8)}" y="{f((y1 + y2) / 2 + 4)}" font-size="10.5" '
                        f'fill="{p["muted"]}" style="{dl(d + .3)}">{label}</text>')
        if label == 'demo':
            continue
        for k, kp in enumerate(['0;1;1'] + (['1;0;0'] if both else [])):
            beg = d + 1 + k * 1.2
            body.append(f'<rect x="-3" y="-3" width="6" height="6" fill="{p["accent"]}" opacity="0">'
                        f'<set attributeName="opacity" to="1" begin="{f(beg)}s"/>'
                        f'<animateMotion dur="2.4s" begin="{f(beg)}s" repeatCount="indefinite" keyPoints="{kp}" '
                        f'keyTimes="0;.55;1" calcMode="linear" path="{path}"/></rect>')
    for i, (k, (x, y, name, sub)) in enumerate(NODES.items()):
        body.append(f'<g class="up" style="{dl(.6 + i * .12)}"><rect x="{x}" y="{y}" width="{NW}" height="{NH}" rx="3" '
                    f'fill="{p["box"]}" stroke="{p["ink"]}" stroke-width="1"/>'
                    f'<text class="m" x="{x + 14}" y="{y + 21}" font-size="12.5" font-weight="700" fill="{p["ink"]}">{name}</text>'
                    f'<text class="s" x="{x + 14}" y="{y + 39}" font-size="11.5" fill="{p["muted"]}">{esc(sub)}</text></g>')
    return svg(W, H, ''.join(body), p)


# ---------------------------------------------------------------- project index

PROJECTS = [
    ('02', 'Enterprise HMS', 'Multi-tenant hospital system: OPD, IPD, EMR, lab, pharmacy, billing.',
     'NestJS / Vue 3 / PostgreSQL', 'EXPLORING'),
    ('03', 'Vadati AI', 'AI phone agents for businesses, in English and Indian languages.',
     'Python / Vue / STT-LLM-TTS', 'BUILDING'),
    ('04', 'BizChat', 'Business-first messenger. Personal chats end-to-end encrypted (MLS).',
     'Flutter / Rust / Elixir', 'BUILDING'),
    ('05', 'LinkVault', 'Share a link; an on-phone LLM summarizes and tags it. Nothing leaves.',
     'Flutter / llama.cpp / Qwen3', 'BUILDING'),
    ('06', 'Voice SIP Agent', 'An unrooted Android phone as a cellular to SIP gateway for a PBX.',
     'Kotlin / SIP / Shizuku', 'OPEN SOURCE'),
    ('07', 'pragyailabs.com', 'Website of Pragya Innovation Labs.',
     'JavaScript', 'LIVE'),
]


def projects(p):
    W, top, rh = 1000, 84, 74
    H = top + rh * len(PROJECTS) + 20
    body = [header(p, 'SELECTED WORK', 'NAME / WHAT / STACK / STATUS')]
    for i, (n, name, what, stack, status) in enumerate(PROJECTS):
        y = top + i * rh
        d = .2 + i * .1
        live = status in ('LIVE', 'OPEN SOURCE')
        body.append(f'<g class="up" style="{dl(d)}">'
                    f'<text class="m" x="40" y="{y + 30}" font-size="12" fill="{p["muted"]}">{n}</text>'
                    f'<text class="s" x="92" y="{y + 31}" font-size="19" font-weight="600" letter-spacing="-.3" '
                    f'fill="{p["ink"]}">{esc(name)}</text>'
                    f'<text class="s" x="92" y="{y + 54}" font-size="13.5" fill="{p["muted"]}">{esc(what)}</text>'
                    f'<text class="m" x="630" y="{y + 31}" font-size="12" fill="{p["ink2"]}">{esc(stack)}</text>'
                    f'<circle class="{"dot" if not live else ""}" cx="{960 - len(status) * 7.2 - 12}" cy="{y + 27}" r="3.5" '
                    f'fill="{p["accent"] if live else "none"}" stroke="{p["accent"]}" stroke-width="1.3" '
                    f'style="animation-delay:-{f(i * .4)}s"/>'
                    f'<text class="m" x="960" y="{y + 31}" text-anchor="end" font-size="11" letter-spacing="1" '
                    f'fill="{p["ink"]}">{status}</text></g>')
        body.append(hline(40, 960, y + rh - 1, p, d + .1))
    return svg(W, H, ''.join(body), p)


# ---------------------------------------------------------------- stack

STACK = [('MOBILE', ['Flutter', 'Dart', 'Kotlin', 'Shizuku', 'SIP']),
         ('FRONTEND', ['Vue 3', 'Quasar', 'React 19', 'Astro', 'TypeScript', 'Tailwind']),
         ('BACKEND', ['NestJS', 'Sequelize', 'Elixir / Phoenix', 'Rust', 'PostgreSQL', 'Cassandra', 'Redis']),
         ('AI', ['Python', 'llama.cpp', 'Qwen3', 'STT · LLM · TTS', 'MCP']),
         ('QUALITY', ['Playwright', 'Vitest', 'Docker'])]


def stack(p):
    W, top, rh = 1000, 84, 46
    H = top + rh * len(STACK) + 18
    body = [header(p, 'STACK', 'ACROSS THESE PROJECTS')]
    for i, (k, items) in enumerate(STACK):
        y = top + i * rh
        d = .2 + i * .1
        sep = f'<tspan fill="{p["rule"]}">  /  </tspan>'
        body.append(f'<g class="up" style="{dl(d)}">'
                    f'<text class="m" x="40" y="{y + 28}" font-size="11" letter-spacing="1.4" fill="{p["muted"]}">{k}</text>'
                    f'<text class="s" x="200" y="{y + 29}" font-size="15.5" fill="{p["ink"]}">'
                    + sep.join(esc(t) for t in items) + '</text></g>')
        body.append(hline(40, 960, y + rh - 1, p, d + .1))
    return svg(W, H, ''.join(body), p)


# ---------------------------------------------------------------- footer

def footer(p):
    W, H = 1000, 110
    body = [f'<text class="s up" x="40" y="50" font-size="22" font-weight="600" letter-spacing="-.4" fill="{p["ink"]}" '
            f'textLength="338" lengthAdjust="spacingAndGlyphs" style="{dl(.1)}">Have a hard problem? Let’s talk.</text>'
            f'<rect class="caret" x="390" y="32" width="10" height="22" fill="{p["accent"]}"/>'
            f'<text class="m up" x="40" y="78" font-size="11.5" letter-spacing="1.2" fill="{p["muted"]}" '
            f'style="{dl(.25)}">LINKEDIN · INSTAGRAM · PRAGYAILABS.COM</text>'
            f'<text class="m up" x="960" y="78" text-anchor="end" font-size="11.5" letter-spacing="1.2" '
            f'fill="{p["muted"]}" style="{dl(.35)}">GITHUB.COM/HARSHSHAH91011</text>']
    return svg(W, H, ''.join(body), p)


# ---------------------------------------------------------------- main

ART = {'intro': hero, 'tms': tms, 'projects': projects, 'stack': stack, 'footer': footer}


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'assets')
    os.makedirs(out, exist_ok=True)
    n = 0
    for theme, p in THEMES.items():
        for name, fn in ART.items():
            fname = f'{name}.svg' if theme == 'light' else f'{name}-dark.svg'
            with open(os.path.join(out, fname), 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(fn(p))
            n += 1
    print('wrote', n, 'files to', os.path.abspath(out))


if __name__ == '__main__':
    main()
