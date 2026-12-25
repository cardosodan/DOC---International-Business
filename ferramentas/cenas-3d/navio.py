import sys,os,math;sys.path.insert(0,os.path.dirname(__file__));from lib import *
px=int(sys.argv[1]);sm=int(sys.argv[2]);out=sys.argv[3]
reset()
L=240;B=33.6;xs=0  # popa x=0, proa x=240
casco=mat('casco','#0c1f4c',.38,dirt=.3,scale=.12,dirtcol='#6b4a34');verm=mat('verm','#7c2a22',.6,dirt=.4,scale=.2)
deck=mat('deck','#3c5a86',.75,dirt=.55,scale=.3,dirtcol='#6d5a46');br=mat('br','#d3d6d4',.4,dirt=.3,scale=.35,dirtcol='#a8957c');cz=mat('cz','#8b9299',.55,dirt=.4,scale=.6);esc=mat('esc','#23282f',.5,dirt=.2);
vid=mat('vid','#0b1420',.08,dirt=0,coat=1);lar=mat('lar','#e2571c',.4,dirt=.15);dou=mat('dou','#b98f42',.45,dirt=.2);am=mat('am','#c9a23a',.5,dirt=.4,scale=.8);azul=mat('azul','#164f97',.4,dirt=.2)
def half(x,k):  # meia-boca no comprimento x; k=0 linha d'agua, 1=conves
    bow=(70 if k else 92);b=B/2*(1 if k else .97)
    if x>L-bow-(0 if k else 9):
        t=(x-(L-bow-(0 if k else 9)))/bow;t=min(max(t,0),1);b*=max(1-t**(2.7 if k else 1.75),0)**(.72 if k else 1)
    if x<12:b*=(.90+.10*(x/12)**.5) if k else (.62+.38*(x/12)**.6)
    return max(b,.05)
def ring(k,z,over=0):
    X=[0,1,2.5,5,8,12]+[20+i*8 for i in range(19)]+[L-68+i*4 for i in range(16)]+[L-3.5,L-1.5,L-.4]
    X=sorted(set(X));X=[x-(0 if k else 0) for x in X];e=1 if k else .965
    return [(x*e+(0 if k else 1),-half(x,k)-over,z) for x in X]+[(x*e+(0 if k else 1),half(x,k)+over,z) for x in reversed(X)]
loft([ring(0,-1),ring(0,1.2)],verm,smooth=False);loft([ring(0,1.2),[tuple((a+b)/2 for a,b in zip(p,q)) for p,q in zip(ring(0,6),ring(1,6))],ring(1,12)],casco,smooth=False)
obj('dk',ring(1,12.02),[tuple(range(len(ring(1,0))))],deck)
# borda falsa
o=ring(1,0);n=len(o)
def inset(p,d):
    x,y,z=p;return (min(max(x,d),L-1.4*d-.6),(abs(y)-d if abs(y)>d else 0)*(1 if y>0 else -1),z)
for z0,z1 in ((12,13.3),):
    v=[(x,y,z0) for x,y,_ in o]+[(x,y,z1) for x,y,_ in o]+[inset((x,y,z1),.45) for x,y,_ in o]+[inset((x,y,z0),.45) for x,y,_ in o];f=[]
    for i in range(n):
        j=(i+1)%n;f+=[(i,j,n+j,n+i),(n+i,n+j,2*n+j,2*n+i),(2*n+i,2*n+j,3*n+j,3*n+i)]
    obj('borda',v,f,casco)
# conteineres
cor=mat('cont',None,.55,dirt=.5,scale=.55,corr=.55*2*math.pi/2/1.0*.35,objcol=True,dirtcol='#4b3a2c')
cb=box(-6.05,-1.19,0,6.05,1.19,2.56,cor,.06,'cont');me=cb.data;bpy.data.objects.remove(cb)
pal=[('#24528c',20),('#1b3868',15),('#6388b0',9),('#c9cdcb',18),('#a98748',14),('#8d2f25',7),('#9aa3ab',8),('#8a4a26',5),('#2c6b63',3)]
def pick():
    r=R.uniform(0,100)
    for c,w in pal:
        r-=w
        if r<=0:return c
    return pal[0][0]
bays=[];x=17.5
for b in range(13):
    if b==3:x+=17
    bays.append(x);x+=12.35+(1.9 if b%2 else .55)
