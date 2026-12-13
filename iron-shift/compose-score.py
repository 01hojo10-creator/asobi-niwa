"""Original 16-bar industrial synth loop for IRON SHIFT; no samples."""
import sys, wave
import numpy as np
sr=32000
beat=.625
length=int(64*beat*sr)
mix=np.zeros((length,2))
rng=np.random.default_rng(731)
def timeline(d): return np.arange(round(d*sr))/sr
def out(b, signal, gain, pan=0):
    start=round(b*beat*sr)
    idx=(start+np.arange(len(signal)))%length
    mix[idx,0]+=signal*gain*np.sqrt((1-pan)/2)
    mix[idx,1]+=signal*gain*np.sqrt((1+pan)/2)
def hz(n): return 440*2**((n-69)/12)
def osc(n,t): return np.sin(2*np.pi*hz(n)*t)
def env(t,a,r):
    return np.minimum(1,t/a)*np.minimum(1,(t[-1]-t)/r)
def note(b,n,d,gain,pan,voice):
    t=timeline(d)
    if voice=="pad":
        w=(osc(n,t)+.28*osc(n+12,t)+.20*np.sin(2*np.pi*hz(n+0.048)*t))*(.88+.12*np.sin(2*np.pi*.47*t))
        e=env(t,.9,1.2)
    elif voice=="bass":
        w=osc(n,t)+.31*osc(n+12,t)+.12*osc(n+19,t)
        e=env(t,.017,.09)*np.exp(-2.2*t)
    else:
        a=2*np.pi*hz(n)*t
        w=np.sin(a+.90*np.exp(-8*t)*np.sin(a*2.004))+.16*np.sin(a*3)
        e=env(t,.009,.09)*np.exp(-4.1*t)
    out(b,w*e,gain,pan)
chords=[(38,[50,53,57,64]),(34,[50,53,58,60]),(41,[48,53,57,62]),(36,[48,52,55,62])]
arp=[[62,69,65,76],[62,65,70,72],[65,72,69,74],[64,67,74,72]]
for bar in range(16):
    i=(bar//2)%4
    root,voices=chords[i]
    for j,n in enumerate(voices):
        note(bar*4-.28+j*.09,n,3.0,.041,(-.58,-.24,.30,.61)[j],"pad")
    for j,k in enumerate([0, .75, 1.5, 2.5, 3.25]):
        note(bar*4+k,root+(12 if j==3 and bar%2 else 0),.42,.14 if j==0 else .089,0,"bass")
    for j,k in enumerate([.5, 1.75, 2.25, 3.5]):
        n=arp[i][(j+bar%2)%4]
        note(bar*4+k,n,.69,.064,(-.36 if j%2 else .33),"pluck")
        note(bar*4+k+.75,n,.71,.023,(.46 if j%2 else -.42),"pluck")
    for k in ([0,2.5] if bar%2==0 else [0,2,3.25]):
        t=timeline(.32)
        out(bar*4+k,np.sin(2*np.pi*(43*t+2.0*(1-np.exp(-27*t))))*env(t,.004,.025)*np.exp(-13*t),.22)
    for j,k in enumerate([.5,1,1.5,2.5,3.5]):
        t=timeline(.092 if j!=3 else .16)
        noise=rng.normal(0,1,len(t))
        hat=np.diff(noise,prepend=0)*.28+.1*np.sin(2*np.pi*4300*t)
        out(bar*4+k,hat*np.exp(-35*t)*env(t,.006,.025),.046,(-.30 if j%2 else .30))
    for k in [1,3]:
        t=timeline(.23)
        clang=(np.sin(2*np.pi*291*t)+.39*np.sin(2*np.pi*466*t)+.3*rng.normal(0,1,len(t)))*np.exp(-24*t)
        out(bar*4+k,clang*env(t,.004,.018),.060,.13)
mix=np.tanh(mix*1.65)
with wave.open(sys.argv[1], "wb") as w:
    w.setparams((2,2,sr,0,"NONE","not compressed"))
    w.writeframes(np.int16(mix*32767).tobytes())
