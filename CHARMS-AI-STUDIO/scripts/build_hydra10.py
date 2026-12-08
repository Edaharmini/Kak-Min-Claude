#!/usr/bin/env python3
"""Bina 10 projek HyperFrames (preview) untuk hydra-10x10s daripada salinan footage.
Guna: python3 -I scripts/build_hydra10.py   (jalankan dari CHARMS-AI-STUDIO/)"""
import os, shutil, subprocess, json, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
P = f'{ROOT}/projects/hydra-10x10s'
SRC = {'1': f'{P}/footage/IMG_0601.MOV', '2': f'{P}/footage/IMG_0602.MOV', '4': f'{P}/footage/IMG_0604.MOV'}
GSAP = f'{ROOT}/node_modules/hyperframes/dist/vendor/npm/gsap@3.15.0/dist/gsap.min.js'
CROPS = f'{P}/docs-pages/crops'
HOLD = 2.6
# segments: (clip, start, end). hook=(text,end). caps=[(text,s,e)]. proof=(kind,payload,s,e). endcard=(s) ; cta flag
V = {
 1: dict(seg=[('2',0,6.4),('4',0,6.0)], hook=('1 produk.<br>3 fungsi.',2.6), caps=[('Melembapkan',2.6,4.4),('Melindungi',4.4,6.2),('Menyerikan',6.2,8.0),('Rutin lebih ringkas',10.7,12.3)],
         proof=[('quote',['2 in 1. Mudah. Protect my skin.','Nur Hidayah'],'Pengalaman pengguna. Hasil berbeza-beza.',8.3,10.5)]),
 2: dict(seg=[('1',0,6.9),('2',0,5.5)], hook=('SPF50+<br>PA++++',2.6), caps=[('Perlindungan UV harian',2.6,5.0),('Sapu semula tiap 2–3 jam',8.6,10.4),('Gunakan setiap hari',10.5,12.3)],
         proof=[('img','spf.jpg','Laporan SPF (in vitro) [SAHKAN]',5.2,8.4)]),
 3: dict(seg=[('4',0,8.4),('2',0,4.0)], hook=('Halal.<br>Dari Malaysia.',2.6), caps=[('Hydra Fresh daripada CHARMS',2.6,4.8),('Halal • Sains • Multifungsi',9.2,12.2)],
         proof=[('img','halal.jpg','Sijil Halal [SAHKAN tarikh]',5.0,9.0)]),
 4: dict(seg=[('1',0,4.0),('4',0,8.4)], hook=('Rutin pagi?<br>Ringkaskan.',2.6), caps=[('Kurang langkah',2.6,4.0),('Sapukan 2 jari untuk wajah & leher',4.1,6.5),('Pelembap + SPF dalam satu',6.6,8.6),('Satu langkah, lebih ringkas',10.9,12.3)],
         proof=[('quote',['Tinted moisturiser is a yes! … easy to wear &amp; remove pula tu','Putri Natasya'],'Pengalaman pengguna. Hasil berbeza-beza.',8.8,10.8)]),
 5: dict(seg=[('2',1,8.3),('4',0,5.1)], hook=('Berwarna. Tapi<br>lebih dari itu.',2.6), caps=[('Melembapkan • Melindungi • Menyerikan',10.2,12.3)],
         proof=[('text',['Aloe Vera organik<span class="sb">membantu melembapkan kulit</span>', 'Minyak zaitun<span class="sb">membantu melembutkan kulit</span>'],'Bahan dalam Hydra Fresh',2.8,6.2),('text',['Vitamin E<span class="sb">antioksidan, membantu melindungi kulit</span>', 'Ferum oksida<span class="sb">warna tinted &amp; sokongan perlindungan cahaya nampak</span>'],'Bahan dalam Hydra Fresh',6.4,9.9)]),
 6: dict(seg=[('4',0,6.0),('2',0,6.4)], hook=('Ringkaskan<br>rutin anda.',2.6), caps=[('Bukan sainsnya.',2.6,5.0),('Dalam kajian, bukan janji hasil',9.9,12.3)],
         proof=[('text',['Dalam kajian 20 sukarelawan, tona kulit dilaporkan lebih cerah 3.23% dan kemerahan turun 5.75% (set produk CHARMS).'],'Sumber: J. Dermatologic Sci. &amp; Cosmetic Tech. 2025',5.2,9.6)]),
 7: dict(seg=[('1',0,6.9),('2',0,5.5)], hook=('Sunscreen hanya<br>untuk pantai?',2.8), caps=[('Gunakan setiap hari',2.8,4.6),('Bukan bila panas je',4.7,6.4),('Sapu semula tiap 2–3 jam',6.5,8.6)],
         proof=[('quote',['Dah try tinted moisturiser mmg best kulit basah je tak oily..','suraya_nz'],'Pengalaman pengguna. Hasil berbeza-beza.',8.9,12.2)]),
 8: dict(seg=[('2',0,7.4),('4',0,5.0)], hook=('Ferum oksida<br>dalam formula',2.8), caps=[('Sokongan perlindungan daripada cahaya nampak',2.8,5.8)],
         proof=[('text',['Ferum oksida (iron oxides)','dalam formulasi berwarna menyokong perlindungan daripada cahaya nampak'],'Bahan',6.0,10.0),('text',['Vitamin E','antioksidan, membantu melindungi kulit'],'Bahan',10.2,12.2)]),
 9: dict(seg=[('1',0.2,1.44),('2',1.0,2.24),('4',0.5,1.74),('1',2.5,3.74),('2',4.0,5.24),('4',3.0,4.24),('1',4.5,5.74),('2',6.0,7.24),('4',5.0,6.24),('1',5.5,6.74)],
         hook=('Hydra<br>Fresh',2.4), caps=[('SPF50+ PA++++',2.4,4.4),('Melembapkan • Melindungi • Menyerikan',4.5,7.0),('Satu produk, tiga fungsi',10.0,12.3)],
         proof=[('quote',['Sekarang yakin dengan penggunaan Hydra Fresh Tinted Moisturiser','Eka'],'Pengalaman pengguna. Hasil berbeza-beza.',7.4,9.8)]),
 10: dict(seg=[('4',0,8.4),('1',0,4.0)], hook=('Cari<br>Hydra Fresh',2.6), caps=[('Berwarna • SPF50+ PA++++',2.6,5.2),('Rutin lebih ringkas',9.4,12.2)],
         proof=[('img','halal.jpg','Sijil Halal [SAHKAN tarikh]',5.4,9.2)]),
}
def sh(*a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
def build_base(n, d, out):
    tmp = f'{out}/_tmp'; os.makedirs(tmp, exist_ok=True); parts = []
    for i, (c, a, b) in enumerate(d['seg']):
        f = f'{tmp}/s{i}.mp4'
        sh('ffmpeg','-y','-ss',str(a),'-t',str(b-a),'-i',SRC[c],'-vf','zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30',
           '-af','volume=0.7,alimiter=limit=0.8,aresample=48000','-c:v','libx264','-crf','17','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-ar','48000','-ac','2','-b:a','160k',f)
        parts.append(f)
    lst = f'{tmp}/l.txt'; open(lst,'w').write(''.join(f"file '{p}'\n" for p in parts))
    cat = f'{tmp}/cat.mp4'; sh('ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-c','copy',cat)
    dur = sum(b-a for _,a,b in d['seg']); hold = d.get('hold', HOLD); T = round(dur+hold, 2)
    base = f'{out}/assets/base.mp4'
    sh('ffmpeg','-y','-i',cat,'-vf',f'tpad=stop_mode=clone:stop_duration={hold}' if hold else 'null','-af','apad','-t',str(T),'-c:v','libx264','-crf','17','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-ar','48000','-b:a','160k',base)
    shutil.rmtree(tmp); return T
def esc(s): return s
def page(n, d, T):
    hs, he = 0, d['hook'][1]
    els, js = [], []
    els.append(f'<div id="hook" class="clip hk" data-start="0" data-duration="{he}" data-track-index="1"><div class="box big" id="hookbox">{d["hook"][0]}</div></div>')
    js.append(f'tl.fromTo("#hookbox",{{scale:0.9,y:20}},{{scale:1,y:0,duration:0.35,ease:"power3.out"}},0);tl.to("#hookbox",{{opacity:0,duration:0.18,ease:"power2.in"}},{round(he-0.22,2)});')
    for i,(t,s,e) in enumerate(d['caps']):
        els.append(f'<div id="cap{i}" class="clip cp" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="2"><div class="box" id="capbox{i}">{t}</div></div>')
        js.append(f'tl.fromTo("#capbox{i}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.22,ease:"power2.out"}},{s});tl.to("#capbox{i}",{{opacity:0,duration:0.12,ease:"power1.in"}},{round(e-0.14,2)});')
    endstart = round(T-d.get('hold',HOLD), 2)
    for k,(kind,payload,label,ps,pe) in enumerate(d.get('proof',[])):
        hdr='BUKTI'
        if kind=='img': body=f'<img src="assets/{payload}" alt="{label}">'
        elif kind=='quote': hdr='KATA PENGGUNA'; body=f'<div class="ptxt"><p class="q">“{payload[0]}”</p><span class="sb">— {payload[1]}</span></div>'
        else: body='<div class="ptxt">'+''.join(f'<p>{x}</p>' for x in payload)+'</div>'
        els.append(f'<div id="proof{k}" class="clip pf" data-start="{ps}" data-duration="{round(pe-ps,2)}" data-track-index="{3+k}"><div class="card" id="proofcard{k}"><div class="ph">{hdr}</div>{body}<div class="pl">{label}</div></div></div>')
        js.append(f'tl.fromTo("#proofcard{k}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},{ps});tl.to("#proofcard{k}",{{opacity:0,duration:0.15,ease:"power1.in"}},{round(pe-0.17,2)});')
    cta = '<div class="cta"><b>SALE ONZZZ!</b><br>Check harga di link dekat bawah<br>Jom join LIVE Kak Min</div>' 
    els.append(f'<div id="end" class="clip en" data-start="{endstart}" data-duration="{round(T-endstart,2)}" data-track-index="9"><div class="scrim" id="endscrim"></div><div class="endbox" id="endbox"><img class="hj" src="assets/hydra.jpg" alt="CHARMS Hydra Fresh Tinted Moisturiser"><div class="tag">Hydra Fresh Tinted Moisturiser<br>SPF50+ PA++++</div>{cta}</div></div>')
    js.append(f'tl.fromTo("#endscrim",{{opacity:0}},{{opacity:1,duration:0.3,ease:"power1.out"}},{endstart});tl.fromTo("#endbox",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{round(endstart+0.1,2)});')
    js.append(f'tl.fromTo("#basewrap",{{scale:1}},{{scale:1.06,duration:{T},ease:"none"}},0);')
    css = '''*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#111}
#root{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;font-family:Montserrat,Inter,sans-serif}
#basewrap{position:absolute;left:0;top:0;width:1080px;height:1920px}
#base{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.hk{position:absolute;left:120px;top:330px;width:768px;text-align:center}
.cp{position:absolute;left:120px;top:330px;width:768px;text-align:center}
.box{display:inline-block;background:rgba(24,20,14,.62);color:#fff;border-radius:28px;padding:20px 32px;font-weight:700;font-size:58px;line-height:1.15}
.box.big{font-weight:800;font-size:82px;line-height:1.08;padding:28px 38px}
.pf{position:absolute;left:120px;top:360px;width:768px}
.card{background:#fff;border-radius:26px;padding:22px 26px;color:#1c1b19;text-align:center}
.ph{font-weight:800;font-size:28px;letter-spacing:.2em;color:#555;margin-bottom:12px}
.card img{display:block;width:100%;height:560px;object-fit:contain;background:#faf8f3}
.ptxt{min-height:300px;display:flex;flex-direction:column;justify-content:center;gap:14px}.ptxt p{font-weight:700;font-size:42px;line-height:1.15}.ptxt .q{font-size:40px;font-weight:600}.ptxt .sb{display:block;font-weight:400;font-size:28px;line-height:1.25;opacity:.85}
.pl{font-weight:600;font-size:32px;margin-top:14px;line-height:1.25}
.en{position:absolute;left:0;top:0;width:1080px;height:1920px}
.scrim{position:absolute;left:0;top:0;width:1080px;height:1920px;background:rgba(24,20,14,.66)}
.endbox{position:absolute;left:150px;top:380px;width:630px;text-align:center;color:#fff}
.logo{display:inline-block;border:4px dashed #fff;padding:30px 44px;font-weight:800;font-size:52px;letter-spacing:.04em}
.hj{display:block;margin:0 auto;width:520px;height:362px;object-fit:cover;border-radius:22px}
.tag{margin-top:28px;font-weight:700;font-size:36px;line-height:1.25}
.cta{margin-top:30px;font-weight:700;font-size:36px;line-height:1.3;color:#fff;border-top:3px solid #fff;padding-top:22px}.cta b{font-size:58px;letter-spacing:.02em}'''
    return f'''<!doctype html>
<html lang="ms"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">
<div id="basewrap"><video id="base" class="clip" src="assets/base.mp4" data-start="0" data-duration="{T}" data-track-index="0" data-has-audio="true" playsinline></video></div>
{chr(10).join(els)}
</div>
<script>const tl=gsap.timeline({{paused:true}});{''.join(js)}window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
if __name__ == '__main__':
    import sys
    only = [int(x) for x in sys.argv[1:]] or list(V)
    for n in only:
        d = V[n]; out = f'{P}/composition/v{n:02d}'; os.makedirs(f'{out}/assets', exist_ok=True)
        shutil.copy(GSAP, f'{out}/assets/gsap.min.js')
        for f in ('spf.jpg','halal.jpg'): shutil.copy(f'{CROPS}/{f}', f'{out}/assets/{f}')
        shutil.copy(f'{ROOT}/brand-dna/hydra-images/hydra-jar-crop.jpg', f'{out}/assets/hydra.jpg')
        T = round(sum(b-a for _,a,b in d['seg'])+d.get('hold',HOLD),2) if os.environ.get('PAGES_ONLY') else build_base(n, d, out)
        h = page(n, d, T)
        if os.environ.get('FINAL'):
            import re
            h = re.sub(r'\s*\[SAHKAN[^\]]*\]', '', h)
        open(f'{out}/index.html','w').write(h)
        json.dump({'name':f'hydra-v{n:02d}','private':True}, open(f'{out}/package.json','w'))
        print(f'v{n:02d} T={T}s')
