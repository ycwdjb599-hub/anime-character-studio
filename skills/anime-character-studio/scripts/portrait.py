"""Generate an editable stylized head in a fresh Blender process.
Coordinates in the recipe: X right in the front image, -Y forward, Z up.
The eye line is z=0. One unit is the half-width of the face at that line.
This is a modeling scaffold. All proportions, accessories and finishes are editable.
"""
import bpy as B
import sys, os, json, math
from pathlib import Path
from math import sin, cos, sqrt, pi, exp, atan2
from mathutils import Vector
import numpy as np
sys.dont_write_bytecode=True

DEFAULT=dict(width_mm=144, jaw=1., height=1., depth=1., forehead=1., chin=1.,
    nose=1., eye_gap=.447,eye_half=.229,eye_open=.224,tilt=.008,
    iris=.133, iris_in=.013, iris_z=.004, brow_y=.359, brow_slope=-.013,
    lip_z=-.681, lip_half=.219, smile=.024, ear_z=-.158,ear_size=1.,
    hairline=1.05, hair_scale=1., style="knot", knot_radius=.473,
    knot_x=.67, knot_y=.65, knot_z=1.846, part=0., locks=True,
    flowers=[],strokes=[],profile=[], detail=1, rim=.008, flush=.87,
    skin="ffe0c9", shadow="dc946d", blush="ef8874", ink="743f32", lash="46261f",
    lips="b74c3b",white="fff5ea",iris_color="87563b",hair="50332b",sheen="b97e54",
    collar="455c60",cloth="587875",trim="f4ce8a",backdrop="f7eddb",bust=True)
def read(path):
    cfg=json.loads(Path(path).read_text(encoding='utf-8-sig')) if path else {}
    for key,v in cfg.items():
        if key.startswith('_'):continue
        if key not in DEFAULT:raise ValueError('Unknown profile field '+key)
    d={**DEFAULT,**cfg}
    for k in DEFAULT:
        if isinstance(DEFAULT[k],(float,int)) and not isinstance(DEFAULT[k],bool):
            v=float(d[k])
            if not math.isfinite(v):raise ValueError(k)
            d[k]=v
    if d['style'] not in ['knot','double','cap','bob','none']:raise ValueError('Check hair style')
    if min(d[k] for k in ('width_mm','height','depth','eye_half','eye_open','iris','ear_size','hair_scale'))<=0:raise ValueError('Positive dimensions required')
    if not .02<d['eye_gap']-d['eye_half']<d['eye_gap']+d['eye_half']<.93:raise ValueError('Eye corners need to lie inside the face')
    return d

def color(h):
    if isinstance(h,(tuple,list,np.ndarray)):return np.asarray(h,dtype=float)
    h=d.get(h,h).lstrip('#')
    if len(h)!=6:raise ValueError(h)
    return np.asarray([int(h[i:i+2],16) for i in (0,2,4)],float)/255.
def lin(c):
    c=np.clip(c,0,1)
    return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
def rgba(c):return tuple(lin(color(c)))+(1.,)
def mix(a,b,t):
    a,b=color(a),color(b)
    return a+(b-a)*np.clip(t,0.,1.)[...,None]
def smooth(t):
    t=np.clip(t,0,1)
    return t*t*(3.-2.*t)
def bell(a):return np.exp(-a*a)
def curve(t,knots):
    # Non-overshooting piecewise cubic, stable at cheek and chin extrema
    x,y=np.array(knots,float).T
    div=np.diff(y)/np.diff(x)
    m=np.r_[div[0],np.zeros(len(div)-1),div[-1]]
    same=div[1:]*div[:-1]>0
    m[1:-1][same]=2./(1./div[1:][same]+1./div[:-1][same])
    t=np.clip(t,x[0],x[-1])
    i=np.clip(np.searchsorted(x,t)-1,0,len(x)-2)
    dx=x[i+1]-x[i];u=(t-x[i])/dx
    return y[i]+(y[i+1]-y[i])*smooth(u)+dx*u*(1-u)*((1-u)*m[i]-u*m[i+1])
def xyz(x,y,z):return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
def sheet(nx,ny,lo=0.,hi=1.,a=0.,b=1.):
    return np.meshgrid(np.linspace(lo,hi,nx),np.linspace(a,b,ny))
