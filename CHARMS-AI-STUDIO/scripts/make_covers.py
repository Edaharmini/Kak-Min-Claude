#!/usr/bin/env python3
"""Jana cover TikTok 1080x1920: frame footage (tonemap SDR) + kotak tajuk gaya CHARMS. Jalankan: python3 -I scripts/make_covers.py"""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..')); P=f'{ROOT}/projects/hydra-10x10s'
SRC={'1':'IMG_0601','2':'IMG_0602','4':'IMG_0604'}
T={1:('2',1.2,'1 PRODUK, 3 FUNGSI. APA TU?'),2:('1',1.5,'SPF50+ DALAM TINTED MOISTURISER?'),3:('4',1.5,'ADA SIJIL HALAL TAK HYDRA FRESH?'),
4:('1',1.5,'RUTIN PAGI BOLEH RINGKAS KE?'),5:('2',2.0,'APA BAHAN DALAM HYDRA FRESH?'),6:('4',1.5,'APA PENYELIDIK JUMPA DALAM HYDRA FRESH?'),
7:('1',1.5,'SUNSCREEN HANYA UNTUK PANTAI?'),8:('2',1.5,'KENAPA ADA FERUM OKSIDA DALAM HYDRA FRESH?'),9:('1',1.5,'APA ISTIMEWA HYDRA FRESH?'),10:('4',1.5,'NAK TINTED MOISTURISER BERSPF?')}
FONT='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
if not os.path.exists(FONT): FONT='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
VF='zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920'
os.makedirs(f'{P}/tiktok/covers',exist_ok=True)
for n,(c,t,title) in T.items():
    raw=f'{P}/tiktok/covers/_raw{n}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f'{P}/footage/{SRC[c]}.MOV','-frames:v','1','-vf',VF,raw],check=True)
    im=Image.open(raw).convert('RGB'); d=ImageDraw.Draw(im); f=ImageFont.truetype(FONT,64)
    # wrap
    words=title.split(); lines=[]; cur=''
    for w in words:
        if d.textlength((cur+' '+w).strip(),font=f)<=640: cur=(cur+' '+w).strip()
        else: lines.append(cur); cur=w
    lines.append(cur); lh=82; h=len(lines)*lh+70; w=700; x=(1080-w)//2; y=380
    for off,col in ((14,(254,44,85)),(7,(37,244,238))):  # pink, cyan offset borders
        d.rectangle([x-off,y-off,x+w+off,y+h+off],outline=col,width=6)
    d.rectangle([x,y,x+w,y+h],fill=(255,255,255))
    for i,l in enumerate(lines):
        tw=d.textlength(l,font=f); d.text((x+(w-tw)/2,y+35+i*lh),l,font=f,fill=(0,0,0))
    im.save(f'{P}/tiktok/covers/cover_v{n:02d}.jpg',quality=92); os.remove(raw)
print('ok')
