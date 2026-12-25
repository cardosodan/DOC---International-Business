import sys,os,math;sys.path.insert(0,os.path.dirname(__file__));from lib import *
q,px,sm,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];reset()
pi=math.pi
def cont(cx,cy,z,L,col,sc=1,dirt=.45):
    m=mat('c'+col,col,.5,dirt=dirt,scale=1.1,dirtcol='#4b3a2c');w,h=1.22,2.59
    # teto corrugado de verdade
    n=int(L/.28)*6;V=[];F=[]
    for i in range(n+1):
        x=-L/2+.12+(L-.24)*i/n;t=(i/6)%1;zz=h-.035+.03*(1 if .12<t<.5 else 0 if .62<t or t<0 else .5)
        V+=[(cx+x,cy-w+.09,z+zz),(cx+x,cy+w-.09,z+zz)]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)];obj('teto',V,F,m)
    box(cx-L/2,cy-w,z,cx+L/2,cy+w,z+h-.06,m,.03)
    for s in(-1,1):box(cx-L/2,cy+s*w-.06-(s>0)*.04,z+h-.12,cx+L/2,cy+s*w+.06-(s>0)*.02,z+h,m,.02);box(cx+s*(L/2-.08)-.08,cy-w,z+h-.14,cx+s*(L/2-.08)+.08,cy+w,z+h,m,.02)
    g=mat('gz','#8a8f94',.5,.4,dirt=.3,scale=2)
    for a in(-1,1):
        for b in(-1,1):box(cx+a*(L/2-.09)-.09,cy+b*(w-.08)-.08,z+h-.16,cx+a*(L/2-.09)+.09,cy+b*(w-.08)+.08,z+h+.015,g,.015)
    # ondulacao lateral
    for i in range(int(L/.28)):
        x=cx-L/2+.2+i*.28
        if x<cx+L/2-.2:
            for s in(-1,1):box(x,cy+s*(w+.0)-.02,z+.15,x+.12,cy+s*(w+.0)+.02,z+h-.15,m,0)
bor=mat('bor','#111315',.85,dirt=.35,scale=4,dirtcol='#4a443c');ch=mat('chassi','#23262a',.6,dirt=.45,scale=2);cz=mat('cz','#8d949b',.4,.6,dirt=.3,scale=2);vid=mat('vid','#0a1119',.05,dirt=0,coat=1);br=mat('br','#dfe2e3',.28,dirt=.12,scale=1.5,coat=.6,dirtcol='#9b8c78');az=mat('az','#164f97',.3,dirt=.12,coat=.6,scale=1);do=mat('do','#b98f42',.35,dirt=.1,coat=.4);am=mat('am','#d08a20',.3,dirt=0)
def roda(x,y,r=.52,w=.32):
    cyl(x,y-w/2,r,r,w,bor,axis='y',seg=40,bevel=.04);cyl(x,y-w/2-.01,r,r*.55,w+.02,cz,axis='y')