def make_mat(name,col=None):
    m=B.data.materials.new(name);m.use_nodes=True
    m.diffuse_color=rgba(col if col is not None else 'skin')
    t=m.node_tree;t.nodes.clear()
    out=t.nodes.new('ShaderNodeOutputMaterial');out.location=(360,0)
    em=t.nodes.new('ShaderNodeEmission');em.location=(80,0)
    t.links.new(em.outputs[0],out.inputs[0])
    if col is None:
        attr=t.nodes.new('ShaderNodeVertexColor');attr.layer_name='Wash';attr.location=(-200,0)
        t.links.new(attr.outputs[0],em.inputs[0])
    else:em.inputs[0].default_value=rgba(col)
    return m

def drive(target,key,channel,factor='v'):
    f=target.driver_add(key);dr=f.driver;dr.type='SCRIPTED'
    v=dr.variables.new();v.name='v';v.type='SINGLE_PROP'
    v.targets[0].id=rig;v.targets[0].data_path='["'+channel+'"]'
    dr.expression=factor
def shape(obj,variants):
    obj.shape_key_add(name='Basis')
    for key,p in variants.items():
        k=obj.shape_key_add(name=key,from_mix=False)
        k.data.foreach_set('co',np.ascontiguousarray(p,'f').ravel())
        drive(k,'value',key)
def attach(obj,bone):
    groups[group].objects.link(obj)
    if bone:
        obj.parent=rig;obj.parent_type='BONE';obj.parent_bone=bone
        obj.matrix_parent_inverse=(rig.matrix_world@rig.pose.bones[bone].matrix).inverted()
        obj.matrix_parent_inverse.translation-=obj.matrix_parent_inverse.to_3x3()@(rig.matrix_world.to_3x3()@(rig.pose.bones[bone].tail-rig.pose.bones[bone].head))
def patch(name,p,c,bone='Head',flip=False,variants=None,closed=False):
    p=np.array(p,float);p[...,2]*=d["height"];h,w,_=p.shape
    if not np.isfinite(p).all():raise ValueError(name)
    if closed:p=p[:,:-1];w-=1
    idx=np.arange(h*w).reshape(h,w)
    if closed:idx=np.c_[idx,idx[:,:1]]
    faces=np.stack((idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]),axis=2).reshape(-1,4)
    mesh=B.data.meshes.new(name);o=B.data.objects.new(name,mesh);attach(o,bone)
    pts=np.ascontiguousarray(p,'f').reshape(-1,3)
    if flip:faces=faces[:,::-1]
    mesh.from_pydata(pts.tolist(),[],faces.tolist(),shade_flat=False);mesh.update()
    uv=mesh.uv_layers.new(name='Surface')
    u,v=sheet(idx.shape[1],h)
    flat=np.stack([u,v],axis=-1)
    loops=np.stack((flat[:-1,:-1],flat[:-1,1:],flat[1:,1:],flat[1:,:-1]),axis=2).reshape(-1,4,2)
    uv.uv.foreach_set('vector',np.ascontiguousarray(loops[:,::-1] if flip else loops,'f').ravel())
    if isinstance(c,B.types.Material):mesh.materials.append(c)
    else:
        if isinstance(c,str):c=color(c)
        if closed and np.ndim(c)==3:c=c[:,:-1]
        colors=lin(np.broadcast_to(c,p.shape)).reshape(-1,3)
        attr=mesh.color_attributes.new(name='Wash',type='FLOAT_COLOR',domain='POINT')
        attr.data.foreach_set('color',np.ascontiguousarray(np.c_[colors,np.ones(len(pts))],'f').ravel())
        mesh.materials.append(wash)
    if variants:shape(o,{k:q*np.array([1,1,d["height"]]) for k,q in variants.items()})
    return o
def path_points(points,num):
    p=np.array(points,float);a=np.linspace(0,len(p)-1,num)
    i=np.minimum(a.astype(int),len(p)-2);u=(a-i)[:,None]
    A=p[np.maximum(0,i-1)];B0=p[i];C=p[i+1];D=p[np.minimum(len(p)-1,i+2)]
    return B0+.5*u*(C-A+u*(2*A-5*B0+4*C-D+u*(3*(B0-C)+D-A)))
def tube(p,r,taper=.45,n=8):
    T=np.gradient(p,axis=0);T/=np.maximum(1.e-8,np.linalg.norm(T,axis=1,keepdims=True))
    axis=np.eye(3)[np.argmin(np.max(np.abs(T),axis=0))]
    N=np.cross(T,axis);N/=np.maximum(1.e-7,np.linalg.norm(N,axis=1,keepdims=True))
    ang,t=sheet(n+1,len(p),0,2*pi)
    R=r*(.012+.988*np.sin(t*pi)**taper)
    return p[:,None]+R[...,None]*(np.cos(ang)[...,None]*N[:,None]+np.sin(ang)[...,None]*np.cross(T,N)[:,None])
