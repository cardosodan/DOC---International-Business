from PIL import Image;import numpy as np;from scipy.ndimage import gaussian_filter
R='../../images/real/'
def sv(im,n,w,q=80):
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS);im.save(R+n+'.webp',quality=q,method=6,alpha_quality=88);print(n,im.size)
o=Image.open
sv(o('navio.png'),'navio',2400,78);sv(o('navio.png'),'navio-celular',1500,76)
t=np.asarray(o('v-caminhao.png').convert('RGBA')).astype('f4')/255;h,w=t.shape[:2]
L=o('logo.png').convert('RGBA');H=118;L=L.resize((round(L.width*H/L.height),H),Image.LANCZOS);a=np.asarray(L).astype('f4')[...,3]/255
x0=556-L.width//2;y0=round(h/2-.55*w/22.4-H/2);reg=t[y0:y0+H,x0:x0+L.width,:3];lum=reg.mean(-1);rel=np.clip(lum/gaussian_filter(lum,14),.7,1.3)[...,None]
rng=np.random.default_rng(1);gasto=np.clip(.93+.05*gaussian_filter(rng.standard_normal(a.shape),1.2)*4,.7,1)
k=(a*gasto*.94)[...,None];t[y0:y0+H,x0:x0+L.width,:3]=reg*(1-k)+np.clip(np.array([.90,.91,.92])*rel,0,1)*k
sv(Image.fromarray((t*255).round().astype('u1')),'caminhao',1400,82)
sv(o('v-aviao.png'),'aviao',760,84);sv(o('v-trem.png'),'trem',2300,80)
sv(o('agua-d.png'),'aguas',2400,76);sv(o('agua-m.png'),'aguas-celular',1020,74);sv(o('agua-f.png'),'aguas-faixa',2400,74)
for a,b in(('pista-ar.png','pista-ar'),('pista-mar.png','pista-mar'),('pista-estrada.png','pista-estrada'),('v-trilho.png','pista-trilho')):sv(o(a).convert('RGB'),b,2640,70)
