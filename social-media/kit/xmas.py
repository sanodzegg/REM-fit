"""REM-Fit social kit: Christmas lifestyle photos with a message overlaid.

usage: python3 xmas.py <plan.json> <outdir>

plan.json is a list of items:
  {"file": "name.jpg", "fmt": "story|grid", "layout": "panel|full", "photo": "x-....jpg" (in a/),
   "crop": [x, y, w]   fractions of the photo: left edge, top edge, width (the height follows the frame),
   "eyebrow", "h" (white), "h2" (gold, on its own line under h), "body", "size" (headline px, optional),
   "awards": true (award logos + promise line), "text": "top|bottom" (full layout only)}
panel: photo across the top, fading into purple, text centred beneath.
full : photo fills the frame (use for tight crops), text over a purple scrim at the top or bottom.
"""
import asyncio, sys, os, json, threading, functools, socketserver
from PIL import Image
import build
from build import KIT, P, GOLD, LAV, SIZE, SAFE, t, eyebrow, footer

PH = {'story': 1080, 'grid': 800}          # photo height in the panel layout


def photo(d, w, h):
    sw, sh = Image.open(os.path.join(KIT, 'a', d['photo'])).size
    fx, fy, fw = d['crop']
    cw = fw * sw
    ch = cw * h / w
    assert fx * sw + cw <= sw + 1 and fy * sh + ch <= sh + 1, (d['file'], 'crop runs off the photo', fx * sw + cw, sw, fy * sh + ch, sh)
    s = w / cw
    return (f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;overflow:hidden">'
            f'<img src="a/{d["photo"]}" alt="" style="position:absolute;left:0;top:0;width:{sw}px;height:{sh}px;transform-origin:0 0;'
            f'transform:translate({-fx * sw * s:.2f}px,{-fy * sh * s:.2f}px) scale({s:.5f})"></div>')


def headline(d, size, align):
    h2 = f'<br><span style="color:{GOLD}">{t(d["h2"])}</span>' if d.get('h2') else ''
    return f'<div style="font-size:{size}px;font-weight:900;line-height:1.05;color:#fff;text-align:{align}">{t(d["h"])}{h2}</div>'


def awards(story):
    hh = 96 if story else 84
    logos = ''.join(f'<img src="a/{n}.png" alt="{alt}" style="height:{hh}px;width:{round(hh * ar)}px;display:block">' for n, ar, alt in (
        ('gh', 1.0, 'Good Housekeeping Sleep Awards 2026 Winner'), ('ghi', 576 / 382, 'Good Housekeeping Institute Approved 2026'),
        ('er', 411 / 418, 'Expert Reviews Sleep Awards 2026 Best Mattress Winner')))
    dot = f'<span style="color:{GOLD}">&middot;</span>'
    return (f'<div style="margin-top:{30 if story else 22}px;display:flex;align-items:center;justify-content:center;gap:36px">{logos}</div>'
            f'<div style="margin-top:{24 if story else 18}px;font-size:{36 if story else 33}px;font-weight:800;color:#fff;white-space:nowrap">'
            f'100-night trial {dot} 15-year guarantee {dot} Free delivery</div>')


def panel(d, fmt):
    story = fmt == 'story'
    w, h = SIZE[fmt]
    ph = PH[fmt]
    size = d.get('size') or (80 if story else 70)
    inner = eyebrow(d['eyebrow']) + '<div style="height:16px"></div>' + headline(d, size, 'center')
    if d.get('body'):
        inner += f'<div style="margin-top:{22 if story else 16}px;font-size:{37 if story else 33}px;font-weight:600;line-height:1.3;color:{LAV};max-width:900px">{t(d["body"])}</div>'
    if d.get('awards'):
        inner += awards(story)
    return (photo(d, w, ph)
            + f'<div style="position:absolute;left:0;top:{ph - 330}px;width:100%;height:332px;background:linear-gradient(180deg, rgba(63,33,85,0) 0%, rgba(63,33,85,.72) 55%, {P} 100%)"></div>'
            + f'<div style="position:absolute;left:0;right:0;top:{ph - 110}px;bottom:{SAFE[fmt][1] + 96}px;padding:0 80px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">{inner}</div>'
            + footer(fmt))


def full(d, fmt):
    story = fmt == 'story'
    w, h = SIZE[fmt]
    size = d.get('size') or (88 if story else 76)
    if d.get('text', 'top') == 'top':
        scrim = 'linear-gradient(180deg, rgba(63,33,85,.97) 0%, rgba(63,33,85,.9) 27%, rgba(63,33,85,0) 50%, rgba(63,33,85,0) 80%, rgba(63,33,85,.92) 96%)'
        place = f'top:{SAFE[fmt][0] + (10 if story else 0)}px'
    else:
        scrim = 'linear-gradient(180deg, rgba(63,33,85,0) 34%, rgba(63,33,85,.78) 54%, rgba(63,33,85,.97) 72%)'
        place = f'bottom:{SAFE[fmt][1] + 120}px'
    inner = eyebrow(d['eyebrow']) + '<div style="height:16px"></div>' + headline(d, size, 'left')
    if d.get('body'):
        inner += f'<div style="margin-top:22px;font-size:{38 if story else 34}px;font-weight:600;line-height:1.3;color:{LAV}">{t(d["body"])}</div>'
    return (photo(d, w, h) + f'<div style="position:absolute;inset:0;background:{scrim}"></div>'
            + f'<div style="position:absolute;left:80px;right:80px;{place};text-align:left">{inner}</div>' + footer(fmt))


def page(d, port):
    w, h = SIZE[d['fmt']]
    inner = (panel if d.get('layout', 'panel') == 'panel' else full)(d, d['fmt'])
    return (f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><base href="http://127.0.0.1:{port}/">'
            '<style>@font-face{font-family:"Nunito";src:url("a/Nunito-Variable.ttf");font-weight:200 1000}html,body{margin:0}*{box-sizing:border-box}</style></head>'
            f'<body><div style="position:relative;width:{w}px;height:{h}px;overflow:hidden;background:{P};color:#fff;font-family:Nunito,sans-serif">{inner}</div></body></html>')


async def main(plan_path, outdir):
    from playwright.async_api import async_playwright
    plan = json.load(open(plan_path))
    os.makedirs(outdir, exist_ok=True)
    pages = os.path.join(KIT, '_pages')
    os.makedirs(pages, exist_ok=True)
    httpd = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(build.Quiet, directory=KIT))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    port = httpd.server_address[1]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for d in plan:
            w, h = SIZE[d['fmt']]
            pg = await b.new_page(viewport={'width': w, 'height': h})
            name = os.path.splitext(d['file'])[0] + '.html'
            open(os.path.join(pages, name), 'w').write(page(d, port))
            await pg.goto(f'http://127.0.0.1:{port}/_pages/{name}')
            await pg.evaluate('document.fonts.ready')
            await pg.evaluate('Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))')
            await pg.screenshot(path=os.path.join(outdir, d['file']), type='jpeg', quality=92, clip={'x': 0, 'y': 0, 'width': w, 'height': h})
            await pg.close()
        await b.close()
    httpd.shutdown()
    print('rendered', len(plan))


if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], sys.argv[2]))