def pen(name,points,r,c,taper=.45,bone='Head',num=31,n=8):
    return patch(name,tube(path_points(points,num),r,taper,n),c,bone,closed=True)
def oval(name,org,rad,c,rot=0.,n=33,bone='Head'):
    a,b=sheet(n,2*n//3,0,2*pi,-pi/2,pi/2)
    x=np.sin(a)*np.cos(b)*rad[0];z=np.sin(b)*rad[2]
    y=-np.cos(a)*np.cos(b)*rad[1]
    p=xyz(x*cos(rot)-z*sin(rot),y,z*cos(rot)+x*sin(rot))+np.array(org)
    if isinstance(c,str):c=mix(c,'ink',.16*smooth(.6-z/rad[2]))
    return patch(name,p,c,bone,closed=True)

def sections(z):
    # height, half width, front plane, occiput. Nose and lips are separate relief.
    default=[[-1.126,.001,-.61,-.609],[-1.108,.115,-.775,-.455],[-1.06,.231,-.848,-.296],
     [-.96,.403,-.87,.026],[-.78,.635,-.907,.422],[-.56,.786,-.968,.77],
     [-.35,.88,-.996,1.063],[-.1,.962,-1.013,1.252],[.22,1.,-1.016,1.357],
     [.54,1.029,-1.043,1.4],[.875,1.035,-1.037,1.35],[1.1,1.002,-.984,1.293],
     [1.41,.86,-.825,1.126],[1.67,.59,-.532,.86],[1.79,.366,-.232,.59],[1.86,.001,.171,.173]]
    rows=np.array(d['profile'] or default,float)
    if rows.ndim!=2 or rows.shape[1]!=4 or np.any(np.diff(rows[:,0])<=0) or np.any(rows[:,2]>=rows[:,3]) or rows[:,1].min()<=0:raise ValueError('profile must have ordered [z,width,front,back] rows')
    w,f,b=[curve(z,rows[:,[0,j]]) for j in (1,2,3)]
    w*=1+(d['jaw']-1)*bell((z+.73)/.39)+(d['chin']-1)*bell((z+1.1)/.18)+(d['forehead']-1)*smooth(z)
    return w,f*d['depth'],b*d['depth']
def surface(x,z,sec=None):
    w,f,b=sections(z) if sec is None else sec
    a=np.abs(x);q=np.clip(a/w,0.,1.)
    # Lower curvature across the eyes. Wrap the outer canthus to the temple.
    expn=2.+.54*bell((z-.05)/.67)
    y=(b+f)/2-(b-f)*.5*np.sqrt(np.clip(1-q**expn,0,1))
    relief=.061*bell((z+.22)/.23)*bell(x/.114)+.111*bell((z+.405)/.078)*bell(x/.092)
    relief+=.03*bell((z+.445)/.046)*bell(x/.16)
    relief=d['nose']*relief+.025*bell((z+.636)/.07)*bell(x/.18)+.019*bell((z+.74)/.035)*bell(x/.15)
    relief+=.03*bell((z+.985)/.089)*bell(x/.21)
    relief+=.044*bell((z+.216)/.227)*bell((a-.535)/.328)
    relief+=.028*bell((z-.235)/.1)*bell((a-.4)/.29)
    relief+=.021*bell(z/.15)*bell((a-d['eye_gap'])/.235)
    return y-relief*smooth((1-q)*6)*smooth((z+1.126)*17)
def pigment(x,z,t,w):
    a=np.abs(x);edge=smooth((a/w-.70)/.3)
    c=mix('skin','shadow',.14*edge+.115*smooth((z-.47)/.64)+.14*smooth((abs(t)-1.25)/1.4))
    front=smooth((pi*.61-np.abs(t))/.58)
    for tone,mask in [
        ('blush',d['flush']*(.325*bell((a-.55)/.31)*bell((z+.282)/.198)+.164*bell((z+.416)/.104)*bell(x/.141))),
        ('ffeeda',.41*bell(x/.19)*bell((z+.112)/.31)),
        ('b5624f',.23*bell((z-.054)/.143)*bell((a-d['eye_gap'])/.29)+.21*bell((z+.462)/.045)*bell(x/.1)),
        ('blush',.22*bell(x/.191)*bell((z-d['lip_z'])/.065)),
        ('shadow',.27*bell(x/.105)*bell((z-d['lip_z']+.11)/.032)),
        ('fff2df',.69*bell((x-.021)/.024)*bell((z+.391)/.019)),
        ('ink',.11*bell((a-.92)/.13)*bell((z-.34)/.43))]:
        c=mix(c,tone,np.minimum(.94,mask*front))
    return c
def silhouette(o,weight=1.):
    if d['rim']<=0:return
    o.data.materials.append(outline)
    mod=o.modifiers.new('Ink edge','SOLIDIFY')
    mod.thickness=-d['rim']*weight;mod.offset=-1;mod.use_flip_normals=True
    mod.use_rim=False;mod.material_offset=1
def head():
    a,z=sheet(193+64*detail,187+62*detail,-pi,pi,-1.126,1.86)
    w,f,b=sections(z);x=w*np.sin(a)
    y=np.where(np.cos(a)>=0,surface(x,z,(w,f,b)),(f+b)*.5-(b-f)*.5*np.cos(a))
    o=patch('Face',xyz(x,y,z),pigment(x,z,a,w),closed=True);silhouette(o)
    for side in [-1,1]:
        t=np.linspace(0,1,26);x=side*(.036+.054*t);z=-.464+.011*np.sin(pi*t)+.007*t
        patch('Nostril',tube(xyz(x,surface(x,z)-.003,z),.004,.68),'bf7356',closed=True)
        ear(side)
def ear(s):
    a,t=sheet(73,42,-pi,pi,.001,1.)
    def pos(a,r,offset=0.):
        q=r*np.sin(a)
        x=.98+d['ear_size']*(.067+.091*q+.046*np.cos(a)*r)
        y=-.117+d['ear_size']*(.12*q-.061*bell((r-.813)/.14)-.014*np.cos(a)*r)
        z=d['ear_z']+.251*d['ear_size']*np.cos(a)*r
        return xyz(s*(x+offset),y-offset,z)
    c=mix('shadow','skin',.31+.64*bell((t-.83)/.2))
    c=mix(c,'blush',.36*bell((t-.47)/.24))
    o=patch('Pinna',pos(a,t),c,flip=s<0,closed=True)
    m=o.modifiers.new('Ear depth','SOLIDIFY');m.thickness=.04;m.offset=-1
    for a1,a2,r,width in [(-2.7,3.,.992,.006),(-1.12,1.92,.66,.004),(.33,2.62,.41,.009)]:
        k=np.linspace(a1,a2,52)
        patch('Helix',tube(pos(k,r,.004),width),mix('ink','shadow',.44),closed=True)

def iris_shader(sign):
    # Layer colours in object coordinates so the pupil stays round while the lids close.
    m=make_mat('Iris on curved aperture','white')
    tree=m.node_tree;count=0
    def node(kind):
        nonlocal count
        n=tree.nodes.new('ShaderNode'+kind);n.location=(-3400+(count//8)*222,950-(count%8)*244);count+=1
        return n
    def wire(v,socket):
        if hasattr(v,'node'):tree.links.new(v,socket)
        else:socket.default_value=v
    def op(k,a,b=0):
        n=node('Math');n.operation=k;wire(a,n.inputs[0]);wire(b,n.inputs[1]);return n.outputs[0]
    def add(a,b):return op('ADD',a,b)
    def mul(a,b):return op('MULTIPLY',a,b)
    def sq(a):return mul(a,a)
    def sub(a,b):return op('SUBTRACT',a,b)
    def vparam(key,k):
        n=node('Value');n.label=key;drive(n.outputs[0],'default_value',key,'v*'+str(k));return n.outputs[0]
    tex=node('TexCoord');sep=node('SeparateXYZ');wire(tex.outputs['Object'],sep.inputs[0])
    local_z=mul(sep.outputs[2],1/d['height'])
    x=mul(sub(sub(sep.outputs[0],sign*(d['eye_gap']-d['iris_in'])),vparam('Gaze',.085)),1/d['iris'])
    z=mul(sub(sub(local_z,d['iris_z']),vparam('LookUp',.047)),1/d['iris'])
    def ramp(v,lo,hi):
        n=node('MapRange');n.interpolation_type='SMOOTHSTEP';n.clamp=True
        for a,b in zip([v,lo,hi],n.inputs):wire(a,b)
        return n.outputs[0]
    def tint(before,tone,weight):
        n=node('MixRGB');wire(weight,n.inputs[0]);wire(rgba(before) if isinstance(before,str) else before,n.inputs[1])
        wire(rgba(tone) if isinstance(tone,str) else tone,n.inputs[2]);return n.outputs[0]
    radius=add(sq(x),sq(z))
    bg=tint('white','c58e79',mul(.45,ramp(sep.outputs[2],.005,.148)))
    color0=tint('iris_color','ecca96',mul(.52,ramp(z,-.25,-1.)))
    color0=tint(color0,'2d1c1b',mul(.85,ramp(z,-.22,.83)))
    color0=tint(color0,'332022',mul(.92,ramp(radius,.65,1.)))
    pupil=add(sq(mul(x,1.2)),sq(sub(z,.047)))
    color0=tint(color0,'261514',ramp(pupil,.27,.171))
    for cx,cz,rad,mul0 in [(-.28,.36,.146,1.),(.4,.05,.044,.87),(.23,-.68,.084,.55)]:
        q=add(sq(sub(x,cx)),sq(sub(z,cz)))
        color0=tint(color0,'fff9e5',mul(mul0,ramp(q,rad*rad*1.29,rad*rad*.57)))
    output=tint(bg,color0,ramp(radius,1.043,.946))
    wire(output,tree.nodes.get('Emission').inputs[0])
    return m

def eye(s):
    label='.L' if s==1 else '.R';ctrl='Blink'+label
    def build(u,v,blink,extra=0.):
        x=s*(d['eye_gap']+d['eye_half']*u)
        fac=np.clip(1-u*u,0,1)**.74
        z=d['tilt']*u
        z+=fac*(d['eye_open']*((1-blink)*(v-.43)-.258*blink))
        z+=.013*(1-blink)*fac*u
        y=surface(x,z)-.009-extra-.016*fac*np.sin(pi*np.clip(v,0,1))*(1-blink)
        return xyz(x,y,z)
    u,v=sheet(99,35,-1,1)
    patch('Eye'+label,build(u,v,0),iris_shader(s),flip=s<0,variants={ctrl:build(u,v,1)})
    def line(t,upper,amount,style):
        k=build(np.minimum(t,1.),upper,amount,.008)
        if style=='fold':
            k[...,2]+=.068*(1-.36*amount)*np.clip(1-t*t,0,1)**.48
        if style=='top':
            k[...,2]+=.052*smooth((t-.81)/.345)
            k[...,0]+=s*d['eye_half']*np.maximum(0,t-1.)
        k[...,1]=surface(k[...,0],k[...,2])-.019
        return k
    for mark,limits,height,thickness,shade in [('top',(-1.,1.266),1,.018,'lash'),('lower',(-.97,.98),0,.0045,'ad6952'),('fold',(-.91,.839),1,.0046,'b5765b')]:
        t=np.linspace(*limits,78)
        def eyelash(q):
            p=line(t,height,q,mark)
            scale=.21 if mark=='lower' and q else (.92 if mark=='top' and q else 1.)
            return tube(p,thickness*scale,.68,10)
        patch(mark+label,eyelash(0),shade,variants={ctrl:eyelash(1)},closed=False)
    for k in range(3):
        u=.73+.082*k
        def spike(bl):
            p=line(np.array([u]),1,bl,'top')[0]
            end=p+np.array([s*(.025+.009*k),.006,.03-.004*k])*(1.-.48*bl)
            return tube(path_points([p,(p+end)*.5+[0,-.005,-.006],end],13),.0055,.76)
        patch('Cilium'+label,spike(0),'lash',variants={ctrl:spike(1)})
    u,v=sheet(70,8,-1.,1.)
    x=s*(d['eye_gap']+.269*u)
    z=d['brow_y']+d['brow_slope']*u-.073*(u-.14)**2+.052*(v-.44)*(1-u*u)**.64*(1-.45*u)
    patch('Brow'+label,xyz(x,surface(x,z)-.011,z),mix('hair','shadow',.46*(u**6)+.31*(1-v)),flip=s<0)
def mouth():
    u,v=sheet(76,14,-1,1)
    def seam(u,v,k=0,f=0):
        x=u*d['lip_half']*(1+.11*f)
        z=d['lip_z']+d['smile']*u*u+.042*f*(u*u-.17)+k*(v-.72)*.118*(1-u*u)
        return xyz(x,surface(x,z)-.011-.019*k*(1-u*u),z)
    patch('Mouth opening',seam(u,v),mix('472027','c36e63',.74*(1-v)**3),
        variants={'Talk':seam(u,v,1),'Smile':seam(u,v,0,1)})
    t=np.linspace(-1,1,69)
    for e in (0,1):
        def lip(k=0,f=0):
            p=seam(t,float(e),k,f)
            p[:,1]-=.005;p[:,2]+=(e-1)*.008*(1-t*t)
            return tube(p,.008 if e else .01,.4)
        patch('Vermilion',lip(),'lips' if e else mix('lips','skin',.49),variants={'Talk':lip(1),'Smile':lip(0,1)})
    x=np.linspace(-.081,.064,23);z=d['lip_z']-.041+x**2
    def glint(k):
        h=z-.083*k
        return tube(xyz(x,surface(x,h)-.014,h),.005)
    patch('Lip glint',glint(0),'fff3df',variants={'Talk':glint(1)})

def wash_hair(h,t,k=1.):
    # Pigment follows the part and the locks even as the camera rotates.
    bands=.5+.5*np.cos(h*2*pi)
    grain=.62*np.cos(2*pi*(h*11.+.29*np.sin(h*26.+t*5)))+.38*np.sin(h*112.-t*3)
    luster=.71*bell((t-.39+.072*np.cos(.7*h))/.193)+.3*bell((t-.86)/.18)
    amt=k*(.044+.24*luster+.084*bands+.074*grain*(.15+luster))
    base=mix('hair','170f19',.34*(1-bands)**3+.17*smooth((t-.82)/.18))
    return mix(base,'sheen',amt)
def hair():
    hs=d['hair_scale']
    def root(a,t):
        # interpolate from hairline along scalp to crown, sweep side hair back
        z0=d['hairline']-.01+.077*bell((np.abs(a)-.26)/.227)-.356*smooth((np.abs(a)-.54)/.6)-.772*smooth((np.abs(a)-.865)/.55)-.805*smooth((np.abs(a)-1.327)/.48)
        if d['style']=='bob':z0=.555+(d['hairline']-.56+.064*bell((np.abs(a)-.29)/.243))*(1-smooth((abs(a)-.69)/.47))
        b0=np.arcsin(np.clip((z0-.62)/1.485,-.948,.963))
        length=smooth((np.abs(a)-.835)/.216) if d['style']=='bob' else 0.
        skip=length*.417
        u=np.clip((t-skip)/(1-skip),0,1)
        b=b0+(pi/2-b0)*u
        q=a+(.792+.394*smooth((2.13-np.abs(a))/1.4))*np.sin(a)*np.sin(u*pi*.54)*(1-length*.86)
        f=.5-.5*np.cos(a*19+1.36*np.sin(3*t)*np.sin(a))
        r=hs*(1+.017*f+.048*np.sin(t*pi)**.8)
        x=1.171*np.sin(q)*np.cos(b)*r+.166*np.sin(q)*bell((abs(a)-2.15)/.67)*bell(t/.21)
        y=.173-1.485*np.cos(q)*np.cos(b)*r+.16*t*t+.158*bell(t/.233)*bell(a/.884)
        z=.62+1.485*np.sin(b)*hs+.034*f*np.sin(t*pi)
        if d['style']=='bob':
            drop=length*np.clip(1.-t/.417,0,1)
            z-=drop*(1.624+.101*np.cos(a*16.+.2)+.083*np.sin(a*6.))
            x*=1.+.036*drop-.067*drop**6
            y+=.145*drop**5
        return xyz(x+d['part']*np.cos(b)*np.cos(q),y,z)
    a,t=sheet(481+224*detail,103+28*detail,-pi,pi)
    phase=a*19/(2*pi)+.215*np.sin(t*3)*np.sin(a)
    c=wash_hair(phase,t)
    o=patch('Swept cap',root(a,t),c,closed=True)
    # Close the coloured overhang down to the forehead rather than floating a decal over it.
    a,v=sheet(361,12,-pi,pi)
    p=root(a,0*v)
    q=(p-[0,.18,.60])*(1.-.275*v[...,None])+[0,.18,.60]
    q[...,2]-=(.025+.128*smooth((abs(a)-.86)/.69))*np.sin(pi*v)
    patch('Hairline return',q,mix('hair','190e11',.17*v),flip=True,closed=True)
    for i,x0 in enumerate(np.linspace(-pi,pi,84+32*detail,endpoint=False)):
        t=np.linspace(.018+.024*(i%4),.78+.032*(i%6),40)
        points=root(np.full_like(t,x0),t)
        points=(points-[0,.16,.62])*1.004+[0,.16,.62]
        patch('Comb line',tube(points,.0031 if i%5 else .0052,.74,5),mix('hair','sheen',.314 if i%4 else .033),closed=True)
    # Local flyaways follow the surface flow across the part. Keep their tips fine.
    for s in [-1.,1.]:
        for j in range(62):
            ph=(j+.7)/62.
            t=np.linspace(-.018*(1.3+.6*sin(96*ph)),.18+.17*(.5+.5*cos(42*ph)),21)
            v=np.maximum(t,0)
            aa=s*(.032+1.23*ph+.052*np.sin(2*pi*t))
            p=root(aa,v)
            p[:,2]+=.82*np.minimum(t,0)
            p[:,1]+=.14*np.minimum(t,0)
            p=(p-[0,.16,.62])*1.003+[0,.16,.62]
            patch('Silk',tube(p,.0034,.75,4),mix('hair','sheen',.127 if j%3 else .37),closed=True)
    if d['locks']:
        for s in (1,-1):
            for j in (0,1):
                start=root(s*(.26+.045*j),.096)
                pen('Fringe',[start,(s*(.45+.06*j),-1.078,.929),(s*(.541+.059*j),-.908,.751),(s*(.704+.062*j),-.839,.651-j*.048)],.006-j*.0023,'hair',.66)
            pen('Wisp',[root(s*1.018,.09),(s*.974,-.491,.307),(s*.946,-.359,.028),(s*.919,-.369,-.219),(s*.934,-.348,-.367),(s*.865,-.254,-.634)],.009,'hair',.62,num=54)
    if d['style'] in ('knot','double'):
        for s in ([0] if d['style']=='knot' else [-1,1]):
            a,v=sheet(267,84,-pi,pi,-pi/2,pi/2)
            n=a*13+v*3;radius=d['knot_radius']*(1+.031*np.cos(n))
            p=xyz(s*d['knot_x']+radius*np.sin(a)*np.cos(v),d['knot_y']-1.12*radius*np.cos(a)*np.cos(v),d['knot_z']+radius*np.sin(v))
            patch('Coil',p,wash_hair(n/(2*pi),.5+v/pi),closed=True)
    if d['flowers']:
        from mathutils.bvhtree import BVHTree
        mesh=o.data
        tree=BVHTree.FromPolygons([(v.co.x,v.co.y,v.co.z/d['height']) for v in mesh.vertices],[p.vertices[:] for p in mesh.polygons])
    for j,item in enumerate(d['flowers']):
        x,y,z,r,petals,tone=item
        pos,N,idx,_=tree.find_nearest(Vector((x,y,z)))
        if (pos-Vector((0,.14,.66))).dot(N)<0:N=-N
        # orient the ornament and its stamen to the actual surface
        X=N.cross(Vector((0,0,1))).normalized()
        if X.length<.1:X=Vector((1,0,0))
        Z=X.cross(N).normalized()
        center=np.array(pos);n=np.array(N);center+=.27*r*n
        oval('Setting',center-.34*r*n,(.43*r,)*3,'trim',n=24)
        for k in range(int(petals)):
            a=2*pi*k/petals+.29*j
            r1=np.array(X*cos(a)+Z*sin(a));r2=np.array(Z*cos(a)-X*sin(a))
            t,v=sheet(25,20,0,2*pi,-pi/2,pi/2)
            u=.539+.532*np.sin(v)
            p=center+r*(u[...,None]*r1+(.327*np.cos(v)*np.cos(t))[...,None]*r2+(.174*np.cos(v)*np.sin(t)+.11*u*u)[...,None]*n)
            patch('Petal',p,mix('d88f63',tone,.31+.69*smooth(u*1.72)),closed=True)
            oval('Filament',center+r*(.38*r1+.181*n),(.047*r,)*3,'bb793b',n=13)
        oval('Pollen',center+.163*r*n,(.231*r,)*3,'trim',n=22)

def neck():
    a,t=sheet(105,63,-pi,pi)
    w=.384+.169*t**3
    z=-.512-1.403*t
    p=xyz(w*np.sin(a),.056-1.075*w*np.cos(a),z)
    c=mix('skin','shadow',.1+.37*bell((z+1.04)/.31))
    patch('Neck',p,c,'Neck',flip=True,closed=True)
    if not d['bust']:return
    for q in range(3):
        a,t=sheet(144,37,-pi,pi)
        w=.485+.116*q+(.11 if q<2 else 1.28)*np.sin(1.39*t)**2
        x=w*np.sin(a);y=.073-(w if q<2 else .668+.23*t)*np.cos(a)
        z=-1.444-.095*q-(.36+.13*q)*t-.35*np.maximum(0,np.cos(a))**4+.108*np.sin(a+q*.3)
        cc=mix(['fff2db','trim','cloth'][q],'ink',.1+.09*np.sin(18*a+.34*t))
        if q==2:cc=mix(cc,'collar',.91*smooth((.204-t)/.056))
        patch('Collar',xyz(x,y,z),cc,'Neck',flip=True,closed=True)
def generate():
    global rig,scene,wash,outline,groups,group
    if B.data.filepath:raise RuntimeError('Use --factory-startup without an input blend')
    B.ops.wm.read_factory_settings(use_empty=True)
    scene=B.context.scene
    groups={}
    for name in ['Structure','Face','Eyes','Hair','Clothes']:
        co=B.data.collections.new(name);scene.collection.children.link(co);groups[name]=co
    group='Structure'
    rig=B.data.objects.new('Portrait Controls',B.data.armatures.new('Portrait skeleton'))
    groups[group].objects.link(rig);B.context.view_layer.objects.active=rig;rig.select_set(True)
    B.ops.object.mode_set(mode='EDIT')
    for key,origin,tail,par in [('Neck',(0,0,-2.),(0,0,-.79),None),('Head',(0,0,-.79),(0,0,1.),'Neck')]:
        eb=rig.data.edit_bones.new(key);eb.head=origin;eb.tail=tail
        if par:eb.parent=rig.data.edit_bones[par]
    B.ops.object.mode_set(mode='OBJECT')
    rig.scale=(d['width_mm']/2000.,)*3
    rig.show_in_front=True
    for key in ('Blink.L','Blink.R','Smile','Talk','Gaze','LookUp'):
        rig[key]=0.
        rig.id_properties_ui(key).update(min=-1. if key in ('Gaze','LookUp') else 0.,max=1.,default=0.)
    B.context.view_layer.update()
    wash=make_mat('Surface pigment');outline=make_mat('Ink back edge','ink')
    tree=outline.node_tree;n=tree.nodes;geo=n.new('ShaderNodeNewGeometry');m=n.new('ShaderNodeMixShader');tr=n.new('ShaderNodeBsdfTransparent')
    tree.links.new(geo.outputs['Backfacing'],m.inputs[0]);tree.links.new(tr.outputs[0],m.inputs[2]);tree.links.new(n.get('Emission').outputs[0],m.inputs[1])
    tree.links.new(m.outputs[0],n.get('Material Output').inputs[0])
    group='Face';head();mouth()
    group='Eyes';eye(1);eye(-1)
    group='Hair'
    if d['style']!='none':hair()
    group='Clothes';neck()
    for item in d['strokes']:
        pen(item['name'],item['points'],item['radius'],item['color'],item.get('taper',.45))
    k=d['width_mm']/2000.
    for o in scene.objects:
        if o.type=='MESH':
            # Keep object-space coordinates for the eye shader. A scaled armature
            # carries all child meshes in one physical unit system.
            o.matrix_parent_inverse=rig.data.bones[o.parent_bone].matrix_local.inverted()
            o.matrix_parent_inverse.translation-=Vector((0,rig.data.bones[o.parent_bone].length,0))
    B.context.view_layer.update()
    world=scene.world=B.data.worlds.new('Paper');world.use_nodes=True
    world.node_tree.nodes.get('Background').inputs[0].default_value=rgba('backdrop')
    scene.view_settings.view_transform='Standard';scene.view_settings.look='None'
    scene.render.engine='CYCLES';scene.cycles.samples=16;scene.cycles.use_denoising=False
    scene.cycles.use_adaptive_sampling=False;scene.cycles.device='CPU'
    scene.render.resolution_x=800;scene.render.resolution_y=800;scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG'
    camera=B.data.objects.new('Portrait Camera',B.data.cameras.new('Orthographic'))
    groups['Structure'].objects.link(camera);scene.camera=camera;camera.data.type='ORTHO'
    camera.data.ortho_scale=4.49*k;camera.location=(0,-11*k,.23*k);camera.rotation_euler=(pi/2,0,0)
    scene['portrait_center']=[0.,0.,.23*k];scene['portrait_span']=4.49*k
    cfg=B.data.texts.new('Design.json');cfg.write(json.dumps(d,ensure_ascii=False,indent=2))
    for screen in B.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                space=area.spaces.active;space.region_3d.view_perspective='CAMERA';space.overlay.show_overlays=False
                space.shading.color_type='VERTEX';space.shading.light='FLAT'
    B.context.view_layer.update()
if __name__=='__main__':
    import argparse
    cli=argparse.ArgumentParser()
    cli.add_argument('output',type=Path)
    cli.add_argument('--profile',type=Path)
    args=cli.parse_args(sys.argv[sys.argv.index('--')+1:])
    dest=args.output.resolve()
    if dest.suffix!='.blend' or dest.exists():raise ValueError('Choose an unused .blend path')
    d=read(args.profile);detail=int(np.clip(d['detail'],0,2))
    generate()
    dest.parent.mkdir(parents=True,exist_ok=True)
    B.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
