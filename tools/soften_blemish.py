#!/usr/bin/env python3
"""Auto-detect small red blemishes (numpy only) and blend them into smoothed skin, per frame.
usage: soften_blemish.py in.mp4 out.mp4 [test_frame_seconds ...]"""
import sys, subprocess, numpy as np
W,H=1080,1440

def box(a,r):
    """separable box blur with edge clamp, a: HxW or HxWxC float32"""
    k=2*r+1
    for ax in (0,1):
        p=[(0,0)]*a.ndim; p[ax]=(r+1,r)
        c=np.cumsum(np.pad(a,p,mode='edge'),axis=ax,dtype=np.float64)
        n=a.shape[ax]
        a=((np.take(c,range(k,k+n),axis=ax)-np.take(c,range(0,n),axis=ax))/k).astype(np.float32)
    return a

def process(fr, n=10**9):
    f=fr.astype(np.float32)
    # work at half res
    h=f[::2,::2]
    red=h[...,0]-0.5*(h[...,1]+h[...,2])
    d=box(red,2)-box(red,10)
    # exclude non-skin (blue hijab / dark) : need R>B
    skin=((h[...,0]>h[...,2]+8)&(h[...,0]>110)).astype(np.float32)
    inner=box(skin,7)>0.97                       # whole neighbourhood is skin (drops face edge, hijab, brows)
    lum=h.mean(axis=2); dl=lum-box(lum,10)
    m=((d>5.5)&inner&(dl>-30)).astype(np.float32)
    core=np.clip(box(m,6)*8.0,0,1)               # dilated spot
    m=np.clip(box(core,2)*1.5,0,1)               # feathered blend mask
    core=np.kron(core,np.ones((2,2),np.float32))[:H,:W]
    m=np.kron(m,np.ones((2,2),np.float32))[:H,:W]
    # keep the chin pimple for the 'before' shot (first 2 s), then fade it out over 0.5 s
    w=min(1.0,max(0.0,(n-60)/15.0))
    for arr in (core,m):
        arr[1150:1400,360:620]*=w
    keep=1-core                                   # fill spot with surrounding skin only (spot pixels excluded)
    num=box(f*keep[...,None],16); den=np.maximum(box(keep,16),1e-3)
    sm=num/den[...,None]
    out=f*(1-m[...,None])+sm*m[...,None]
    return np.clip(out,0,255).astype(np.uint8), m

if __name__=='__main__':
    src,dst=sys.argv[1],sys.argv[2]
    tests=[float(x) for x in sys.argv[3:]]
    if tests:
        from PIL import Image
        for t in tests:
            raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',src,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
            fr=np.frombuffer(raw,np.uint8).reshape(H,W,3); o,m=process(fr, int(t*30))
            box_=(0,500,700,1300)
            a=Image.fromarray(fr).crop(box_); b=Image.fromarray(o).crop(box_)
            mm=Image.fromarray((m*255).astype(np.uint8)).convert('RGB').crop(box_)
            w=Image.new('RGB',(2100,800)); w.paste(a,(0,0)); w.paste(b,(700,0)); w.paste(mm,(1400,0)); w.save(f'{dst}_{t}.png')
        sys.exit()
    rd=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    wr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','18','-g','15','-pix_fmt','yuv420p','-an','-movflags','+faststart',dst],stdin=subprocess.PIPE)
    n=0
    while True:
        b=rd.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        o,_=process(np.frombuffer(b,np.uint8).reshape(H,W,3), n); wr.stdin.write(o.tobytes()); n+=1
    wr.stdin.close(); wr.wait(); print('frames',n)
