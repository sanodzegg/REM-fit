"""REM-Fit social kit: render story (1080x1920) and grid (1080x1350) images from a plan.

usage: python3 build.py <plan.json> <outdir>

plan.json is a list of items: {"file": "name.jpg", "tpl": "stat|photo|quote|dark", "fmt": "story|grid", ...fields}
Fields by template:
  stat  : eyebrow, number, statement, source, product ("m5000"|"m4000"|""), number_size (optional px)
  photo : photo (file in a/), pos (object-position), text ("top"|"bottom"), eyebrow, headline, body, source
  quote : quote, author, work
  dark  : eyebrow, line1, line2 (gold), body, source, motif (true/false), size (headline px, optional)
All text is plain text; "\n" in a field becomes a line break.
"""
import asyncio, sys, os, json, html, threading, functools, http.server, socketserver

KIT = os.path.dirname(os.path.abspath(__file__))
P, GOLD, GOLD2, LAV, WASH = '#3F2155', '#F3DFAE', '#C9A455', '#DDCCEE', '#F8F5FB'
SIZE = {'story': (1080, 1920), 'grid': (1080, 1350)}
SAFE = {'story': (270, 300), 'grid': (80, 70)}   # top, bottom: stories keep clear of the app's own buttons


def t(s):
    return html.escape(s or '').replace('\n', '<br>')


MOON = ('<svg viewBox="0 0 220 160" width="{w}" height="{h}" aria-hidden="true">'
        '<path d="M118 20a62 62 0 1 0 54 92 50 50 0 0 1-54-92z" fill="{c}"/>'
        '<path d="M40 30c1 9 4 12 13 13-9 1-12 4-13 13-1-9-4-12-13-13 9-1 12-4 13-13z" fill="{c}"/>'
        '<path d="M190 34c1 6 3 8 9 9-6 1-8 3-9 9-1-6-3-8-9-9 6-1 8-3 9-9z" fill="{c}"/>'
        '<path d="M66 104c1 5 2 7 7 8-5 1-6 3-7 8-1-5-2-7-7-8 5-1 6-3 7-8z" fill="{c}"/></svg>')


def footer(fmt, dark=True):
    bottom = SAFE[fmt][1]
    logo = 'height:56px;width:142px;display:block' + ('' if dark else ';filter:brightness(0)')
    col = GOLD if dark else P
    return (f'<div style="position:absolute;left:0;right:0;bottom:{bottom}px;display:flex;align-items:center;justify-content:center;gap:28px">'
            f'<img src="a/logo.png" alt="REM-Fit" style="{logo}"><div style="font-size:30px;font-weight:800;color:{col}">rem-fit.co.uk</div></div>')


def column(fmt, inner, align='center'):
    top, bottom = SAFE[fmt]
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;bottom:{bottom + 100}px;padding:0 90px;display:flex;flex-direction:column;'
            f'align-items:{"center" if align == "center" else "flex-start"};justify-content:center;text-align:{align}">{inner}</div>')


def eyebrow(text, col=GOLD):
    return f'<div style="font-size:30px;font-weight:800;letter-spacing:.22em;color:{col};text-transform:uppercase">{t(text)}</div>'


DARK_BG = f'radial-gradient(ellipse at 50% 46%, #5A3378 0%, {P} 66%)'


def tpl_stat(d, fmt):
    story = fmt == 'story'
    num = d.get('number_size') or (330 if story else 270)
    prod = d.get('product', 'm5000')
    pw = 640 if story else 430
    inner = (eyebrow(d['eyebrow'])
             + f'<div style="margin-top:{20 if story else 10}px;font-size:{num}px;font-weight:900;line-height:.92;color:{GOLD}">{t(d["number"])}</div>'
             + f'<div style="margin-top:{22 if story else 14}px;font-size:{68 if story else 58}px;font-weight:800;line-height:1.12;color:#fff;max-width:880px">{t(d["statement"])}</div>'
             + f'<div style="margin-top:{34 if story else 24}px;font-size:{26 if story else 24}px;font-weight:600;line-height:1.35;color:{LAV};max-width:900px">{t(d["source"])}</div>'
             + (f'<img src="a/{prod}.png" alt="REM-Fit mattress" style="margin-top:{60 if story else 26}px;width:{pw}px;height:{round(pw * 493 / 1008)}px;display:block">' if prod else ''))
    return DARK_BG, '#fff', column(fmt, inner) + footer(fmt)


