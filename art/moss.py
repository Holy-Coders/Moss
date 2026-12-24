import bpy, math, sys, numpy as np
from mathutils import Vector, noise
# usage: moss.py OUT W H SAMPLES wide|tall [plate|photo|light0-3|data|depth|stalk0-2]
out,W,H,samples,cam=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
mode=sys.argv[6] if len(sys.argv)>6 else 'photo'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; rng=np.random.default_rng(4)
def mat(name,fn):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(fn(nt).outputs[0],o.inputs['Surface']); return m
def leaf(nt):
    N,L=nt.nodes,nt.links
    info=N.new('ShaderNodeObjectInfo'); at=N.new('ShaderNodeAttribute'); at.attribute_name='t'
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    e[0].color=(.010,.030,.006,1); e[1].color=(.30,.42,.05,1); m=e.new(.55); m.color=(.07,.17,.018,1)
    L.new(at.outputs['Fac'],r.inputs['Fac'])
    hs=N.new('ShaderNodeHueSaturation'); mr=N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.475; mr.inputs['To Max'].default_value=.52
    L.new(info.outputs['Random'],mr.inputs['Value']); L.new(mr.outputs[0],hs.inputs['Hue']); L.new(r.outputs[0],hs.inputs['Color'])
    p=N.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value=.42; L.new(hs.outputs[0],p.inputs['Base Color'])
    t=N.new('ShaderNodeBsdfTranslucent'); L.new(hs.outputs[0],t.inputs['Color'])
    x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=.5; L.new(p.outputs[0],x.inputs[1]); L.new(t.outputs[0],x.inputs[2]); return x
def datamat(nt):
    N,L=nt.nodes,nt.links; i=N.new('ShaderNodeObjectInfo'); a=N.new('ShaderNodeAttribute'); a.attribute_name='t'
    c=N.new('ShaderNodeCombineColor'); L.new(a.outputs['Fac'],c.inputs[0]); L.new(i.outputs['Random'],c.inputs[1]); c.inputs[2].default_value=0
    e=N.new('ShaderNodeEmission'); L.new(c.outputs[0],e.inputs[0]); return e
def plain(c,rough,trans=0):
    def f(nt):
        p=nt.nodes.new('ShaderNodeBsdfPrincipled'); p.inputs['Base Color'].default_value=(*c,1); p.inputs['Roughness'].default_value=rough
        p.inputs['Transmission Weight'].default_value=trans; p.inputs['IOR'].default_value=1.33; return p
    return f
