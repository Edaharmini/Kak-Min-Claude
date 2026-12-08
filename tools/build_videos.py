#!/usr/bin/env python3
"""Generate the 3 CHARMS HyperFrames compositions (1080x1920, 30fps)."""
import os, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "brand/charms")

CSS = """
:root{--gold:#94620F;--gold2:#E3B65C;--cream:#FBF1DE;--brown:#3B2A1A;--pink:#F2A9B5}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--cream);font-family:'Poppins',sans-serif}
#root{position:absolute;inset:0;overflow:hidden;background:linear-gradient(180deg,#FBF1DE,#F3DDB4)}
#vframe{position:absolute;left:0;top:0;width:1080px;height:1440px;overflow:hidden;background:linear-gradient(180deg,#F6E7CC,#EBCF9C)}
#vframe video{position:absolute;left:0;top:0;width:1080px;height:1440px;object-fit:cover}
#vframe img.fill{position:absolute;left:0;top:0;width:1080px;height:1440px;object-fit:cover}
#vframe img.fit{position:absolute;left:0;top:0;width:1080px;height:1440px;object-fit:contain}
#panel{position:absolute;left:0;top:1440px;width:1080px;height:480px;background:linear-gradient(180deg,#FBF1DE,#F1D9A8);border-top:8px solid var(--gold)}
.brand{position:absolute;right:150px;top:1150px;z-index:5;padding:14px 30px;border-radius:40px;background:rgba(251,241,222,.93);font-family:'Playfair Display',serif;font-weight:700;font-size:38px;letter-spacing:.08em;color:var(--gold)}
.brand small{font-family:'Poppins',sans-serif;font-weight:600;font-size:28px;letter-spacing:.04em;color:var(--brown);margin-left:14px}
.ov{position:absolute;inset:0;z-index:6;pointer-events:none}
.txt{position:absolute;left:120px;width:800px;top:290px;padding:26px 34px 30px;border-radius:36px;background:rgba(251,241,222,.95);box-shadow:0 10px 30px rgba(59,42,26,.25);color:var(--brown)}
.txt .lab{font-weight:600;font-size:28px;letter-spacing:.16em;color:var(--gold);text-transform:uppercase;margin-bottom:6px}
.txt .h{font-weight:700;font-size:52px;line-height:1.12}
.txt .h em{font-style:normal;color:var(--gold)}
.txt .s{font-weight:500;font-size:30px;line-height:1.3;margin-top:10px;color:#5b4430}
.tag{position:absolute;left:120px;top:1040px;padding:12px 32px;border-radius:40px;font-weight:700;font-size:38px;letter-spacing:.06em;color:#fff;background:var(--brown)}
.tag.gold{background:var(--gold)}
.num{position:absolute;left:120px;top:1000px;width:120px;height:120px;border-radius:60px;background:var(--gold);color:#fff;font-weight:700;font-size:60px;text-align:center;line-height:120px}
.chips{position:absolute;left:60px;top:1130px;display:flex;gap:16px}
.chip{padding:14px 26px;border-radius:40px;background:rgba(251,241,222,.95);font-weight:600;font-size:28px;color:var(--brown)}
.halal{position:absolute;right:150px;top:990px;width:136px;height:136px;border-radius:68px;background:#fff;box-shadow:0 6px 18px rgba(59,42,26,.3);z-index:5}
.halal img{position:absolute;left:8px;top:8px;width:120px;height:120px}
#end .halal{top:240px;z-index:3}
#end{position:absolute;inset:0;z-index:20;background:linear-gradient(180deg,#F7C9D0,#F3DDB4 55%,#E3B65C)}
#end > img{position:absolute;left:0;top:220px;width:1080px;height:400px;object-fit:cover}
#end .e1{position:absolute;left:0;width:1080px;top:650px;text-align:center;font-weight:700;font-size:86px;line-height:1.05;color:var(--brown)}
#end .e2{position:absolute;left:150px;width:780px;top:880px;text-align:center;padding:22px 0;border-radius:60px;background:var(--brown);color:#fff;font-weight:700;font-size:44px}
#end .e3{position:absolute;left:190px;width:700px;top:1030px;text-align:center;padding:24px 0;border-radius:70px;background:var(--gold);color:#fff;font-weight:700;font-size:54px;letter-spacing:.04em;border:6px solid #fff}
#end .e4{position:absolute;left:0;width:1080px;top:1190px;text-align:center;font-weight:600;font-size:28px;letter-spacing:.06em;color:var(--brown)}
"""