if q=='caminhao':
    # semirreboque porta-conteiner
    for y in(-.45,.45):box(.3,y-.08,.95,12.7,y+.08,1.3,ch,.02)
    for x in(.35,3,6,9,12.3):box(x,-1.2,1.1,x+.25,1.2,1.32,ch,.02)
    for x in(1.7,3.0,4.3):
        for y in(-1.05,1.05):roda(x,y);
        for s in(-1,1):box(x-.6,s*1.2-.12,1.08,x+.6,s*1.2+.12,1.12,ch,.02)
    box(.05,-1.2,.5,.2,1.2,1.1,ch,.03)
    cont(6.35,0,1.34,12.19,'#174275',dirt=.4)
    # cavalo mecanico
    for y in(-.42,.42):box(9.2,y-.1,.75,17.6,y+.1,1.05,ch,.02)
    for x in(10.6,12.0):
        for y in(-1.02,1.02):roda(x,y,w=.5)
    for y in(-1.1,1.1):roda(16.6,y,w=.34)
    box(12.75,-1.2,.6,14.4,-.75,1.2,cz,.12);box(12.75,.75,.6,14.4,1.2,1.2,cz,.12);cyl(12.9,.98,.95,.33,1.3,cz,axis='x')
    box(12.8,-.7,1.0,14.6,.7,1.08,ch,.01)
    for i in range(9):box(12.85+i*.2,-.68,1.08,12.93+i*.2,.68,1.11,cz,0)
    for y in(-.95,.95):cyl(14.62,y,1.2,.09,2.7,cz)
    # cabine por secoes (x, meia largura, altura)
    def sec(x,w,z0,z1,r=.22,n=5):
        P=[(-w,z0),(w,z0)];A=[]
        for k in range(n+1):a=pi/2*k/n;A.append((w-r+r*math.cos(a),z1-r+r*math.sin(a)))
        for k in range(n+1):a=pi/2+pi/2*k/n;A.append((-w+r+r*math.cos(a),z1-r+r*math.sin(a)))
        return [(x,y,z) for y,z in P+A]
    loft([sec(14.75,1.17,.9,3.62),sec(15,1.24,.75,3.72),sec(16.4,1.25,.7,3.72),sec(16.85,1.25,.7,3.58,.3)],br)
    loft([sec(16.85,1.25,.7,3.58,.3),sec(17.2,1.22,.7,2.95,.28),sec(17.42,1.18,.65,2.05,.25),sec(17.6,1.1,.6,1.75,.2)],br)
    v=[(16.93,-1.12,3.46),(16.93,1.12,3.46),(17.40,1.08,2.16),(17.40,-1.08,2.16)];obj('pb',[(x+.05,y,z+.04) for x,y,z in v],[(0,3,2,1)],vid)
    # defletor de teto
    loft([[(x,-w,3.6),(x,w,3.6),(x,w*.92,z),(x,-w*.92,z)] for x,w,z in((14.72,1.14,4.05),(15.2,1.12,4.0),(15.9,1.0,3.88),(16.45,.86,3.66))],br,smooth=False).modifiers.new('b','BEVEL').width=.07
    box(15.05,-.33,3.95,15.6,.33,4.06,ch,.05);box(16.62,-.95,3.62,16.95,.95,3.68,vid,.02)
    for y in(-.8,-.4,0,.4,.8):box(16.4,y-.07,3.71,16.52,y+.07,3.78,am,.03)
    for s in(-1,1):
        box(16.95,s*1.28-.02,2.5,17.03,s*1.55+.02,2.56,ch,.01) if s>0 else box(16.95,-1.57,2.5,17.03,-1.26,2.56,ch,.01)
        y=s*1.5;box(16.88,y-.13,2.0,17.08,y+.13,2.95,ch,.05);box(16.0,s*1.255-.01,.9,16.6,s*1.255+.01,2.9,do,0)
        box(17.45,s*.85-.22,.95,17.66,s*.85+.22,1.2,vid,.04)
    box(17.5,-1.15,.45,17.78,1.15,.85,br,.08);box(15.05,-1.0,4.055,15.0,1.0,4.06,do,0)
    box(14.78,-1.155,3.725,15.02,1.155,3.735,do,0)
    light(elev=57,s=3.3,sky=.62);catcher();camera(8.9,-.55,22.4,6.8,px,height=34,focus=(9,0));render(out,sm)
