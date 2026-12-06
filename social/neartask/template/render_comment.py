"""NearTask 'Comment a word' campaign posts (feed 1080x1350 + story 1080x1920)."""
import base64, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parents[2]
PHOTOS = HERE.parent / "photos"
OUT = HERE / "out"; OUT.mkdir(exist_ok=True)

POSTS = [
    dict(slug='comment-hiring', photo='hiring.jpg', pos='50% 30%', tag='HIRING?', word='HIRING',
         l1='We share your vacancy', l2='for free.', credit='Thilina Alagiyawanna / Unsplash'),
    dict(slug='comment-work', photo='work.jpg', pos='50% 25%', tag='LOOKING FOR WORK?', word='WORK',
         l1='We send you local jobs', l2='for free.', credit='Ozkan Guner / Unsplash'),
]

def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()

ICON = ('<svg viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">'
        '<rect width="512" height="512" rx="112" fill="#fff"/>'
        '<ellipse cx="256" cy="420" rx="120" ry="30" fill="none" stroke="#FFC93C" stroke-width="22"/>'
        '<path d="M256 70c-70 0-126 55-126 124 0 86 99 162 118 177a12 12 0 0 0 16 0c19-15 118-91 118-177 0-69-56-124-126-124z" fill="#0E7C7B"/>'
        '<path d="M193 196l43 43 83-83" fill="none" stroke="#fff" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def fonts():
    return "".join(f"@font-face{{font-family:PJS;font-weight:{w};src:url(data:font/woff2;base64,"
                   f"{b64(HERE / f'plus-jakarta-sans-latin-{w}-normal.woff2')}) format('woff2')}}" for w in (500,700,800))

def img(path, mime): return f"data:{mime};base64,{b64(ROOT / path)}"

def html(p, H):
    photoH = H - 420 - (0 if H==1350 else 200)
    soc = "".join(f'<img src="{img("brand/soc-"+n+".png","image/png")}">' for n in ("ig","fb","tt"))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fonts()}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:{H}px;font-family:PJS;overflow:hidden;background:#0E7C7B;position:relative}}
.ph{{position:absolute;left:0;right:0;top:0;height:{photoH}px;background:url(data:image/jpeg;base64,{b64(PHOTOS/p['photo'])}) {p['pos']}/cover}}
.top{{position:absolute;left:56px;top:{52 if H==1350 else 250}px}}
.logo{{display:flex;align-items:center;gap:18px;background:#fff;padding:12px 26px 12px 12px;border-radius:24px;box-shadow:0 6px 20px rgba(0,0,0,.18)}}
.logo svg{{width:72px;height:72px}} .logo span{{color:#0E7C7B;font-weight:800;font-size:40px;letter-spacing:-.5px}}
.bubble{{position:absolute;right:48px;top:{photoH-250}px;background:#fff;border-radius:34px;padding:22px 34px 24px;box-shadow:0 10px 30px rgba(0,0,0,.28)}}
.bubble:after{{content:"";position:absolute;left:46px;bottom:-26px;border:18px solid transparent;border-top:26px solid #fff;border-left:26px solid #fff;border-bottom:0}}
.bubble small{{display:block;color:#0E7C7B;font-weight:700;font-size:28px;margin-bottom:10px;line-height:1.2}}
.bubble b{{display:block;color:#0b2b2b;font-weight:800;font-size:64px;letter-spacing:-1px;line-height:1.05}}
.bubble b i{{font-style:normal;background:#FFC93C;padding:0 14px;border-radius:14px}}
.tag{{position:absolute;left:56px;top:{photoH-26}px;background:#FFC93C;color:#0b2b2b;font-weight:800;font-size:24px;letter-spacing:1.5px;padding:11px 22px;border-radius:999px}}
h1{{position:absolute;left:56px;right:56px;top:{photoH+48}px;color:#fff;font-weight:800;font-size:60px;line-height:1.05;letter-spacing:-1.5px;white-space:nowrap}}
h1 em{{font-style:normal;color:#FFC93C}}
.pts{{position:absolute;left:56px;top:{photoH+125}px;color:#FFC93C;font-weight:700;font-size:26px}}
.foot{{position:absolute;left:56px;right:56px;top:{photoH+190}px;display:flex;justify-content:space-between;align-items:center}}
.stores{{display:flex;gap:14px}} .stores img{{height:62px}}
.soc{{display:flex;gap:14px}} .soc img{{width:62px;height:62px}}
.url{{position:absolute;left:56px;top:{photoH+290}px;color:#fff;font-weight:800;font-size:38px}}
.cr{{position:absolute;right:14px;top:{photoH-30}px;color:#fff;font-size:15px;font-weight:500;text-shadow:0 1px 4px rgba(0,0,0,.6)}}
</style></head><body>
<div class="ph"></div>
<div class="top"><div class="logo">{ICON}<span>NearTask</span></div></div>
<div class="bubble"><small>Comment below</small><b>💬 <i>{p['word']}</i></b></div>
<div class="tag">{p['tag']}</div>
<h1 id="h">{p['l1']} <em>{p['l2']}</em></h1>
<div class="pts">Free to join · No commission · Available across the UK</div>
<div class="foot"><div class="stores"><img src="{img('badges/app-store.svg','image/svg+xml')}"><img src="{img('badges/google-play.svg','image/svg+xml')}"></div><div class="soc">{soc}</div></div>
<div class="url">neartask.co.uk</div>
<div class="cr">Photo: {p['credit']}</div>
<script>const h=document.getElementById('h');let f=60;while(h.scrollWidth>h.clientWidth&&f>36){{f-=2;h.style.fontSize=f+'px'}}</script>
</body></html>"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for H, suf in ((1350, 'feed'), (1920, 'story')):
        pg = b.new_page(viewport={"width":1080,"height":H})
        for p in POSTS:
            pg.set_content(html(p, H)); pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT/f"{p['slug']}-{suf}.png")); print("ok", p['slug'], suf)
        pg.close()
    b.close()
