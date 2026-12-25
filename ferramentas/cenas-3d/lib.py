import bpy,math,random
from mathutils import Vector
R=random.Random(11)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def mat(name,col=None,rough=.5,metal=0,dirt=.25,scale=.25,corr=None,coat=0,objcol=False,emit=None,dirtcol='#5a4632',bump=.0):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n['Principled BSDF']
    p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    if coat:p.inputs['Coat Weight'].default_value=coat;p.inputs['Coat Roughness'].default_value=.08
    if objcol:src=n.new('ShaderNodeObjectInfo');csrc=src.outputs['Color']
    else:src=n.new('ShaderNodeRGB');src.outputs[0].default_value=lin(col);csrc=src.outputs[0]
    if dirt:
        g=n.new('ShaderNodeNewGeometry')
        nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=scale;nz.inputs['Detail'].default_value=9;nz.inputs['Roughness'].default_value=.68;l.new(g.outputs['Position'],nz.inputs['Vector'])
        rp=n.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].position=.46;rp.color_ramp.elements[1].position=.74;l.new(nz.outputs[0],rp.inputs[0])
        k=n.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=dirt;l.new(rp.outputs[0],k.inputs[0])
        mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs['B'].default_value=lin(dirtcol) if False else (0,0,0,1)
        mx.inputs[7].default_value=lin(dirtcol);l.new(k.outputs[0],mx.inputs[0]);l.new(csrc,mx.inputs[6]);csrc=mx.outputs[2]
    l.new(csrc,p.inputs['Base Color'])
    if corr or bump:
        b=n.new('ShaderNodeBump')
        if corr:
            tc=n.new('ShaderNodeTexCoord');w=n.new('ShaderNodeTexWave');w.wave_profile='SIN';w.bands_direction='X';w.inputs['Scale'].default_value=corr
            l.new(tc.outputs['Object'],w.inputs['Vector']);l.new(w.outputs[1],b.inputs['Height']);b.inputs['Distance'].default_value=.12;b.inputs['Strength'].default_value=.9
        else:
            g2=n.new('ShaderNodeNewGeometry');z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=bump;z.inputs['Detail'].default_value=8;l.new(g2.outputs['Position'],z.inputs['Vector']);l.new(z.outputs[0],b.inputs['Height']);b.inputs['Distance'].default_value=.05;b.inputs['Strength'].default_value=.6
        l.new(b.outputs[0],p.inputs['Normal'])
    if emit:p.inputs['Emission Color'].default_value=lin(emit);p.inputs['Emission Strength'].default_value=1
    return m
def obj(name,verts,faces,m=None,smooth=False,bevel=0,seg=2):
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.validate();me.update()
    o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o)
    if m:me.materials.append(m)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if bevel:
        b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=seg;b.limit_method='ANGLE'
    return o
F6=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(x0,y0,z0,x1,y1,z1,m,bevel=.05,name='box'):
    return obj(name,[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],F6,m,bevel=bevel)
def cyl(x,y,z,r,h,m,seg=28,axis='z',r2=None,bevel=0,smooth=True):
    r2=r if r2 is None else r2;v=[];
    for k,(q,rr) in enumerate(((0,r),(h,r2))):
        for i in range(seg):
            a=2*math.pi*i/seg;c,s=rr*math.cos(a),rr*math.sin(a)
            v.append({'z':(x+c,y+s,z+q),'x':(x+q,y+c,z+s),'y':(x+c,y+q,z+s)}[axis])
    f=[(i,(i+1)%seg,seg+(i+1)%seg,seg+i) for i in range(seg)]+[tuple(range(seg))[::-1],tuple(range(seg,2*seg))]
    o=obj('cyl',v,f,m,bevel=bevel)
    if smooth:
        for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    return o
def loft(rings,m,cap=True,smooth=True,name='loft'):
    n=len(rings[0]);v=[p for r in rings for p in r];f=[]
    for k in range(len(rings)-1):
        for i in range(n):f.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    if cap:f+=[tuple(range(n))[::-1],tuple(range((len(rings)-1)*n,len(rings)*n))]
    o=obj(name,v,f,m,smooth=smooth)
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT');o.select_set(False)
    return o
def light(elev=48,az=112,s=4.2,ang=.9,sky=.75,col=(1,.955,.88)):
    d=bpy.data.lights.new('sol','SUN');d.energy=s;d.angle=math.radians(ang);d.color=col
    o=bpy.data.objects.new('sol',d);bpy.context.scene.collection.objects.link(o)
    e,a=math.radians(elev),math.radians(az);v=Vector((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)))
    o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.52,.68,.95,1);b.inputs[1].default_value=sky
def camera(cx,cy,W,H,px,height=0,focus=None):
    """quadro de W x H metros centrado em (cx,cy); height=altura da camera; focus=ponto sob a camera"""
    s=bpy.context.scene;c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);s.collection.objects.link(o);s.camera=o
    c.clip_end=5000;c.sensor_fit='HORIZONTAL'
    if height:
        fx,fy=focus or (cx,cy);c.sensor_width=36;c.lens=36*height/W;c.shift_x=(cx-fx)/W;c.shift_y=(cy-fy)/W;o.location=(fx,fy,height)
    else:c.type='ORTHO';c.ortho_scale=W;o.location=(cx,cy,500)
    s.render.resolution_x=px;s.render.resolution_y=round(px*H/W);s.render.resolution_percentage=100
def catcher(z=0,size=2000):
    o=obj('chao',[(-size,-size,z),(size,-size,z),(size,size,z),(-size,size,z)],[(0,1,2,3)],mat('ch','#888888',1,dirt=0));o.is_shadow_catcher=True;return o
def render(path,samples=48,transp=True,look='AgX - Medium High Contrast',exp=0):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=samples;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.02
    s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.render.film_transparent=transp;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if transp else 'RGB'
    s.view_settings.view_transform='AgX'
    try:s.view_settings.look=look
    except Exception as e:print('look',e)
    s.view_settings.exposure=exp;s.render.threads_mode='AUTO';s.render.filepath=path;bpy.ops.render.render(write_still=True)