if q=='trem':
    def truque(x):
        for dx in(-.9,.9):
            for y in(-.8,.8):cyl(x+dx,y-.07,.46,.46,.14,cz,axis='y')
        for y in(-1.05,1.05):box(x-1.5,y-.12,.4,x+1.5,y+.12,.8,ch,.05)
    x=.6
    cargas=[[('#a98748',6.06),('#24528c',6.06)],[('#c9cdcb',12.19)],[('#1b3868',6.06),('#8d2f25',6.06)]]
    for w in cargas:
        box(x,-1.3,.85,x+13.6,1.3,1.12,ch,.04);truque(x+2.2);truque(x+11.4)
        for e in(x+.1,x+13.3):box(e,-1.35,1.1,e+.2,1.35,1.3,am,.02)
        cy=x+.7
        for c,l in w:cont(cy+l/2,0,1.14,l,c);cy+=l+.08
        box(x+13.5,-.13,.75,x+14.7,.13,1.0,ch,.05);x+=14.6
    # locomotiva
    L0=x;x1=x+19.2
    box(x,-1.45,1.15,x1,1.45,1.5,ch,.05);truque(x+3.2);truque(x+15.8);box(x+6,-1.2,.35,x+13,1.2,1.15,ch,.15)
    def cas(x0,x1,w,z,m,r=.28):
        def s(x):
            A=[(-w,1.5),(w,1.5)]
            for k in range(6):a=pi/2*k/5;A.append((w-r+r*math.cos(a),z-r+r*math.sin(a)))
            for k in range(6):a=pi/2+pi/2*k/5;A.append((-w+r+r*math.cos(a),z-r+r*math.sin(a)))
            return [(x,y,zz) for y,zz in A]
        return loft([s(x0),s(x1)],m,smooth=False)
    cas(x+.5,x+13.4,.98,4.05,az);cas(x+13.4,x+16.6,1.4,4.35,az,.35)
    loft([[(xx,-w,1.5),(xx,w,1.5),(xx,w,z),(xx,-w,z)] for xx,w,z in((x+16.6,1.3,2.95),(x+18.1,1.1,2.8),(x+18.6,.85,2.4))],az,smooth=False).modifiers.new('b','BEVEL').width=.1
    box(x+.5,-.99,3.55,x+13.4,.99,3.62,do,0);box(x+.55,-.12,4.05,x+13.3,.12,4.075,do,.01);box(x+13.45,-.9,4.35,x+13.8,.9,4.365,do,.01)
    obj('pb',[(x+16.62,-1.15,4.05),(x+16.62,1.15,4.05),(x+16.85,1.15,3.05),(x+16.85,-1.15,3.05)],[(0,3,2,1)],vid)
    for s in(-1,1):box(x+14,s*1.4-.02,3.1,x+16,s*1.4+.02,3.9,vid,0)
    for i,xx in enumerate((x+1.9,x+3.7)):
        cyl(xx,0,4.0,.78,.16,ch,seg=40);cyl(xx,0,4.12,.68,.05,bor,seg=40)
        for k in range(8):
            a=2*pi*k/8;b=box(xx-.05,-.02,4.15,xx+.05,.66,4.19,cz,0);b.data.transform(__import__('mathutils').Matrix.Translation((xx,0,0))@__import__('mathutils').Matrix.Rotation(a,4,'Z')@__import__('mathutils').Matrix.Translation((-xx,0,0)))
        cyl(xx,0,4.17,.14,.06,cz)
        for r in(.3,.5):
            pass
    box(x+5.4,-.55,4.0,x+6.9,.55,4.3,ch,.08)
    for i in range(7):box(x+5.5+i*.2,-.5,4.3,x+5.58+i*.2,.5,4.33,cz,0)
    box(x+7.6,-.35,4.0,x+8.7,.35,4.42,ch,.06);box(x+7.75,-.2,4.42,x+8.55,.2,4.45,bor,0)
    box(x+9.6,-.7,4.0,x+12.8,.7,4.14,az,.05)
    for i in range(4):box(x+9.7+i*.8,-.62,4.14,x+10.35+i*.8,.62,4.17,ch,.01)
    box(x+14.3,-.55,4.33,x+15.6,.55,4.55,br,.08);cyl(x+16.1,-.75,4.33,.12,.3,am);
    for y in(-1.38,1.38):
        for i in range(12):cyl(x+.7+i*1.1,y,1.5,.025,1,br,seg=8)
        box(x+.7,y-.025,2.48,x+12.8,y+.025,2.53,br,0)
    box(x+18.6,-1.4,.6,x+19.3,1.4,1.5,do,.06);box(x+19.25,-.13,.75,x+20,.13,1.0,ch,.05)
    T=x1+1;light(elev=57,s=3.3,sky=.62);catcher();camera(T/2,-.6,T+4,8,px,height=75,focus=(T/2,0));render(out,sm)