def capsule(nt):   # thin skinned: light from behind glows through it
    N,L=nt.nodes,nt.links; g=N.new('ShaderNodeNewGeometry'); x=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=60; L.new(x.outputs['Object'],n.inputs['Vector'])
    c=N.new('ShaderNodeValToRGB'); c.color_ramp.elements[0].color=(.17,.085,.022,1); c.color_ramp.elements[1].color=(.42,.27,.08,1); L.new(n.outputs[0],c.inputs[0])
    p=N.new('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value=.33; L.new(c.outputs[0],p.inputs['Base Color'])
    t=N.new('ShaderNodeBsdfTranslucent'); L.new(c.outputs[0],t.inputs[0]); m=N.new('ShaderNodeMixShader'); m.inputs[0].default_value=.45; L.new(p.outputs[0],m.inputs[1]); L.new(t.outputs[0],m.inputs[2]); return m
M=mat('leaf',datamat if mode=='data' else leaf); MS=mat('seta',plain((.32,.045,.012),.35)); MC=mat('cap',capsule); MD=mat('dew',plain((1,1,1),0,1)); MG=mat('soil',plain((.006,.009,.004),1))
def mesh(name,v,f,m,t=None):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.materials.append(m)
    if t is not None:
        a=me.attributes.new('t','FLOAT','POINT'); a.data.foreach_set('value',t)
    me.shade_smooth(); ob=bpy.data.objects.new(name,me); sc.collection.objects.link(ob); return ob
# a shoot: spiral of narrow curved leaves, star shaped at the tip
def shoot(i):
    v,f,t=[],[],[]; h=.16+.05*rng.random(); n=34
    for k in range(n):
        u=k/(n-1); z=h*u; a=k*2.39996+rng.normal(0,.12); ln=(.062+.022*math.sin(u*3.1))*(1-.25*u)*rng.uniform(.85,1.15)
        up=.25+1.0*u**2.2; w=.0062
        d=Vector((math.cos(a),math.sin(a),0)); s=Vector((-math.sin(a),math.cos(a),0)); b=len(v); S=5; p=Vector((0,0,z)); ang=up
        for j in range(S+1):
            q=j/S; ww=w*(1-q)**.7*(1+.8*math.sin(q*3.1)); 
            v+= [tuple(p-s*ww+Vector((0,0,ww*.6))),tuple(p),tuple(p+s*ww+Vector((0,0,ww*.6)))]; tt=min(1,max(0,.12+.55*u**1.5+.33*q*u)); t+=[tt]*3
            if j<S:
                c=b+3*j; f+=[(c,c+1,c+4,c+3),(c+1,c+2,c+5,c+4)]
            p=p+(d*math.cos(ang)+Vector((0,0,1))*math.sin(ang))*ln/S; ang-=.16*(1-u*.4)
    return mesh(f'shoot{i}',v,f,M,t)
def tube(pts,rad):
    v,f=[],[];K=20
    for p,r in zip(pts,rad):
        for k in range(K): a=k/K*6.2832; v.append((p[0]+r*math.cos(a),p[1]+r*math.sin(a),p[2]))
    for j in range(len(pts)-1):
        for k in range(K): a=j*K+k;b=j*K+(k+1)%K; f.append((a,b,b+K,a+K))
    return v,f
def spore(i):
    L=.55+.12*i; bend=.05+.03*i; pts=[(bend*(q/12)**2.2,0,L*q/12) for q in range(13)]
    v,f=tube(pts,[.0040-.0014*q/12 for q in range(13)]); e=pts[-1]
    prof=[(0,.0030),(.06,.0048),(.16,.0082),(.30,.0125),(.45,.0152),(.58,.0155),(.68,.0140),(.73,.0128),(.745,.0140),(.765,.0138),(.80,.0105),(.86,.0062),(.93,.0028),(1,.0008)]
    cp=[(e[0]+.034*q**1.6,0,e[2]+.080*q) for q,_ in prof]
    v2,f2=tube(cp,[w for _,w in prof]); o=len(v); ob=mesh(f'sp{i}',v+v2,f+[tuple(x+o for x in y) for y in f2],MS)
    ob.data.materials.append(MC)
    for p in ob.data.polygons: 
        if p.index>=len(f): p.material_index=1
    return ob
# cushions
C=[(-1.75,.35,1.75,1.0),(1.55,.15,1.55,.86),(.15,2.3,1.8,.95),(-3.9,1.9,1.9,1.0),(3.7,2.1,2.0,1.15),(-.25,-1.35,.95,.38),(3.3,-.9,1.1,.5),(-3.6,-1.0,1.2,.52),(-1.6,4.4,2.2,1.15),(2.2,4.8,2.3,1.2),(5.9,.4,1.5,.8),(-6,.2,1.6,.85),(-5.4,4.6,2.4,1.3),(6,4.8,2.4,1.3)]
def hgt(x,y):
    s=0
    for cx,cy,r,h in C:
        d2=((x-cx)**2+(y-cy)**2)/r**2
        if d2<1: s=max(s,h*math.sqrt(1-d2)) if s==0 else (s**5+(h*math.sqrt(1-d2))**5)**.2
    p=Vector((x*1.1,y*1.1,0)); return s+.10*noise.noise(p*1.3)+.035*noise.noise(p*4.7)
def nrm(x,y,e=.03):
    n=Vector((hgt(x-e,y)-hgt(x+e,y),hgt(x,y-e)-hgt(x,y+e),2*e)); return n.normalized()
G=170; xs=np.linspace(-8,8,G); ys=np.linspace(-3,7,G)
gv=[(x,y,hgt(x,y)-.03) for y in ys for x in xs]; gf=[(j*G+i,j*G+i+1,(j+1)*G+i+1,(j+1)*G+i) for j in range(G-1) for i in range(G-1)]
if mode[:5]!='stalk': mesh('ground',gv,gf,MG)
def scatter(name,child,pts,scale):
    v,f=[],[]
    for (x,y),s in zip(pts,scale):
        n=nrm(x,y); up=(n*.75+Vector((0,0,.45))+Vector(rng.normal(0,.13,3))).normalized(); a=rng.random()*6.283
        t=up.orthogonal().normalized(); b=up.cross(t); p=Vector((x,y,hgt(x,y)-.05)); k=s*.5
        c=[p+(t*math.cos(a+q)+b*math.sin(a+q))*k*1.41421 for q in (0,1.5708,3.14159,4.71239)]
        o=len(v); v+=[tuple(z) for z in c]; f.append((o,o+1,o+2,o+3))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); ob=bpy.data.objects.new(name,me); sc.collection.objects.link(ob)
    ob.instance_type='FACES'; ob.use_instance_faces_scale=True; ob.instance_faces_scale=1; ob.show_instancer_for_render=False; child.parent=ob