def head(duration, title):
    return f"""<!doctype html>
<html lang="ms">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<title>{title}</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{duration}" data-width="1080" data-height="1920">
<audio id="bgm" src="assets/bgm.m4a" data-start="0" data-duration="{duration}" data-track-index="9" data-volume="0.55" data-fade-out="1.5"></audio>
"""

def ov(i, start, dur, inner, track=2):
    return f'<div class="clip ov" id="ov{i}" data-start="{start}" data-duration="{dur}" data-track-index="{track}">{inner}</div>\n'

def txt(i, start, dur, lab, h, s=""):
    inner = f'<div class="txt" id="t{i}">' + (f'<div class="lab">{lab}</div>' if lab else '') + f'<div class="h">{h}</div>' + (f'<div class="s">{s}</div>' if s else '') + '</div>'
    return ov(f"t{i}", start, dur, inner)

def tag(i, start, dur, text, gold=False):
    return ov(f"g{i}", start, dur, f'<div class="tag{" gold" if gold else ""}" id="g{i}">{text}</div>')

END = lambda start, dur: f"""<div class="clip" id="end" data-start="{start}" data-duration="{dur}" data-track-index="3">
<img src="assets/02-pink-boxes-flatlay.jpg" alt="CHARMS Cream Powder Foundation"/>
<div class="halal" id="eh"><img src="assets/10-logo-halal-jakim-crop.png" alt="Halal JAKIM"/></div>
<div class="e1" id="e1">Jom Grab<br/>Sekarang!</div>
<div class="e2" id="e2">Beli 2 harga lagi jimat</div>
<div class="e3" id="e3">Jom Join Live</div>
<div class="e4" id="e4">ANGEL EDITION &middot; HALAL &middot; SPF15</div>
</div>
"""

def tail(extra_js, end_start, end_dur):
    return f"""</div>
<script>
const tl = gsap.timeline({{ paused: true }});
document.querySelectorAll('.ov').forEach(function(el){{
  var s = parseFloat(el.dataset.start), d = parseFloat(el.dataset.duration), c = el.firstElementChild;
  tl.fromTo(c, {{opacity:0, y:36}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, s);
  tl.to(c, {{opacity:0, y:-24, duration:0.25, ease:'power2.in'}}, s + d - 0.28);
}});
{extra_js}
tl.fromTo('#eh', {{opacity:0, scale:0.6}}, {{opacity:1, scale:1, duration:0.5, ease:'back.out(2)'}}, {end_start}+0.4);
tl.fromTo('#end', {{opacity:0}}, {{opacity:1, duration:0.35, ease:'power2.out'}}, {end_start});
tl.fromTo('#e1', {{opacity:0, scale:0.85}}, {{opacity:1, scale:1, duration:0.5, ease:'back.out(1.6)'}}, {end_start}+0.2);
tl.fromTo('#e2', {{opacity:0, y:40}}, {{opacity:1, y:0, duration:0.4, ease:'power3.out'}}, {end_start}+0.5);
tl.fromTo('#e3', {{opacity:0, scale:0.8}}, {{opacity:1, scale:1, duration:0.5, ease:'back.out(2)'}}, {end_start}+0.8);
tl.fromTo('#e4', {{opacity:0}}, {{opacity:1, duration:0.4}}, {end_start}+1.0);
tl.to('#e3', {{scale:1.06, duration:0.4, yoyo:true, repeat:3, ease:'sine.inOut'}}, {end_start}+1.3);
window.__timelines['main'] = tl;
tl.seek(0);
</script>
</body></html>
"""

BRAND = '<div class="brand clip" id="brand" data-start="0" data-duration="{d}" data-track-index="1">CHARMS<small>Angel Edition</small></div>\n'
HALAL = '<div class="halal clip" id="halal" data-start="0" data-duration="{d}" data-track-index="1"><img src="assets/10-logo-halal-jakim-crop.png" alt="Halal JAKIM"/></div>\n'
PANEL = '<div id="panel" class="clip" data-start="0" data-duration="{d}" data-track-index="1"></div>\n'