if q=='trilho':
    W,H=104,13
    g=mat('brita','#7d776f',.95,dirt=.75,scale=1.6,dirtcol='#4a443d',bump=9)
    n=900;m=112;V=[];F=[]
    import numpy as np;rng=np.random.default_rng(2)
    for j in range(m+1):
        y=-8+16*j/m;b=max(0,min(1,(3.1-abs(y))/1.1))
        for i in range(n+1):
            V.append((-56+112*i/n,y+rng.uniform(-.03,.03),.42*b*b*(3-2*b)+rng.normal(0,.035)))
    F=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)]
    # mistura brita -> capim pela distancia ao eixo
    nt=g.node_tree;N=nt.nodes;l=nt.links;p=N['Principled BSDF'];old=p.inputs['Base Color'].links[0].from_socket
    ge=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');l.new(ge.outputs['Position'],sp.inputs[0]);ab=N.new('ShaderNodeMath');ab.operation='ABSOLUTE';l.new(sp.outputs[1],ab.inputs[0])
    nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.9;nz.inputs['Detail'].default_value=10;l.new(ge.outputs['Position'],nz.inputs['Vector']);ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=3.2;l.new(nz.outputs[0],ad.inputs[0]);l.new(ab.outputs[0],ad.inputs[2])
    rp=N.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.52;rp.color_ramp.elements[1].position=.62;dv=N.new('ShaderNodeMath');dv.operation='DIVIDE';dv.inputs[1].default_value=8;l.new(ad.outputs[0],dv.inputs[0]);l.new(dv.outputs[0],rp.inputs[0])
    n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.1;n2.inputs['Detail'].default_value=15;n2.inputs['Roughness'].default_value=.86;l.new(ge.outputs['Position'],n2.inputs['Vector']);r2=N.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].position=.36;r2.color_ramp.elements[1].position=.68;r2.color_ramp.elements[0].color=lin('#2f3a22');r2.color_ramp.elements[1].color=lin('#7a7a4c');l.new(n2.outputs[0],r2.inputs[0])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';l.new(rp.outputs[0],mx.inputs[0]);l.new(old,mx.inputs[6]);l.new(r2.outputs[0],mx.inputs[7]);l.new(mx.outputs[2],p.inputs['Base Color'])
    obj('leito',V,F,g)
    dor=mat('dor','#a39d92',.85,dirt=.6,scale=1.5,dirtcol='#5b4a3a');fer=mat('fer','#6b4a35',.6,.5,dirt=.4);lus=mat('lus','#c9ced4',.18,1,dirt=0)
    for i in range(176):
        x=-53+i*.605;box(x-.13,-1.35+R.uniform(-.02,.02),.3,x+.13,1.35,.55,dor,.03)
        for y in(-.8,.8):
            for s in(-1,1):box(x-.07,y+s*.11-.05,.55,x+.07,y+s*.11+.05,.6,fer,0)
    for y in(-.8,.8):box(-56,y-.07,.5,56,y+.07,.6,fer,.01);box(-56,y-.035,.6,56,y+.035,.7,lus,.01)
    light(elev=57,s=3.3,sky=.62);camera(0,0,W,H,px);render(out,sm,transp=False)
