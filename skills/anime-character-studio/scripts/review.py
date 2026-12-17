"""Render directly from a reopened model. No edits are saved. -Z look, Z up, front from -Y."""
from pathlib import Path
import bpy, json, argparse, sys, math
from mathutils import Vector
import numpy as np

args=argparse.ArgumentParser()
args.add_argument('out',type=Path)
args.add_argument('--center',type=float,nargs=3,help='World-space target XYZ in Blender units')
args.add_argument('--span',type=float,help='Ortho width and height, square frame')
args.add_argument('--size',type=int,default=512)
args.add_argument('--samples',type=int,default=8)
args.add_argument('--angles',type=float,nargs='+',default=[0,30,-30,45,-45,60,-60,90,-90,135,-135,180])
args.add_argument('--offset',type=float,default=0.)
args.add_argument('--tilt',action='store_true')
args.add_argument('--expressions',action='store_true',help='Only for the included portrait rig')
args.add_argument('--orbit',type=int,default=0)
args.add_argument('--only-orbit',action='store_true')
args.add_argument('--frame',type=int,default=1)
args.add_argument('--audit-only',action='store_true')
a=args.parse_args(sys.argv[sys.argv.index('--')+1:])
s=bpy.context.scene
if not bpy.data.filepath:raise RuntimeError('Load a saved model before -P')
r=s.render
span=a.span or s.get('portrait_span')
center=a.center or s.get('portrait_center')
if not a.audit_only:
    if span is None or center is None or span<=0:raise ValueError('Set --span and --center x y z for your model')
    if a.orbit<0 or a.orbit>1440 or (a.only_orbit and a.orbit<3):raise ValueError('Invalid orbit length')
    center=Vector(center)
a.out=a.out.resolve();a.out.mkdir(parents=True,exist_ok=False)
s.frame_set(a.frame)
bpy.context.view_layer.update()
rig=s.objects.get('Portrait Controls')
ctrl=['Smile','Talk','Gaze','LookUp','Blink.L','Blink.R']
if a.expressions and (not rig or not all(k in rig for k in ctrl)):raise RuntimeError('Use the model-specific controls for a custom rig.')
nodes=[m.node_tree for m in bpy.data.materials if m.node_tree]
blocks=[*bpy.data.objects,*bpy.data.shape_keys,*bpy.data.node_groups,*nodes,*bpy.data.scenes]
def errors():
    return [[x.name,f.data_path] for x in blocks if x.animation_data for f in x.animation_data.drivers if not (f.is_valid and f.driver.is_valid)]
meshes=[o for o in s.objects if o.type=='MESH' and not o.hide_render]
report={'version':bpy.app.version_string,'objects':len(meshes),'render_size':a.size,'samples':a.samples,
    'rig_bones':sum(len(o.pose.bones) for o in s.objects if o.type=='ARMATURE'),
    'shape_keys':sum(len(k.key_blocks)-1 for k in bpy.data.shape_keys),
    'external_files':len(bpy.utils.blend_paths(absolute=True,packed=False)),
    'invalid_drivers':errors(),'frames':[]}
def audit():
    dg=bpy.context.evaluated_depsgraph_get()
    for o in meshes:
        vs=o.evaluated_get(dg).data.vertices
        p=np.empty(len(vs)*3,dtype='f');vs.foreach_get('co',p)
        if not np.all(np.isfinite(p)):raise ValueError('Nonfinite coordinates in '+o.name)
def flush():
    (a.out/'review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf-8')
audit();flush()
if not a.audit_only:
    camera=s.camera
    if not camera:
        camera=bpy.data.objects.new('Review',bpy.data.cameras.new('Review'));s.collection.objects.link(camera);s.camera=camera
    # Reuse the active camera for rigs that explicitly refer to it, without writing to disk.
    camera.animation_data_clear();camera.constraints.clear();camera.parent=None
    camera.data=camera.data.copy();camera.data.animation_data_clear()
    camera.data.type='ORTHO';camera.data.ortho_scale=span
    camera.data.shift_x=camera.data.shift_y=0.;camera.data.clip_start=span*.005;camera.data.clip_end=span*25
    r.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=a.samples
    s.cycles.use_denoising=False;s.cycles.use_adaptive_sampling=False
    r.resolution_x=r.resolution_y=a.size;r.resolution_percentage=100;r.pixel_aspect_x=r.pixel_aspect_y=1.
    r.image_settings.file_format='PNG';r.image_settings.color_depth='8'
    r.image_settings.color_mode='RGBA';r.use_border=False;r.use_sequencer=False;r.use_persistent_data=True
    def capture(label,yaw,pitch=0,kind='view',props=None):
        if props is not None:
            for k in ctrl:rig[k]=float(props.get(k,0))
            rig.update_tag()
        q=math.radians(yaw+a.offset);p=math.radians(pitch)
        direction=Vector((math.sin(q)*math.cos(p),-math.cos(q)*math.cos(p),math.sin(p)))
        camera.location=center+direction*(span*4)
        camera.rotation_mode='QUATERNION'
        camera.rotation_quaternion=(-direction).to_track_quat('-Z','Y')
        bpy.context.view_layer.update()
        if props:audit()
        dest=a.out/(label+'.png');r.filepath=str(dest)
        bpy.ops.render.render(write_still=True)
        if not dest.is_file() or dest.stat().st_size<200:raise RuntimeError('Check output '+str(dest))
        report['frames'].append(dict(kind=kind,file=dest.name,yaw=yaw,pitch=pitch,expression=props or {}))
    if not a.only_orbit:
        for q in a.angles:capture('yaw-'+str(q),q)
        if a.tilt:
            for q in [0,45,-45]:
                for h in [15,-15]:capture('tilt-%d-%d'%(q,h),q,h,'tilt')
    for i in range(a.orbit):capture('orbit-%03d'%i,360.*i/a.orbit,0,'orbit')
    if a.expressions:
        for label,props in [('half',{'Blink.L':.5,'Blink.R':.5}),('closed',{'Blink.L':1,'Blink.R':1}),
                            ('wink',{'Blink.L':1,'Smile':.8}),('smile',{'Smile':.77,'Talk':.62}),
                            ('up',{'LookUp':.54,'Gaze':-.57}),('down',{'LookUp':-.65,'Gaze':.48})]:
            capture(label,40 if label!='wink' else -44,0,'expression',props)
    report['invalid_drivers_after']=errors();flush()
print('Visible meshes',len(meshes),'Rendered images',len(report['frames']))
if not meshes or report['invalid_drivers'] or report.get('invalid_drivers_after'):raise RuntimeError('Check review.json')