NV=0 if mode[:5]=='stalk' or mode=='depth' else 6
for i in range(NV):
    n=int(23000); P=np.c_[rng.uniform(-6.5,6.5,n),rng.beta(1.1,1.7,n)*9-2.6]
    scatter(f'sc{i}',shoot(i),P,rng.uniform(.8,1.45,n))
for i in range(4 if mode=='photo' else 0):
    P=[]
    while len(P)<46:
        x,y=rng.uniform(-6,6),rng.uniform(-1.2,5.5)
        if noise.noise(Vector((x*.8,y*.8,3)))>.02 and hgt(x,y)>.35: P.append((x,y))
    fr=[(-2.35,.05),(-1.95,.2),(-1.7,.0),(-2.6,.3),(1.35,.1),(1.75,-.05),(2.05,.2),(-.75,.1),(-1.2,.25),(2.5,.1),(.75,.15),(-2.1,-.1)]
    P+=fr[i::4]
    scatter(f'ss{i}',spore(i),P,rng.uniform(.75,1.25,len(P)))
if mode in('plate','photo') or mode[:5]=='light':
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); dew=bpy.context.object; bpy.ops.object.shade_smooth(); dew.data.materials.append(MD)
    v=[];f=[]; n=1500; P=np.c_[rng.uniform(-4,4,n),rng.normal(.1,.9,n)]
    for x,y in P:
        k=.004+.011*rng.random()**3; q=Vector((x,y,hgt(x,y)))+nrm(x,y)*(.10+.05*rng.random()); o=len(v); c=k*.8862
        v+=[tuple(q+Vector(d)*c) for d in ((-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0))]; f.append((o,o+1,o+2,o+3))
    me=bpy.data.meshes.new('dewp'); me.from_pydata(v,[],f); ob=bpy.data.objects.new('dewp',me); sc.collection.objects.link(ob)
    ob.instance_type='FACES'; ob.use_instance_faces_scale=True; ob.show_instancer_for_render=False; dew.parent=ob
# light: low warm sun behind, cool sky fill
def area(loc,tgt,size,power,col):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col; o=bpy.data.objects.new('a',l); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; sc.collection.objects.link(o)
if mode[:5]=='light':       # one lamp of the row that the cursor moves between
    area((-2.7+1.8*int(mode[5]),.1,2.35),(-2.7+1.8*int(mode[5]),.25,.8),.45,190,(1,.84,.58))
elif mode!='data':
    area((4.6,8.6,4.3),(.2,.6,.7),1.3,9500,(1,.86,.58)); area((-7,5,5),(-1.4,1,.8),3,1500,(.70,.95,1)); area((-2,-4,7),(0,1,.4),7,520,(.60,.85,1))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; N,L=nt.nodes,nt.links; bg=N['Background']
bg.inputs[1].default_value=0 if mode[:5]=='light' or mode=='data' else 1
def math_(op,a,b=None,c=None):
    m=N.new('ShaderNodeMath'); m.operation=op
    for i,z in enumerate((a,b,c)):
        if z is not None: (L.new(z,m.inputs[i]) if hasattr(z,'links') else setattr(m.inputs[i],'default_value',z))
    return m.outputs[0]