def tpl_photo(d, fmt):
    story = fmt == 'story'
    w, h = SIZE[fmt]
    top = d.get('text') == 'top'   # text over the top of the photo (bed stays visible below) or over the bottom
    if top:
        scrim = ('linear-gradient(180deg, rgba(63,33,85,.97) 0%, rgba(63,33,85,.9) 30%, rgba(63,33,85,0) 58%, rgba(63,33,85,0) 78%, rgba(63,33,85,.92) 96%)' if story else
                 'linear-gradient(180deg, rgba(63,33,85,.97) 0%, rgba(63,33,85,.88) 34%, rgba(63,33,85,0) 62%, rgba(63,33,85,0) 80%, rgba(63,33,85,.92) 100%)')
        place = f'top:{SAFE[fmt][0] + (10 if story else 0)}px'
    else:
        scrim = f'linear-gradient(180deg, rgba(63,33,85,0) {34 if story else 26}%, rgba(63,33,85,.78) {54 if story else 50}%, rgba(63,33,85,.97) {72 if story else 74}%)'
        place = f'bottom:{SAFE[fmt][1] + (120 if story else 110)}px'
    inner = (f'<img src="a/{d["photo"]}" alt="" style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;object-fit:cover;object-position:{d.get("pos", "50% 50%")}">'
             f'<div style="position:absolute;inset:0;background:{scrim}"></div>'
             f'<div style="position:absolute;left:80px;right:80px;{place};text-align:left">'
             + eyebrow(d['eyebrow'])
             + f'<div style="margin-top:16px;font-size:{88 if story else 76}px;font-weight:900;line-height:1.04;color:#fff">{t(d["headline"])}</div>'
             + (f'<div style="margin-top:22px;font-size:{38 if story else 34}px;font-weight:600;line-height:1.3;color:{LAV}">{t(d["body"])}</div>' if d.get('body') else '')
             + (f'<div style="margin-top:20px;font-size:26px;font-weight:700;color:{GOLD}">{t(d["source"])}</div>' if d.get('source') else '')
             + '</div>')
    return P, '#fff', inner + footer(fmt)


def tpl_quote(d, fmt):
    story = fmt == 'story'
    inner = (f'<div style="font-size:{300 if story else 240}px;font-weight:900;line-height:.7;height:{150 if story else 120}px;color:{GOLD2}">&ldquo;</div>'
             f'<div style="font-size:{76 if story else 66}px;font-weight:800;line-height:1.16;color:{P};max-width:880px">{t(d["quote"])}</div>'
             f'<div style="margin-top:44px;width:120px;border-top:4px solid {GOLD2}"></div>'
             f'<div style="margin-top:30px;font-size:34px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#5C3D78">{t(d["author"])}</div>'
             + (f'<div style="margin-top:8px;font-size:28px;font-weight:600;color:#444">{t(d["work"])}</div>' if d.get('work') else ''))
    return WASH, P, column(fmt, inner) + footer(fmt, dark=False)


def tpl_dark(d, fmt):
    story = fmt == 'story'
    size = d.get('size') or (124 if story else 104)
    inner = ((MOON.format(w=220 if story else 180, h=160 if story else 131, c=GOLD) + '<div style="height:36px"></div>') if d.get('motif') else '')
    if d.get('eyebrow'):
        inner += eyebrow(d['eyebrow']) + '<div style="height:18px"></div>'
    inner += f'<div style="font-size:{size}px;font-weight:900;line-height:1.02;color:#fff">{t(d["line1"])}</div>'
    if d.get('line2'):
        inner += f'<div style="font-size:{size}px;font-weight:900;line-height:1.02;color:{GOLD}">{t(d["line2"])}</div>'
    if d.get('body'):
        inner += f'<div style="margin-top:34px;font-size:{40 if story else 36}px;font-weight:600;line-height:1.3;color:{LAV};max-width:860px">{t(d["body"])}</div>'
    if d.get('source'):
        inner += f'<div style="margin-top:26px;font-size:26px;font-weight:700;color:{GOLD}">{t(d["source"])}</div>'
    return 'radial-gradient(ellipse at 50% 42%, #6B3F8F 0%, #3F2155 68%)', '#fff', column(fmt, inner) + footer(fmt)


TPL = {'stat': tpl_stat, 'photo': tpl_photo, 'quote': tpl_quote, 'dark': tpl_dark}


def page(d, port):
    fmt = d['fmt']
    w, h = SIZE[fmt]
    bg, col, inner = TPL[d['tpl']](d, fmt)
    return (f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><base href="http://127.0.0.1:{port}/">'
            '<style>@font-face{font-family:"Nunito";src:url("a/Nunito-Variable.ttf");font-weight:200 1000}html,body{margin:0}*{box-sizing:border-box}</style></head>'
            f'<body><div style="position:relative;width:{w}px;height:{h}px;overflow:hidden;background:{bg};color:{col};font-family:Nunito,sans-serif">{inner}</div></body></html>')


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


async def main(plan_path, outdir):
    from playwright.async_api import async_playwright
    plan = json.load(open(plan_path))
    os.makedirs(outdir, exist_ok=True)
    pages = os.path.join(KIT, '_pages')
    os.makedirs(pages, exist_ok=True)
    httpd = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=KIT))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    port = httpd.server_address[1]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for d in plan:
            w, h = SIZE[d['fmt']]
            pg = await b.new_page(viewport={'width': w, 'height': h})
            bad = []
            pg.on('response', lambda r: bad.append(r.url) if r.status >= 400 else None)
            name = os.path.splitext(d['file'])[0] + '.html'
            open(os.path.join(pages, name), 'w').write(page(d, port))
            await pg.goto(f'http://127.0.0.1:{port}/_pages/{name}')
            await pg.evaluate('document.fonts.ready')
            await pg.evaluate('Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))')
            await pg.screenshot(path=os.path.join(outdir, d['file']), type='jpeg', quality=92, clip={'x': 0, 'y': 0, 'width': w, 'height': h})
            if bad:
                print(d['file'], 'MISSING', bad)
            await pg.close()
        await b.close()
    httpd.shutdown()
    print('rendered', len(plan))


if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], sys.argv[2]))