alt=[4,5,5,6,7,6,7,6,7,6,6,5,4]
for b,x in enumerate(bays):
    cx=x+6.1;w=min(half(x,1),half(x+12.2,1))-0.9;rows=int(min(13,2*w//2.52));
    if b==0:rows=12
    prev=pick()
    for r in range(rows):
        y=(r-(rows-1)/2)*2.52;h=alt[b]-(1 if R.random()<.22 else 0)-(1 if R.random()<.07 else 0)
        if (r in(0,rows-1)) and R.random()<.5:h-=1
        for t in range(max(h,1)):
            top=t>=h-2
            c=prev if (top and R.random()<.33) else pick();prev=c
            ob=bpy.data.objects.new('c',me);bpy.context.scene.collection.objects.link(ob);ob.location=(cx+R.uniform(-.04,.04),y+R.uniform(-.02,.02),14.2+t*2.6)
            q=lin(c);f=R.uniform(.78,1.16);ob.color=(q[0]*f,q[1]*f,q[2]*f,1);ob.rotation_euler[2]=math.pi*(R.random()<.5)
    box(x-.2,-w,12,x+12.4,w,14.1,cz,.1)
    # ponte de peacao
    if b%2 and b not in(2,) and b<12:
        gx=x+12.35+.25;hh=min(half(gx,1),B/2)-.8
        box(gx+.1,-hh,21.8,gx+1.25,hh,21.95,am,.02)
        for i in range(int(2*hh/2.52)+1):
            yy=-hh+i*2.52;box(gx+.5,yy-.1,12,gx+.8,yy+.1,23,am,0)
        for q in(gx+.12,gx+1.2):box(q-.04,-hh,22.9,q+.04,hh,23.0,am,0)
# superestrutura
sx=bays[2]+12.35+2.2
box(sx,-13.5,12,sx+13,13.5,22,br,.15);box(sx+.6,-12.6,22,sx+12.4,12.6,31,br,.15);box(sx+1,-11.8,31,sx+12,11.8,38,br,.15)
box(sx+4.5,-17.6,38,sx+11.6,17.6,41.3,br,.2);box(sx+11.3,-16.8,39.2,sx+11.72,16.8,40.6,vid,0);box(sx+4.3,-16.8,39.2,sx+4.6,16.8,40.4,vid,0)
box(sx+4.2,-17.9,41.3,sx+12,17.9,41.6,br,.05)
for i in range(3):box(sx+12.35-.05*i,-11.5,[24,27,33][i],sx+12.45,11.5,[25,28,34][i],vid,0)
for y in(-8.2,8.2):cyl(sx+7,y,41.6,.95,1.5,br);
cyl(sx+8,0,41.6,.35,7,br);box(sx+7.7,-2.6,47,sx+8.3,2.6,47.35,br,.05);box(sx+7.8,-1.5,44.6,sx+8.6,1.5,44.9,esc,.05)
for y in(-12.6,12.6):cyl(sx+8,y,41.6,.7,1.1,cz)
box(sx+5,-5,41.6,sx+6.6,-3,42.7,cz,.1);box(sx+5,3.4,41.6,sx+6.2,5.4,42.5,cz,.1)
for i in range(9):box(sx+4.35,-17.6+i*4.4-.04,41.6,sx+4.43,-17.6+i*4.4+.04,42.7,br,0)
box(sx+4.35,-17.7,42.65,sx+4.43,17.7,42.72,br,0);box(sx+11.85,-17.7,42.65,sx+11.93,17.7,42.72,br,0)
# chamine
box(sx+.2,-4.6,31,sx+3.8,4.6,45,azul,.5);box(sx+.15,-4.65,40,sx+3.85,4.65,42.6,dou,.5)
for y in(-2.6,-.9,.9,2.6):cyl(sx+2,y,45,.55,1.6,esc)
box(sx+.5,-4.3,45,sx+3.5,4.3,45.15,esc,.1)
# baleeiras
for y in(-15.3,15.3):
    loft([[(sx+2+dx,y+s*1.35*math.cos(a),24+1.25*math.sin(a)) for a in [2*math.pi*i/14 for i in range(14)]] for dx,s in ((0,.1),(.6,.7),(2,1),(6,1),(7.6,.7),(8.3,.1))],lar);box(sx+3,y-1.7,22,sx+3.3,y+1.7,25.6,br,.05);box(sx+7,y-1.7,22,sx+7.3,y+1.7,25.6,br,.05)
# popa: guinchos e cabecos
for y in(-9,0,9):
    box(4,y-1.6,12,7.4,y+1.6,12.5,cz,.05);cyl(4.6,y-1.4,13.4,.95,2.8,am,axis='y');cyl(6.6,y-1.1,13.2,.6,2.2,esc,axis='y')
for x in(2.2,10,13.5):
    for y in(-13.2,13.2):
        cyl(x,y,12,.35,1,esc);cyl(x+1.1,y,12,.35,1,esc)
# proa
wx=bays[-1]+12.35+2.6;w=half(wx,1)-1
obj('qm',[(wx,-w,12),(wx,w,12),(wx,w,15.4),(wx,-w,15.4),(wx+3.4,0,12),(wx+3.4,0,15.4)],[(0,4,5,3),(4,1,2,5)],br).modifiers.new('s','SOLIDIFY').thickness=.3
for y in(-3.4,3.4):
    box(wx+6,y-1.7,12,wx+11,y+1.7,12.5,cz,.05);cyl(wx+7.2,y-1.5,13.7,1.25,3,am,axis='y');cyl(wx+9.8,y-1.2,13.4,.8,2.4,esc,axis='y');box(wx+11,y-.2,12.02,wx+15,y+.2,12.3,esc,0)
cyl(wx+13.4,0,12,.4,11,br);box(wx+13.2,-1.6,20,wx+13.6,1.6,20.3,br,0)
for x in(wx+4,wx+9,wx+14):
    for s in(-1,1):
        y=s*(half(x,1)-1.6);cyl(x,y,12,.3,.9,esc);cyl(x+1,y*.97,12,.3,.9,esc)
light(elev=57,s=3.3,sky=.62);catcher(0)
camera(65,0,405,95,px,height=620,focus=(120,0))
render(out,sm)