def video(src, dur, trim=0, track=0, cid="vid", start=0):
    return f'<video id="{cid}" class="clip" src="assets/{src}" data-start="{start}" data-duration="{dur}" data-media-start="{trim}" data-track-index="{track}" muted playsinline></video>\n'

# ---------------- V1: TUTUP CELA (demo) ----------------
def v1():
    D = 18.5
    h = head(D, "CHARMS - Tutup Cela")
    h += '<div id="vframe">' + video("demo-aplikasi-18s-lembut.mp4", 14.5) + '</div>\n'
    h += PANEL.format(d=D) + BRAND.format(d=14.1) + HALAL.format(d=14.1)
    h += tag(1, 0.2, 2.0, "SEBELUM")
    h += tag(2, 8.6, 5.4, "SELEPAS", gold=True)
    h += txt(1, 0.0, 2.4, "", "Ada <em>cela</em> di muka?", "Tengok apa jadi bila guna ni...")
    h += txt(2, 2.4, 2.6, "Cream Powder Foundation", "Angel Edition <em>7g</em>", "SPF15 &middot; Halal &middot; Dermatologist Tested")
    h += txt(3, 5.0, 3.4, "Tutup cela", "Sapu sikit je, <em>cela tertutup</em>", "Tekstur halus &amp; lembut, tak bercapuk")
    h += txt(4, 8.4, 1.9, "Bahan utama 1/3", "Minyak <em>Kelapa Dara</em>", "Melembapkan &amp; melembutkan kulit")
    h += txt(5, 10.3, 1.9, "Bahan utama 2/3", "<em>Vitamin E</em>", "Antioksidan, bantu lindungi kulit")
    h += txt(6, 12.2, 1.9, "Bahan utama 3/3", "Citrus <em>Aurantium Dulcis</em>", "Ekstrak oren, wajah nampak segar")
    h += END(14.1, D - 14.1)
    js = "tl.fromTo('#vid',{scale:1.0},{scale:1.08,duration:14.5,ease:'none'},0);"
    h += tail(js, 14.1, D - 14.1)
    return h, D, ["02-pink-boxes-flatlay.jpg"], ["demo-aplikasi-18s-lembut.mp4"]

# ---------------- V2: 3 BAHAN UTAMA ----------------
def v2():
    D = 19.0
    h = head(D, "CHARMS - 3 Bahan Utama")
    f = '<div id="vframe">\n'
    f += video("produk-tangan-4s.mp4", 4.6, 0, 0, "vid", 0)
    f += '<img id="im1" class="clip fill" src="assets/07-cream-powder-box-open.jpg" data-start="4.5" data-duration="3.6" data-track-index="0" alt=""/>\n'
    f += '<img id="im2" class="clip fill" src="assets/02-pink-boxes-flatlay.jpg" data-start="8.0" data-duration="3.6" data-track-index="0" alt=""/>\n'
    f += '<img id="im3" class="clip fit" src="assets/08-swatch-4-shades-hand.jpg" data-start="11.5" data-duration="3.6" data-track-index="0" alt=""/>\n'
    f += '</div>\n'
    h += f + PANEL.format(d=D) + BRAND.format(d=15.0) + HALAL.format(d=15.0)
    h += txt(1, 0.0, 4.5, "Cream Powder Foundation", "3 bahan utama, <em>1 jar</em>", "Bantu tutup cela, kulit tetap selesa")
    h += ov("n1", 4.5, 3.6, '<div class="num" id="n1">1</div>')
    h += txt(2, 4.5, 3.6, "Bahan utama", "Minyak <em>Kelapa Dara</em>", "Melembapkan &amp; melembutkan kulit, supaya foundation tak nampak kering atau berkerak.")
    h += ov("n2", 8.0, 3.6, '<div class="num" id="n2">2</div>')
    h += txt(3, 8.0, 3.6, "Bahan utama", "<em>Vitamin E</em>", "Antioksidan yang bantu lindungi kulit daripada faktor luaran &amp; kekalkan kelembapan.")
    h += ov("n3", 11.5, 3.6, '<div class="num" id="n3">3</div>')
    h += txt(4, 11.5, 3.6, "Bahan utama", "Citrus <em>Aurantium Dulcis</em>", "Ekstrak oren kaya antioksidan, bantu wajah nampak segar &amp; berseri.")
    h += END(15.0, D - 15.0)
    js = ("tl.fromTo('#vid',{scale:1.0},{scale:1.08,duration:4.6,ease:'none'},0);"
          "tl.fromTo('#im1',{scale:1.0},{scale:1.1,duration:3.6,ease:'none'},4.5);"
          "tl.fromTo('#im2',{scale:1.0},{scale:1.1,duration:3.6,ease:'none'},8.0);"
          "tl.fromTo('#im3',{scale:1.0},{scale:1.1,duration:3.6,ease:'none'},11.5);")
    h += tail(js, 15.0, D - 15.0)
    return h, D, ["07-cream-powder-box-open.jpg","02-pink-boxes-flatlay.jpg","08-swatch-4-shades-hand.jpg"], ["produk-tangan-4s.mp4"]

