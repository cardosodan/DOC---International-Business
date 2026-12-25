import sys,numpy as np;sys.path.insert(0,'.');from agua import *
k=sys.argv[1];h,w=330,2640;rng=np.random.default_rng(21)
Y,X=np.mgrid[0:h,0:w].astype('f4')
if k=='rio':c,rng=rios(h,w,lambda x,y:x*0-3000,14);grava(c,'pista-mar',rng,76)
if k=='ceu':
    # terra distante, bruma e topo de nuvens
    a=spec(h,w,60,900,rng,2.);sea=lin('1d4f8c')+(lin('3f7fc0')-lin('1d4f8c'))*np.clip(.5+.22*a,0,1)[...,None]
    A,B=spec(h,w,60,300,rng,2.1),spec(h,w,60,300,rng,2.1)
    n=spec(h,w,16,560,rng,2.3);n=map_coordinates(n,[Y+A*20,X+B*20],order=1,mode='wrap')
    fi=spec(h,w,3,70,rng,1.7);fi=map_coordinates(fi,[Y+A*20,X+B*20],order=1,mode='wrap')
    dens=n*.62+fi*.20-.30-.25*np.clip(X/w-.5,0,.5)
    al=np.clip(dens*.85,0,1);al=al*al*(3-2*al);al=1-np.exp(-al*2.6)
    esp=gaussian_filter(np.clip(dens,0,3),5)+.35*gaussian_filter(np.clip(dens,0,3),2);gy,gx=np.gradient(esp)
    luz=np.clip(.80+(gx*.5+gy*.9)*3.2+.10*np.clip(dens,0,1.5),.55,1.0)
    col=luz[...,None]**1.4*np.array([.93,.95,.98])*.92+(1-luz)[...,None]*np.array([.02,.10,.24])
    from scipy.ndimage import shift;som=shift(gaussian_filter(al,9),(30,12),order=1,mode='nearest');c=sea*(1-.38*som[...,None]);c=c*(1-al[...,None])+col*al[...,None]
    c=c*.95+lin('6f9fd4')*.05;grava(c,'pista-ar',rng,82)
if k=='asfalto':
    P=42.;y=(h/2-Y)/P;x=X/P
    g=spec(h,w,2.0,5,rng,.3);med=spec(h,w,10,120,rng,1.6);lon=np.asarray(Image.fromarray(spec(h,w//12+2,3,60,rng,1.4)).resize((w,h),Image.BICUBIC))
    v=.088+.012*g+.010*med+.006*lon
    for yc in(-3.6,0,3.6):
        for t in(-.95,.95):v-=.017*np.exp(-((y-yc-t)/.34)**2)*(1+.25*med)
        v-=.010*np.exp(-((y-yc)/.2)**2)*np.clip(.7+.5*lon,0,2)
    v=np.clip(v,.018,1);c=v[...,None]*np.array([.97,1.0,1.06])
    tr=np.clip(1-np.abs(np.cumsum(rng.normal(0,.55,w)).astype('f4')*0+gaussian_filter1d(np.cumsum(rng.normal(0,.9,w)),4)[None]/P*.9+1.15-y)*P/1.5,0,1)*.4;c*=(1-tr[...,None])
    ga=np.clip(1.05+.35*g*.8+.5*med*.5,0,1)
    for yy in(-1.8,1.8):
        m=np.clip((.075-np.abs(y-yy))*P*1.1+.5,0,1)*np.clip((2-np.abs((x+1.2)%8-4))*P+.5,0,1)*ga*.82;c=c*(1-m[...,None])+m[...,None]*np.array([.72,.72,.69])
    grava(c,'pista-estrada',rng,74)
