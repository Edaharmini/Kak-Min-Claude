#!/usr/bin/env python3
"""Original royalty-free bed (synthesised here, no third-party samples or licences). 104 BPM, C-G-Am-F."""
import numpy as np, wave, sys
sr=44100; bpm=104; beat=60/bpm; dur=19.5
n=int(sr*dur); L=np.zeros(n); R=np.zeros(n)
def hz(m): return 440*2**((m-69)/12)
def add(sig,t0,pan=0.0,g=1.0):
    i=int(t0*sr); j=min(n,i+len(sig))
    if i>=n: return
    s=sig[:j-i]*g
    L[i:j]+=s*(1-max(0,pan)); R[i:j]+=s*(1+min(0,pan))
def tone(f,d,harm=(1,.35,.12),att=.005,dec=6.0):
    t=np.arange(int(sr*d))/sr
    s=sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(harm))
    return s*np.minimum(1,t/att)*np.exp(-dec*t)
def pad(f,d):
    t=np.arange(int(sr*d))/sr
    s=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.005*t)
    return s*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5)
chords=[(60,[60,64,67]),(55,[55,59,62]),(57,[57,60,64]),(53,[53,57,60])]
bars=int(dur/(4*beat))+1
for b in range(bars):
    root,tri=chords[b%4]; t0=b*4*beat
    for m in tri: add(pad(hz(m),4*beat),t0,g=.045)
    add(tone(hz(root-24),beat*1.8,(1,.2),dec=3),t0,g=.5)
    add(tone(hz(root-24),beat*1.5,(1,.2),dec=3),t0+2*beat,g=.4)
    arp=[tri[0]+12,tri[1]+12,tri[2]+12,tri[1]+12,tri[2]+12,tri[1]+12,tri[0]+12+0,tri[1]+12]
    for k,m in enumerate(arp):
        add(tone(hz(m),.6),t0+k*beat/2,pan=(-.3 if k%2 else .3),g=.16)
    for k in range(4):
        tk=np.arange(int(sr*.18))/sr
        kick=np.sin(2*np.pi*(50+90*np.exp(-30*tk))*tk)*np.exp(-14*tk)
        if k in (0,2): add(kick,t0+k*beat,g=.45)
        hat=np.random.RandomState(b*4+k).randn(int(sr*.05))*np.exp(-90*np.arange(int(sr*.05))/sr)
        add(hat,t0+k*beat+beat/2,g=.05)
        if k in (1,3):
            sn=np.random.RandomState(100+b*4+k).randn(int(sr*.15))*np.exp(-25*np.arange(int(sr*.15))/sr)
            add(sn,t0+k*beat,g=.09)
t=np.arange(n)/sr
env=np.minimum(1,t/.4)*np.minimum(1,(dur-t)/1.5)
L*=env; R*=env
m=max(abs(L).max(),abs(R).max()); L/=m; R/=m
out=(np.stack([L,R],1)*0.7*32767).astype('<i2')
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(out.tobytes()); w.close()
