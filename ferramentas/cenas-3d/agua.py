import numpy as np,sys
from scipy.ndimage import map_coordinates,gaussian_filter,gaussian_filter1d,zoom
from PIL import Image
def spec(h,w,lo,hi,rng,beta=1.6,ang=None,spread=.6):
    """ruido com ondas entre lo e hi pixels de comprimento"""
    f=np.fft.rfft2(rng.standard_normal((h,w)).astype('f4'));ky=np.fft.fftfreq(h)[:,None];kx=np.fft.rfftfreq(w)[None];k=np.hypot(kx,ky)+1e-9
    a=k**(-beta)*np.exp(-(1/hi/k)**4)*np.exp(-(k*lo)**4)
    if ang is not None:
        t=np.arctan2(ky,kx);d=np.angle(np.exp(2j*(t-ang)))/2;a=a*np.exp(-(d/spread)**2)
    n=np.fft.irfft2(f*a,(h,w));return (n/n.std()).astype('f4')
def lin(h):
    c=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def srgb(x):x=np.clip(x,0,1);return np.where(x<=.0031308,x*12.92,1.055*x**(1/2.4)-.055)
def rios(h,w,s0,seed,turb=1.,passos=70,ppm=3.7):
    """s0(x,y): distancia com sinal ate a fronteira (negativo=Negro). Advecta por campos de vortices."""
    rng=np.random.default_rng(seed);q=2;hh,ww=h//q,w//q
    pad=160;H,W=hh+2*pad,ww+2*pad
    Y,X=np.mgrid[0:H,0:W].astype('f4')
    def deforma(a,u,v,k):return map_coordinates(a,[Y+v*k,X+u*k],order=1,mode='wrap')
    A,B=spec(H,W,120,420,rng,2.2),spec(H,W,120,420,rng,2.2)
    C1,C2=spec(H,W,50,200,rng,2.),spec(H,W,50,200,rng,2.)
    C1,C2=deforma(C1,A,B,34),deforma(C2,B,A,34)
    e=deforma(spec(H,W,14,90,rng,1.9),C1,C2,16);f=deforma(spec(H,W,5,60,rng,1.7),C1+A,C2-B,22)
    d=s0((X-pad)*q,(Y-pad)*q)+turb*(66*A+40*C1+20*e+9*f);d=d[pad:pad+hh,pad:pad+ww]
    wi=deforma(spec(H,W,6,120,rng,1.75),C1+A,C2+B,30)[pad:pad+hh,pad:pad+ww]
    up=lambda a:zoom(a,(h/hh,w/ww),order=1)[:h,:w]
    d,wi=up(d),up(wi)
    # borda viva + nuvens de sedimento avancando sobre a agua escura
    m=1/(1+np.exp(-np.clip(d,-300,300)/11))
    plu=np.clip(.55+.40*wi+d/85*turb**-1,0,1)*np.clip(1+d/135,0,1);m=np.maximum(m,plu*.62*(d<30))
    esc=np.clip(.35+.42*wi-d/95,0,1)*np.clip(1-d/130,0,1);m=m*(1-esc*.42*(d>-30))
    # filetes: a mistura real nao e lisa
    veio=spec(h,w,8,150,rng,1.8,);m=np.clip(gaussian_filter(m,1.3)+veio*.05*np.exp(-(d/110)**2),0,1)
    g=np.linalg.norm(np.gradient(gaussian_filter(m,1.2)),axis=0)
    N0,N1=lin('06142f'),lin('0d254c');S0,S1=lin('957748'),lin('b0915c')
    a=spec(h,w,20,420,rng,1.9);b=spec(h,w,14,300,rng,1.8)
    neg=N0+(N1-N0)*np.clip(.42+.22*a+.5*np.exp(-(d/120)**2)*(d<0),0,1.2)[...,None]
    sol=S0+(S1-S0)*np.clip(.5+.13*b,0,1.2)[...,None]
    c=neg*(1-m[...,None])+sol*m[...,None]
    mid=lin('5d5447');k=(4*m*(1-m))[...,None]*.35;c=c*(1-k)+mid*k
    # ondulacao: inclinacao -> reflexo do ceu e do sol
    z=spec(h,w,2.2,16,rng,1.0,ang=.5,spread=1.1)*(.20+.10*m)+spec(h,w,5,46,rng,1.5,ang=.8,spread=.9)*.62+spec(h,w,20,120,rng,1.8,ang=.35,spread=.8)*(1.35-.75*m)
    calm=np.clip(1+.35*spec(h,w,90,600,rng,2),.35,1.8);sy,sx=np.gradient(z);sx*=calm;sy*=calm
    s=(sx*.55+sy*.85)
    c=c*(1+(.34-.02*m[...,None])*np.clip(-s,-1.4,1.4)[...,None])
    sky=lin('9fc0ea');fr=np.clip(.018+.03*np.clip(-s+.1,0,2)**1.5,0,.3)[...,None]*(1+1.1*m[...,None]);c=c*(1-fr)+sky*fr
    gl=np.clip((-s-.62)*1.5,0,1)**2;gl=gl*(rng.random((h,w))**1.5)*calm;c=c+gl[...,None]*np.array([1,.96,.88])*(.20+.22*m[...,None])
    esp=np.clip((g*26-.55),0,1)*np.clip(spec(h,w,2.5,30,rng,1.1)*.5+.1,0,1);c=c*(1-esp[...,None]*.12)+esp[...,None]*.12*np.array([.85,.82,.74])
    return c,rng
def grava(c,p,rng,q=80):
    im=srgb(c)+rng.normal(0,.006,c.shape);im=Image.fromarray((np.clip(im,0,1)*255).round().astype('u1'));im.save(p+'.png');im.save(p+'.webp',quality=q,method=6)
if __name__=='__main__':
    k=sys.argv[1]
    if k=='d':c,r=rios(1350,2400,lambda x,y:(x-(1400+(675-y)*.32)),5)
    if k=='m':c,r=rios(1700,1020,lambda x,y:(y-(1300-(x-510)*.16)),8,turb=.85)
    if k=='f':c,r=rios(420,2640,lambda x,y:(y-215)*1.2,3,turb=.62,passos=60)
    grava(c,'agua-'+k,r,78)
