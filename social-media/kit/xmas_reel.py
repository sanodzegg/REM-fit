"""REM-Fit social kit: Christmas photo reel (1080x1920, 30 fps, silent audio track).

usage: python3 xmas_reel.py <spec.json> <out.mp4> [stills]

spec.json: {"scenes": [
  {"type": "pan",   "photo": "x-....jpg", "from": [x, y, w], "to": [x, y, w], "dur": 3.2, "eyebrow": "...",
   "lines": [["white line", false], ["gold line", true]], "size": 92, "small": "optional credit"},
  {"type": "panel", "photo": ..., "from": ..., "to": ..., "dur": 3.4, "eyebrow": "...", "lines": [...], "size": 84, "awards": true}]}
Crops are fractions of the photo (left, top, width); the camera moves from "from" to "to" over the scene.
pan: photo fills the frame, text over a purple scrim at the top. panel: photo across the top, text centred beneath, logo and web address.
Text stays inside y 280-1480 so the Reels interface does not cover it. "stills" writes one JPEG per scene instead of the video.
"""
import asyncio, sys, os, json, subprocess, threading, functools, socketserver, shutil
from PIL import Image
import build
from build import KIT

FPS, XF = 30, 0.45

PAGE = r'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><style>
@font-face{font-family:"Nunito";src:url("/a/Nunito-Variable.ttf");font-weight:200 1000}
html,body{margin:0}*{box-sizing:border-box}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Nunito,sans-serif;color:#fff;background:#3F2155}
.sc{position:absolute;inset:0;overflow:hidden;background:#3F2155}
.ph{position:absolute;left:0;top:0;overflow:hidden;width:1080px}
.ph img{position:absolute;left:0;top:0;transform-origin:0 0;will-change:transform}
.eb{font-size:32px;font-weight:800;letter-spacing:.22em;color:#F3DFAE;text-transform:uppercase}
.ln{font-weight:900;line-height:1.06}
.sm{font-size:27px;font-weight:700;color:#DDCCEE;margin-top:26px}
.aw{display:flex;align-items:center;justify-content:center;gap:36px;margin-top:34px}
.aw img{height:96px;display:block}
.pr{margin-top:26px;font-size:36px;font-weight:800;white-space:nowrap}
.foot{position:absolute;left:0;right:0;top:1400px;display:flex;align-items:center;justify-content:center;gap:28px}
.foot img{height:60px;width:152px;display:block}.foot div{font-size:32px;font-weight:800;color:#F3DFAE}
</style></head><body><div id="stage"></div>
<script>
const SPEC = __SPEC__, XF = __XF__;
const clamp = x => Math.max(0, Math.min(1, x)), ease = x => 1 - Math.pow(1 - clamp(x), 3);
const esc = s => String(s || '').replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const stage = document.getElementById('stage');
let start = 0;
SPEC.scenes.forEach((s, i) => {
  s.start = start; start += s.dur;
  const panel = s.type === 'panel', H = panel ? 1000 : 1920;
  s.H = H;
  const lines = s.lines.map((l, k) => `<div class="ln r" data-k="${k + 1}" style="font-size:${s.size || 92}px;color:${l[1] ? '#F3DFAE' : '#fff'}">${esc(l[0])}</div>`).join('');
  const dot = '<span style="color:#F3DFAE">&middot;</span>';
  const aw = s.awards ? `<div class="aw r" data-k="${s.lines.length + 1}"><img src="/a/gh.png" alt=""><img src="/a/ghi.png" alt=""><img src="/a/er.png" alt=""></div>
    <div class="pr r" data-k="${s.lines.length + 2}">100-night trial ${dot} 15-year guarantee ${dot} Free delivery</div>` : '';
  const small = s.small ? `<div class="sm r" data-k="${s.lines.length + 1}">${esc(s.small)}</div>` : '';
  const text = `<div class="eb r" data-k="0">${esc(s.eyebrow)}</div><div style="height:18px"></div>${lines}${small}${aw}`;
  const body = panel
    ? `<div style="position:absolute;left:0;top:670px;width:100%;height:332px;background:linear-gradient(180deg, rgba(63,33,85,0) 0%, rgba(63,33,85,.72) 55%, #3F2155 100%)"></div>
       <div style="position:absolute;left:0;right:0;top:900px;height:480px;padding:0 70px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">${text}</div>
       <div class="foot"><img src="/a/logo.png" alt="REM-Fit"><div>rem-fit.co.uk</div></div>`
    : `<div style="position:absolute;inset:0;background:linear-gradient(180deg, rgba(63,33,85,.97) 0%, rgba(63,33,85,.9) 27%, rgba(63,33,85,0) 50%, rgba(63,33,85,0) 86%, rgba(63,33,85,.6) 100%)"></div>
       <div style="position:absolute;left:80px;right:80px;top:300px;text-align:left">${text}</div>`;
  const el = document.createElement('div');
  el.className = 'sc'; el.id = 'sc' + i; el.style.zIndex = i;
  el.innerHTML = `<div class="ph" style="height:${H}px"><img id="im${i}" src="/a/${s.photo}" alt="" style="width:${s.sw}px;height:${s.sh}px"></div>${body}`;
  stage.appendChild(el);
});
window.TOTAL = start;
window.setT = t => {
  SPEC.scenes.forEach((s, i) => {
    const el = document.getElementById('sc' + i), lt = t - s.start;
    const on = lt >= 0 && lt <= s.dur + XF + 0.05;
    el.style.display = on ? 'block' : 'none';
    if (!on) return;
    el.style.opacity = i === 0 ? 1 : clamp(lt / XF);
    const p = clamp(lt / (s.dur + XF)), q = p * p * (3 - 2 * p) * 0.35 + p * 0.65;      // mostly linear, soft at the ends
    const c = [0, 1, 2].map(j => s.from[j] + (s.to[j] - s.from[j]) * q), sc = 1080 / (c[2] * s.sw);
    document.getElementById('im' + i).style.transform = `translate(${-c[0] * s.sw * sc}px,${-c[1] * s.sh * sc}px) scale(${sc})`;
    el.querySelectorAll('.r').forEach(r => { const a = ease((lt - 0.3 - 0.2 * (+r.dataset.k)) / 0.55); r.style.opacity = a; r.style.transform = `translateY(${(1 - a) * 36}px)`; });
  });
};
</script></body></html>'''


async def main(spec_path, out, stills):
    from playwright.async_api import async_playwright
    spec = json.load(open(spec_path))
    for s in spec['scenes']:
        s['sw'], s['sh'] = Image.open(os.path.join(KIT, 'a', s['photo'])).size
        hh = 1000 if s['type'] == 'panel' else 1920
        for c in (s['from'], s['to']):
            assert c[0] + c[2] <= 1.0005 and c[1] * s['sh'] + c[2] * s['sw'] * hh / 1080 <= s['sh'] + 1, (s['photo'], c, 'crop runs off the photo')
    pages = os.path.join(KIT, '_pages')
    os.makedirs(pages, exist_ok=True)
    open(os.path.join(pages, 'xmas_reel.html'), 'w').write(PAGE.replace('__SPEC__', json.dumps(spec)).replace('__XF__', str(XF)))
    httpd = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(build.Quiet, directory=KIT))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    frames = out + '.frames'
    shutil.rmtree(frames, ignore_errors=True)
    os.makedirs(frames)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto(f'http://127.0.0.1:{httpd.server_address[1]}/_pages/xmas_reel.html')
        await pg.evaluate('document.fonts.ready')
        await pg.evaluate('Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))')
        total = await pg.evaluate('window.TOTAL')
        if stills:
            t0 = 0
            for i, s in enumerate(spec['scenes']):
                for tag, tt in (('a', t0 + 0.9), ('b', t0 + s['dur'] - 0.1)):
                    await pg.evaluate(f'window.setT({tt})')
                    await pg.screenshot(path=f'{out}.scene{i + 1}{tag}.jpg', type='jpeg', quality=85)
                t0 += s['dur']
        else:
            n = round(total * FPS)
            for f in range(n):
                await pg.evaluate(f'window.setT({f / FPS})')
                await pg.screenshot(path=os.path.join(frames, f'f{f:05d}.jpg'), type='jpeg', quality=92)
        await b.close()
    httpd.shutdown()
    if not stills:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(frames, 'f%05d.jpg'), '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-shortest', '-movflags', '+faststart', out], check=True)
        print('wrote', out, round(total, 1), 's')
    shutil.rmtree(frames, ignore_errors=True)


if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], sys.argv[2], len(sys.argv) > 3))