if q=='aviao':
    bca=mat('bca','#e6e9ec',.25,dirt=.06,scale=.25,coat=.7,dirtcol='#b9bfc6');cinza=mat('cinza','#b4bcc6',.32,dirt=.12,scale=.3,coat=.4,dirtcol='#8b939c');al=mat('al','#c7ccd2',.22,.9,dirt=0);es=mat('es','#3a424c',.5,dirt=.1);lin_=mat('ln','#8d96a1',.5,dirt=0)
    prof=[(-33,.35,.9),(-31,.75,.7),(-27,1.35,.45),(-22,2.05,.2),(-16,2.75,.05),(-10,3.1,0),(18,3.1,0),(23,3.05,0),(26.5,2.8,-.05),(29.3,2.35,-.2),(31.4,1.75,-.4),(32.9,1.1,-.6),(33.8,.55,-.72),(34.15,.12,-.78)]
    loft([[(x,r*math.cos(2*pi*i/48),zc+r*math.sin(2*pi*i/48)) for i in range(48)] for x,r,zc in prof],bca,name='fus')
    def aero(c,t,n=11):
        P=[]
        for k in range(n):s=.5*(1-math.cos(pi*k/(n-1)));P.append((s,5*t*(.2969*s**.5-.126*s-.3516*s*s+.2843*s**3-.1036*s**4)))
        return [(x*c,z*c) for x,z in P]+[(x*c,-z*c*.7) for x,z in P[-2:0:-1]]
    def asa(st,m,sg,vert=False):
        rings=[]
        for b,le,c,z,t in st:
            rings.append([(le-x,(sg*b if not vert else zz),(z+zz if not vert else b)) for x,zz in aero(c,t)])
        return loft(rings,m)
    for s in(-1,1):
        asa([(1.5,9.8,14.6,-1.5,.13),(3,8.9,13.6,-1.35,.13),(10.5,2.9,8.7,-.65,.115),(20,-3.9,5.6,.35,.105),(29.5,-10.7,2.9,1.5,.095),(31.2,-12.1,2.0,1.95,.09)],cinza,s)
        asa([(31.2,-12.1,2.0,1.95,.09),(31.75,-12.9,1.7,2.6,.09),(32.0,-13.9,1.2,3.9,.09),(32.1,-14.7,.8,4.8,.09)],az,s)
        asa([(.5,-24.2,6.6,1.1,.1),(4,-26.7,4.9,1.4,.1),(10.6,-31.3,2.3,2.0,.09)],cinza,s)
        # bordo de ataque metalico, flapes e ailerons
        def ponto(b,f):
            S=[(3,8.9,13.6,-1.35,.13),(10.5,2.9,8.7,-.65,.115),(20,-3.9,5.6,.35,.105),(29.5,-10.7,2.9,1.5,.095)]
            for A,B in zip(S,S[1:]):
                if A[0]<=b<=B[0]:
                    k=(b-A[0])/(B[0]-A[0]);le,c,z,t=[A[i]+(B[i]-A[i])*k for i in(1,2,3,4)]
                    th=5*t*(.2969*f**.5-.126*f-.3516*f*f+.2843*f**3-.1036*f**4)*c;return Vector((le-f*c,s*b,z+th+.025))
        def tira(b0,f0,b1,f1,w,m,n=14):
            V=[];
            for i in range(n+1):
                k=i/n;b=b0+(b1-b0)*k;f=f0+(f1-f0)*k;V.append(ponto(b,f));u=ponto(min(b+(.0 if b0!=b1 else w),29.5),min(f+(w/8 if b0!=b1 else 0),.995));V.append(u)
            obj('t',[tuple(v) for v in V],[(2*i,2*i+1,2*i+3,2*i+2) if s>0 else (2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],m)
        tira(3.4,.004,29.4,.006,.32,al,40)
        tira(3.4,.72,19.6,.74,.055,lin_,40);tira(20.4,.72,28.4,.72,.07,lin_,20)
        for b in(3.6,8.5,11.8,19.8,20.4,28.4):tira(b,.72,b,.985,.07,lin_,8)
        tira(5,.55,17,.52,.035,lin_,30)
        for b in(6,8,10.5,13,15,17):tira(b,.55,b,.70,.05,lin_,5)
        for b in(7.2,13.2,18.2):  # carenagens dos trilhos de flape
            p=ponto(b,.93);loft([[(p.x+1.9-d,p.y+.24*r*math.cos(2*pi*i/12),p.z-.35+.3*r*math.sin(2*pi*i/12)) for i in range(12)] for d,r in((0,.1),(.8,.9),(2,1),(3.2,.6),(4.1,.08))],cinza)
        # motores
        ex,ey,ez=7.6,s*10.2,-3.1
        loft([[(ex+x,ey+r*math.cos(2*pi*i/40),ez+r*math.sin(2*pi*i/40)) for i in range(40)] for x,r in((-4.4,1.12),(-3.6,1.38),(-1.5,1.7),(.6,1.78),(1.6,1.68))],az,cap=False)
        loft([[(ex+x,ey+r*math.cos(2*pi*i/40),ez+r*math.sin(2*pi*i/40)) for i in range(40)] for x,r in((1.6,1.69),(1.95,1.6),(2.0,1.45),(1.7,1.36))],al,cap=False)
        cyl(ex-6.2,ey,ez,.28,1.9,es,axis='x',r2=.85);cyl(ex+1,ey,ez,1.4,.1,es,axis='x')
        loft([[(ex+a,ey+dy,ez+zz) for dy,zz in((-w,1.3),(w,1.3),(w,h),(-w,h))] for a,w,h in((.9,.08,1.75),(-1,.28,2.35),(-4,.3,2.6),(-7.2,.1,2.5))],cinza)
    asa([(2.3,-19.5,9.6,0,.1),(4,-22.3,7.6,0,.1),(12.2,-30.4,3.6,0,.09)],az,1,vert=True)
    # cabine
    for s in(-1,1):
        for a0,a1,x0,x1 in((8,34,32.0,30.75),(38,60,31.6,30.35),(64,82,30.9,29.7)):
            V=[]
            import numpy as np
            PX=[a[0] for a in prof];g=lambda x:(float(np.interp(x,PX,[a[1] for a in prof])),float(np.interp(x,PX,[a[2] for a in prof])))
            K=6;V=[]
            for u in range(K+1):
                for v in range(K+1):
                    a=a0+(a1-a0)*v/K;x=x0-.18*v/K+(x1-x0)*u/K;rr,zc=g(x);th=math.radians(90-a);V.append((x,s*(rr+.05)*math.cos(th),zc+(rr+.05)*math.sin(th)))
            obj('jan',V,[(u*(K+1)+v,u*(K+1)+v+1,(u+1)*(K+1)+v+1,(u+1)*(K+1)+v) for u in range(K) for v in range(K)],vid)
            continue
            obj('jan',V,[(0,1,2,3) if s<0 else (0,3,2,1)],vid)
    for x in(-20,-8,4,14,24):
        rr=3.12 if -10<=x<=18 else (2.36 if x==-20 else 3.0)
        V=[(x+dx,rr*math.cos(pi*i/24),(.13 if x==-20 else 0)+rr*math.sin(pi*i/24)) for dx in(0,.09) for i in range(25)];obj('jn',V,[(i,i+1,26+i,25+i) for i in range(24)],lin_)
    cyl(6,0,3.05,.12,.5,es,seg=10);box(12,-.05,3.05,12.9,.05,3.5,bca,.02);loft([[(xx,.7*k*math.cos(2*pi*i/16),3.0+.45*k*math.sin(2*pi*i/16)) for i in range(16)] for xx,k in((-2,.05),(-1,.9),(1,1),(2.2,.05))],bca)
    light(elev=57,s=3.0,sky=.7);w=bpy.context.scene.world;w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.74,.95,1)
    camera(0,0,72,68,px,height=260,focus=(0,0));render(out,sm)
