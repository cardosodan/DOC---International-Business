# junta a espuma do navio (por baixo) com o render (por cima)
import numpy as np,sys,math
from PIL import Image
sys.path.insert(0,'.');from agua import spec,srgb
Image.MAX_IMAGE_PIXELS=None
nav=np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype('f4')/255;h,w=nav.shape[:2];ppm=w/405;rng=np.random.default_rng(4)
X=(np.arange(w)/ppm-137.5)[None].repeat(h,0);Y=((h/2-np.arange(h))/ppm)[:,None].repeat(w,1)
def n(lo,hi,b,sx=1):
    ww=int(w/sx)+2;a=spec(h,ww,max(lo*ppm,2.2),hi*ppm,rng,b);return np.asarray(Image.fromarray(a).resize((w,h),Image.BICUBIC))
f1=n(.5,9,1.25);f2=n(1.2,30,1.7,3.2);f3=n(3,40,1.8,2)
yy=Y+f3*1.3*np.clip(-X/40,0,2)
# esteira
d=np.clip(-X,0,None);larg=13.5+d*.075;env=np.exp(-(np.abs(yy)/larg)**5)*(X<3);fad=np.clip(1-d/134,0,1)**1.25
miolo=np.clip(.75-d/70,0,1);bordas=np.exp(-((np.abs(yy)-larg*.8)/(2.4+d*.03))**2)
dens=env*(miolo+.42*bordas+.16)
A=np.clip(dens*1.25+(f1*.30+f2*.34)*(env**.5)-.24,0,1)*fad
A=np.maximum(A,env*fad*.16)
# V de ondas e bigode da proa
bw=237;dx=np.clip(bw-X,0,None)
for k,(ang,amp,wd) in enumerate(((.155,.42,1.6),(.125,.2,2.2),(.19,.17,2.8))):
    c=np.where(dx<70,17.2*np.clip(dx/70,0,1)**.62,17.2)+np.clip(dx-14,0,None)*ang*.62;e=np.abs(Y)-c-k*1.5
    q=np.exp(-(e/(wd+dx*.012))**2)*np.clip(dx/8,0,1)*np.clip(1-dx/330,0,1)**1.5*amp*np.clip(.75+.5*f2+.25*f1,0,1.5)
    A=np.maximum(A,np.clip(q,0,1)*(X>-137)*np.clip((X+137)/50,0,1))
hb=np.where(X>150,16.8*np.clip((240-X)/88,0,1)**.66,16.8);e=np.abs(Y)-hb
b=np.exp(-(np.clip(e,0,None)/(1.5+np.clip(dx,0,90)*.035))**1.5)*(dx>0)*np.clip(1.15-dx/170,.15,1)*(X>0);A=np.maximum(A,np.clip(b*(.8+.45*f1),0,1)*1.0)
A=np.clip(A*1.12,0,1)*.95;br=np.clip(.86+.07*f1,.6,1)
foam=np.stack([br*.97,br*.985,br],-1)
a=nav[...,3:];ao=a+A[...,None]*(1-a);rgb=(nav[...,:3]*a+foam*A[...,None]*(1-a))/np.maximum(ao,1e-5)
im=Image.fromarray((np.clip(np.concatenate([rgb,ao],-1),0,1)*255).round().astype('u1'));im.save(sys.argv[2]+'.png');im.save(sys.argv[2]+'.webp',quality=82,method=6,alpha_quality=85)