# ---------------- V3: SHADE + TAWARAN ----------------
def v3():
    D = 19.0
    h = head(D, "CHARMS - Shade & Tawaran")
    f = '<div id="vframe">\n'
    f += video("demo-aplikasi-18s-lembut.mp4", 4.0, 10.0, 0, "vid", 0)
    f += '<img id="im1" class="clip fit" src="assets/01-angel-edition-4-shade.jpg" data-start="3.9" data-duration="4.3" data-track-index="0" alt=""/>\n'
    f += '<img id="im2" class="clip fit" src="assets/08-swatch-4-shades-hand.jpg" data-start="8.1" data-duration="3.4" data-track-index="0" alt=""/>\n'
    f += video("produk-tangan-4s.mp4", 3.6, 0.5, 0, "vid2", 11.4)
    f += '</div>\n'
    h += f + PANEL.format(d=D) + BRAND.format(d=15.0) + HALAL.format(d=15.0)
    h += txt(1, 0.0, 4.0, "Cari foundation", "Yang <em>tutup cela</em> tapi ringan?", "Cuba Cream Powder Foundation Angel Edition")
    h += txt(2, 4.0, 4.1, "4 shade pilihan", "Padan <em>kulit anda</em>", "White Fairy &middot; White Dolly &middot; Royal Edition &middot; Pinkish Pinkish")
    h += txt(3, 8.1, 3.3, "Perfect coverage", "Ringan, <em>touch up mudah</em>", "Sebum control &middot; tekstur halus &amp; lembut")
    h += txt(4, 11.4, 3.6, "3 bahan utama", "3 bahan <em>istimewa</em>", "Minyak kelapa dara &middot; Vitamin E &middot; Citrus Aurantium Dulcis")
    h += END(15.0, D - 15.0)
    js = ("tl.fromTo('#vid',{scale:1.0},{scale:1.08,duration:4.0,ease:'none'},0);"
          "tl.fromTo('#im1',{scale:1.0},{scale:1.06,duration:4.3,ease:'none'},3.9);"
          "tl.fromTo('#im2',{scale:1.0},{scale:1.08,duration:3.4,ease:'none'},8.1);"
          "tl.fromTo('#vid2',{scale:1.0},{scale:1.06,duration:3.6,ease:'none'},11.4);")
    h += tail(js, 15.0, D - 15.0)
    return h, D, ["01-angel-edition-4-shade.jpg","08-swatch-4-shades-hand.jpg","02-pink-boxes-flatlay.jpg"], ["demo-aplikasi-18s-lembut.mp4","produk-tangan-4s.mp4"]

for name, fn in [("v1-tutup-cela", v1), ("v2-3-bahan-utama", v2), ("v3-shade-tawaran", v3)]:
    html, D, imgs, vids = fn()
    d = os.path.join(ROOT, "videos", name)
    os.makedirs(os.path.join(d, "assets"), exist_ok=True)
    shutil.copy(os.path.join(B, "images", "10-logo-halal-jakim-crop.png"), os.path.join(d, "assets", "10-logo-halal-jakim-crop.png"))
    shutil.copy(os.path.join(B, "audio", "bgm-original.m4a"), os.path.join(d, "assets", "bgm.m4a"))
    for i in set(imgs): shutil.copy(os.path.join(B, "images", i), os.path.join(d, "assets", i))
    for v in set(vids): shutil.copy(os.path.join(B, "video", v), os.path.join(d, "assets", v))
    open(os.path.join(d, "index.html"), "w").write(html)
    print("built", name, D)