# dawn haze behind the far ridge, brightest on the right, dark where the words go
tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Window'],sp.inputs[0])
gx,gy,sx,sy=(.76,.55,.46,.24) if cam=='wide' else (.74,.40,.60,.15)
dx=math_('DIVIDE',math_('SUBTRACT',sp.outputs[0],gx),sx); dy=math_('DIVIDE',math_('SUBTRACT',sp.outputs[1],gy),sy)
g=math_('EXPONENT',math_('MULTIPLY',math_('ADD',math_('MULTIPLY',dx,dx),math_('MULTIPLY',dy,dy)),-1.))
mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(g,mx.inputs[0]); mx.inputs[6].default_value=(.0075,.0165,.0150,1); mx.inputs[7].default_value=(.33,.41,.17,1)
lp=N.new('ShaderNodeLightPath'); m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; L.new(lp.outputs['Is Camera Ray'],m2.inputs[0]); m2.inputs[6].default_value=(.014,.026,.024,1); L.new(mx.outputs[2],m2.inputs[7]); L.new(m2.outputs[2],bg.inputs[0])
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); sc.camera=co
if cam=='wide': loc,tgt,lens,foc=(.1,-5.4,1.75),(.1,1,1.28),44,5.55
else: loc,tgt,lens,foc=(-1.3,-5.6,1.85),(-1.0,1,1.75),50,5.75
co.location=loc; co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); cd.lens=lens
cd.dof.use_dof=True; cd.dof.focus_distance=foc; cd.dof.aperture_fstop=.16
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=samples; cy.use_denoising=True; cy.max_bounces=6; cy.transmission_bounces=4; cy.sample_clamp_indirect=4; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03
sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=100; sc.render.image_settings.file_format='PNG'; sc.render.filepath=out
sc.view_settings.view_transform='AgX'; 
try: sc.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print(e)

if mode[:5]=='stalk':   # one straight stalk, lit as in the scene, on a transparent ground
    k=int(mode[5]); o=spore(k); L=.55+.12*k; bend=.05+.03*k
    for v in o.data.vertices:   # straighten the stem; the page bends it again
        v.co.x-=bend*min(1,v.co.z/L)**2.2
    o.location=(-1.9,.1,1); o.rotation_euler=(0,0,k*.5-.4)
    sc.render.film_transparent=True; cd.type='ORTHO'; cd.ortho_scale=.95; cd.dof.use_dof=False
    co.location=(-1.9,-4,1+.475); co.rotation_euler=(math.pi/2,0,0); sc.render.resolution_x=W; sc.render.resolution_y=H
    sc.render.image_settings.color_mode='RGBA'
if mode=='depth':
    import json
    cd.dof.use_dof=False; bpy.context.view_layer.update()
    bpy.context.view_layer.use_pass_z=True
    # distance per pixel by ray casting the ground
    dg=bpy.context.evaluated_depsgraph_get(); mw=co.matrix_world; fpx=W*lens/36 if W>=H else H*lens/36
    D=np.zeros((H,W))
    for j in range(H):
        for i in range(W):
            d=mw.to_3x3()@Vector(((i+.5-W/2)/fpx,-(j+.5-H/2)/fpx,-1)); n=d.length
            hit,p,*_=sc.ray_cast(dg,mw.translation,d/n)
            if hit: D[j,i]=(p-mw.translation).length/n
    np.save(out,D)
    inv=mw.inverted(); r=np.random.default_rng(9); c=[]
    while len(c)<900:
        x,y=r.uniform(-6,6),r.uniform(-.6,5.5)
        z=hgt(x,y)
        if z<.4 or noise.noise(Vector((x*.8,y*.8,3)))<-.12: continue
        q=inv@Vector((x,y,z)); d=-q.z; u=.5+q.x/d*fpx/W; v=.5-q.y/d*fpx/H
        if -.02<u<1.02 and 0<v<1.1: c.append([round(u,4),round(v,4),round(d,3)])
    json.dump(dict(pts=c,fpxW=fpx/W,foc=foc,ap=lens/1000/.16),open(out+'.json','w'))
if mode=='data': sc.view_settings.look='None'; sc.view_settings.view_transform='Raw'; cy.use_denoising=False
if mode!='depth': bpy.ops.render.render(write_still=True)
