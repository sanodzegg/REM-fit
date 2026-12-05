"""REM-Fit social kit: animated stats reel (1080x1920, 30 fps, silent audio track).

usage: python3 reel.py <spec.json> <out.mp4> [stills]

spec.json: {"intro": {"eyebrow", "line1", "line2"},
            "stats": [{"value": 77, "decimals": 0, "suffix": "%", "statement": "..."}],
            "source": "...", "outro": {"headline", "sub", "product": "m5000"}}
"stills" writes one JPEG per scene (at its busiest moment) next to the output instead of the video.
Content stays inside y 280-1480 so the Reels interface does not cover it.
"""
import asyncio, sys, os, json, subprocess, threading, functools, http.server, socketserver

KIT = os.path.dirname(os.path.abspath(__file__))
FPS = 30
INTRO, STAT, OUTRO = 3.0, 3.2, 3.8

PAGE = r'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><style>
@font-face{font-family:"Nunito";src:url("/a/Nunito-Variable.ttf");font-weight:200 1000}
html,body{margin:0}*{box-sizing:border-box}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Nunito,sans-serif;color:#fff;
 background:radial-gradient(ellipse at 50% 44%, #5A3378 0%, #3F2155 66%)}
.star{position:absolute;border-radius:50%;background:#F3DFAE}
.col{position:absolute;left:0;right:0;top:280px;height:1040px;padding:0 90px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.eb{font-size:32px;font-weight:800;letter-spacing:.22em;color:#F3DFAE;text-transform:uppercase}
.num{font-size:370px;font-weight:900;line-height:.92;color:#F3DFAE;margin-top:18px;font-variant-numeric:tabular-nums}
.st{font-size:78px;font-weight:800;line-height:1.1;margin-top:20px;max-width:900px}
.src{font-size:27px;font-weight:600;line-height:1.35;color:#DDCCEE;margin-top:40px;max-width:900px}
.big{font-size:112px;font-weight:900;line-height:1.02}
#foot{position:absolute;left:0;right:0;top:1372px;display:flex;align-items:center;justify-content:center;gap:28px}
#foot img{height:60px;width:152px;display:block}
#foot div{font-size:32px;font-weight:800;color:#F3DFAE}
</style></head><body><div id="stage"><div id="stars"></div><div id="content"></div>
<div id="foot"><img src="/a/logo.png" alt="REM-Fit"><div>rem-fit.co.uk</div></div></div>
<script>
const SPEC = __SPEC__;
const clamp = x => Math.max(0, Math.min(1, x)), prog = (t, a, b) => clamp((t - a) / (b - a)), ease = x => 1 - Math.pow(1 - clamp(x), 3);
const esc = s => String(s || '').replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const stars = [...Array(46)].map(() => ({x: rnd() * 1080, y: rnd() * 1920, r: 2 + rnd() * 4, sp: .8 + rnd() * 1.6, ph: rnd() * 6.28}));
document.getElementById('stars').innerHTML = stars.map((s, i) => `<div class="star" id="s${i}" style="left:${s.x}px;top:${s.y}px;width:${s.r}px;height:${s.r}px"></div>`).join('');
const MOON = '<svg viewBox="0 0 220 160" width="240" height="175"><path d="M118 20a62 62 0 1 0 54 92 50 50 0 0 1-54-92z" fill="#F3DFAE"/><path d="M40 30c1 9 4 12 13 13-9 1-12 4-13 13-1-9-4-12-13-13 9-1 12-4 13-13z" fill="#F3DFAE"/><path d="M190 34c1 6 3 8 9 9-6 1-8 3-9 9-1-6-3-8-9-9 6-1 8-3 9-9z" fill="#F3DFAE"/></svg>';
const rise = (p, d = 40) => `opacity:${p};transform:translateY(${(1 - p) * d}px)`;
function scene(i, t, dur) {
  const out = 1 - prog(t, dur - .3, dur);                       // every scene fades its content out at the end
  const n = SPEC.stats.length;
  if (i === 0) {
    const a = ease(prog(t, .1, .6)), b = ease(prog(t, .4, .9)), c = ease(prog(t, .8, 1.3)), d = ease(prog(t, 1.3, 1.8));
    return `<div class="col" style="opacity:${out}"><div style="${rise(a, 0)};transform:scale(${.7 + .3 * a})">${MOON}</div>
      <div class="eb" style="margin-top:40px;${rise(b)}">${esc(SPEC.intro.eyebrow)}</div>
      <div class="big" style="margin-top:22px;${rise(c)}">${esc(SPEC.intro.line1)}</div>
      <div class="big" style="color:#F3DFAE;${rise(d)}">${esc(SPEC.intro.line2)}</div></div>`;
  }
  if (i <= n) {
    const s = SPEC.stats[i - 1], a = ease(prog(t, 0, .35)), k = ease(prog(t, .15, 1.15)), b = ease(prog(t, .95, 1.4)), c = ease(prog(t, 1.3, 1.7));
    const v = (s.value * k).toFixed(s.decimals || 0);
    return `<div class="col" style="opacity:${out}"><div class="eb" style="${rise(a, 0)}">${esc(SPEC.intro.eyebrow)}</div>
      <div class="num" style="opacity:${a};transform:scale(${.86 + .14 * k})">${v}${esc(s.suffix || '')}</div>
      <div class="st" style="${rise(b)}">${esc(s.statement)}</div>
      <div class="src" style="opacity:${c}">${esc(SPEC.source)}</div></div>`;
  }
  const o = SPEC.outro, a = ease(prog(t, .1, .6)), b = ease(prog(t, .5, 1.0)), c = ease(prog(t, .9, 1.4)), d = ease(prog(t, 1.2, 1.9));
  const logos = ['gh', 'ghi', 'er'].map((g, j) => { const p = ease(prog(t, .5 + j * .15, 1.0 + j * .15)); return `<img src="/a/${g}.png" style="height:170px;display:block;opacity:${p};transform:scale(${.8 + .2 * p})">`; }).join('');
  return `<div class="col"><div class="big" style="font-size:92px;${rise(a)}">${esc(o.headline)}</div>
    <div style="display:flex;gap:44px;align-items:center;justify-content:center;margin-top:44px">${logos}</div>
    <div style="margin-top:40px;font-size:40px;font-weight:800;line-height:1.25;color:#F3DFAE;white-space:nowrap;${rise(c)}">${esc(o.sub)}</div>
    <img src="/a/${o.product || 'm5000'}.png" style="margin-top:46px;width:700px;height:342px;display:block;${rise(d, 90)}"></div>`;
}
window.renderScene = (i, t, dur, T) => {
  document.getElementById('content').innerHTML = scene(i, t, dur);
  stars.forEach((s, j) => { document.getElementById('s' + j).style.opacity = .22 + .3 * (1 + Math.sin(T * s.sp + s.ph)) / 2; });
  return Promise.all([...document.images].map(im => im.decode().catch(() => {})));
};
</script></body></html>'''


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


async def main(spec_path, out, stills):
    from playwright.async_api import async_playwright
    spec = json.load(open(spec_path))
    durs = [INTRO] + [STAT] * len(spec['stats']) + [OUTRO]
    work = os.path.join(KIT, '_pages')
    os.makedirs(work, exist_ok=True)
    open(os.path.join(work, 'reel.html'), 'w').write(PAGE.replace('__SPEC__', json.dumps(spec)))
    httpd = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=KIT))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    port = httpd.server_address[1]
    tmpdir = os.path.join(work, 'reel_scenes')
    os.makedirs(tmpdir, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto(f'http://127.0.0.1:{port}/_pages/reel.html')
        await pg.evaluate('document.fonts.ready')
        clip = {'x': 0, 'y': 0, 'width': 1080, 'height': 1920}
        T0, parts = 0.0, []
        for i, dur in enumerate(durs):
            if stills:
                t = dur - 0.6 if i < len(durs) - 1 else dur - 0.1
                await pg.evaluate(f'renderScene({i},{t},{dur},{T0 + t})')
                await pg.screenshot(path=f'{os.path.splitext(out)[0]}-still{i}.jpg', type='jpeg', quality=85, clip=clip)
            else:
                part, tmp = os.path.join(tmpdir, f's{i}.mp4'), os.path.join(tmpdir, f's{i}.tmp.mp4')
                ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                       '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
                for f in range(round(dur * FPS)):
                    t = f / FPS
                    await pg.evaluate(f'renderScene({i},{t},{dur},{T0 + t})')
                    ff.stdin.write(await pg.screenshot(type='jpeg', quality=92, clip=clip))
                ff.stdin.close()
                if ff.wait() != 0:
                    sys.exit(f'scene {i} failed')
                os.replace(tmp, part)
                parts.append(part)
            T0 += dur
        await b.close()
    httpd.shutdown()
    if stills:
        return
    lst = os.path.join(tmpdir, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    joined = os.path.join(tmpdir, 'joined.mp4')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined], check=True)
    tmp = os.path.splitext(out)[0] + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', joined, '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '96k', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out)
    print('wrote', out, round(sum(durs), 1), 's')


if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], sys.argv[2], len(sys.argv) > 3 and sys.argv[3] == 'stills'))
