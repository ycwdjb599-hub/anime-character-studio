"""Local inspection tools. Plain Python 3.10+ with optional FFmpeg.
Images are advisory evidence. Nothing in this file edits a .blend or fetches content.
"""
import argparse
import base64
import csv
import json
import math
import os
from pathlib import Path
import shutil
import statistics as stats
import subprocess as sp
import sys

def tool(name):
    env=os.getenv(name.upper()+'_BIN')
    if env and Path(env).is_file():return env
    p=shutil.which(name)
    if p:return p
    if name=='blender':
        roots=[Path(os.getenv('PROGRAMFILES','C:/Program Files'))/'Blender Foundation',Path.home()/'Applications',Path('/Applications')]
        candidates=[Path('/opt/blender/blender'),Path('/snap/bin/blender')]
        for root in roots:
            for pattern in ('Blender*/blender.exe','Blender*.app/Contents/MacOS/Blender'):
                candidates+=sorted(root.glob(pattern),reverse=True)
        return next((str(p) for p in candidates if p.is_file()),None)
def run(name,*args):
    p=tool(name)
    if not p:raise SystemExit('Install '+name+' or set '+name.upper()+'_BIN to its executable.')
    return sp.run([p,*[str(i) for i in args]],check=True,stdout=sp.PIPE,stdin=sp.DEVNULL).stdout
def doctor():
    for name in ['blender','ffmpeg','ffprobe']:
        p=tool(name)
        if p:
            version=run(name,'--version' if name=='blender' else '-version').splitlines()[0].decode('utf-8','replace')
            print(name,p,version[:85])
        else:print(name,'not on PATH. Set '+name.upper()+'_BIN if needed.')
def new(dir):
    out=Path(dir).resolve()
    out.mkdir(parents=True,exist_ok=False)
    return out
def ff(*params):
    return run('ffmpeg','-nostdin','-v','error','-n','-protocol_whitelist','file,pipe',*params)
def sample(clip,dest,n):
    if not 2<=n<=500:raise SystemExit('Use 2..500 time samples')
    source=Path(clip).resolve(strict=True)
    md=json.loads(run('ffprobe','-v','error','-protocol_whitelist','file,pipe','-select_streams','v:0',
        '-show_entries','stream=width,height:frame=best_effort_timestamp_time','-of','json',source))
    times=[float(x['best_effort_timestamp_time']) for x in md.get('frames',[]) if 'best_effort_timestamp_time' in x]
    if len(times)<2 or len(times)!=len(md['frames']) or times!=sorted(times):raise SystemExit('Missing or invalid timestamps. Inspect clip manually.')
    out=new(dest)
    ids=sorted(set(round(i*(len(times)-1)/(n-1)) for i in range(n)))
    filt='select='+'+'.join('eq(n\\,'+str(i)+')' for i in ids)
    ff('-i',source,'-map','0:v:0','-vf',filt,'-fps_mode','passthrough','-start_number',0,out/'frame-%03d.png')
    if len(list(out.glob('frame-*.png')))!=len(ids):raise RuntimeError('Frame count mismatch')
    # Frame numbers are intentionally separate from the artist-supplied yaw.
    with (out/'views.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f);w.writerow(['file','source_frame_0','seconds','estimated_yaw','use','note'])
        for j,i in enumerate(ids):w.writerow(['frame-%03d.png'%j,i,round(times[i]-times[0],6),'','review',''])
    (out/'stream.json').write_text(json.dumps(dict(stream=md['streams'][0],frame_count=len(times),samples=len(ids)),indent=2),'utf-8')
    cols=min(5,len(ids));rows=math.ceil(len(ids)/cols)
    ff('-framerate',1,'-start_number',0,'-i',out/'frame-%03d.png','-vf',
        f'scale=232:232:force_original_aspect_ratio=decrease,pad=240:240:(ow-iw)/2:(oh-ih)/2:color=0xf3ede4,tile={cols}x{rows}',
        '-frames:v',1,'-q:v',2,'-update',1,out/'sheet.jpg')
    print(len(times),'decoded frames.',len(ids),'samples in chronological order. No inferred angles.')
def imagefile(path):
    p=Path(path).resolve(strict=True)
    if p.suffix.lower() not in ['.png','.jpeg','.jpg','.webp']:raise SystemExit('Use PNG, JPEG or WebP')
    return p
def embed(p):
    p=imagefile(p)
    mime='jpeg' if p.suffix.lower() in ['.jpg','.jpeg'] else p.suffix[1:].lower()
    return 'data:image/'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode()
def edges(p,res,threshold):
    raw=ff('-i',imagefile(p),'-vf',f'scale={res}:{res}:force_original_aspect_ratio=decrease,pad={res}:{res}:(ow-iw)/2:(oh-ih)/2:color=0x00000000,format=rgba','-frames:v',1,'-pix_fmt','rgba','-f','rawvideo','pipe:1')
    if len(raw)!=res*res*4:raise RuntimeError('Invalid frame size')
    def row(i):return raw[i*res*4:(i+1)*res*4]
    def background(data,side):
        n=len(data)//4
        lo,hi=(0,min(8,n)) if side==0 else (max(n-8,0),n)
        return tuple(stats.median(data[4*lo+k:4*hi:4]) for k in range(3))
    lines=[]
    for y in range(res):
        r=row(y)
        valid=[i for i in range(res) if r[i*4+3]>127]
        if not valid:lines.append(None);continue
        start,end=valid[0],valid[-1]
        def step(side):
            data=r[start*4:(end+1)*4]
            bg=background(data,side);count=0
            for i in (valid if not side else reversed(valid)):
                fg=max(abs(r[i*4+j]-bg[j]) for j in range(3))>=threshold
                count=count+1 if fg else 0
                if count>=3:return i+(-2 if not side else 2)
        left,right=step(0),step(1)
        if left is None or right is None or left>=right:lines.append(None)
        else:lines.append([left,right])
    return lines
def compare(ref,result,dest,threshold):
    # One common frame. No independent scale, warp, or feature alignment is applied.
    out=new(dest);size=512
    profiles=[edges(x,size,threshold) for x in [ref,result]]
    vals=[];layout=[]
    for i,(a,b) in enumerate(zip(*profiles)):
        if a and b:
            delta=[b[0]-a[0],b[1]-a[1]]
            vals+=list(map(abs,delta));layout.append([i,*a,*b,*delta])
    with (out/'rows.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f);w.writerow('row ref_L ref_R mesh_L mesh_R delta_L delta_R'.split());w.writerows(layout)
    summary={'comparison_box_px':size,'valid_rows':len(layout),'median_abs_horizontal_error':stats.median(vals) if vals else None,
             'notice':'Inspect curves first. Use aligned opaque subjects on clear uniform backgrounds. Invalid for clutter, transparency or cropped sides. No beauty score.'}
    (out/'edges.json').write_text(json.dumps(summary,indent=2),'utf-8')
    view="""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Contour check</title>
<style>body{font:16px system-ui;background:#f8f5f0;color:#372b24;margin:3vw}canvas{width:min(88vw,70vh);background:#e7ded6}input{width:16em}p{max-width:42em}</style>
<h2>Contour check · 轮廓检查</h2><div><label>Reference <input id=m type=range min=0 max=100 value=50> Render</label>　<label><input id=k type=checkbox checked> Edges</label></div>
<canvas id=c width=1024 height=1024></canvas><p>Teal · reference　/　Red · render<br>青色为参考，红色为实渲。两边都需要留出纯色背景。头发、饰品或截图边框都可能被当成轮廓。</p>
<script>const images=IMAGES,rows=EDGES,ctx=c.getContext("2d");
const pics=images.map(src=>{let a=new Image;a.src=src;return a});
function show(){ctx.clearRect(0,0,1024,1024);pics.forEach((a,i)=>{let q=1024/Math.max(a.width,a.height);ctx.globalAlpha=i?Number(m.value)/100:1;ctx.drawImage(a,(1024-a.width*q)/2,(1024-a.height*q)/2,a.width*q,a.height*q)});ctx.globalAlpha=1;
if(k.checked)rows.forEach((line,i)=>{ctx.fillStyle=i?"#ef4932":"#098a96";line.forEach((v,y)=>{if(v)for(let x of v)ctx.fillRect(x*2,y*2,3,2)})})}
Promise.all(pics.map(a=>a.decode())).then(show);m.oninput=k.onchange=show;</script>"""
    (out/'compare.html').write_text(view.replace('EDGES',json.dumps(profiles)).replace('IMAGES',json.dumps([embed(ref),embed(result)])),encoding='utf-8')
    print(json.dumps(summary))
def finish(folder,dest,fps,movie):
    manifest=json.loads((Path(folder)/'review.json').read_text('utf-8'))
    ids=[a for a in manifest['frames'] if a['kind']=='orbit']
    if not ids:raise SystemExit('No orbit frames')
    files=[Path(folder)/('orbit-%03d.png'%i) for i in range(len(ids))]
    if not all(z.is_file() for z in files):raise ValueError('Incomplete orbit')
    if not 1<=fps<=120:raise ValueError('Use a rate between 1 and 120')
    out=new(dest)
    # No JavaScript or HTML from the user or the blend is evaluated.
    html="""<!doctype html><html lang=zh><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Turntable</title><style>body{font:16px system-ui;color:#3c3028;text-align:center;margin:2vh auto;background:#faf6ef}
img{display:block;width:min(95vw,77vh,1100px);margin:12px auto;touch-action:none;cursor:ew-resize;border-radius:8px}
input{width:min(56vw,600px);accent-color:#87342a}button{background:#87342a;border:none;border-radius:5px;color:white;padding:8px 16px}p{font-size:14px}</style>
<img id=i draggable=false alt="Drag to orbit"><button id=b>▶</button> <input type=range value=0 min=0 id=s aria-label="Angle"> <output id=o></output>
<p>左右拖动或用方向键 · Drag or use arrow keys · Blender renders</p>
<script>const frames=DATA,n=frames.length;s.max=n-1;let a=0,id=0,d=null;
function draw(k){a=(k%n+n)%n;s.value=a;i.src=frames[a];o.textContent=(a*360/n).toFixed(1)+"°"}
function stop(){clearInterval(id);b.textContent="▶";id=0}
s.oninput=()=>{stop();draw(+s.value)};
b.onclick=()=>{if(id){stop();return}b.textContent="Ⅱ";id=setInterval(()=>draw(a+1),1000/RATE)};
i.onpointerdown=e=>{stop();d=[a,e.clientX];i.setPointerCapture(e.pointerId)};
i.onpointermove=e=>{if(d)draw(d[0]+Math.round((e.clientX-d[1])*n/i.clientWidth))};i.onlostpointercapture=()=>d=null;
window.onkeydown=e=>{if(["ArrowLeft","ArrowRight"].includes(e.key)){e.preventDefault();stop();draw(a+(e.key==="ArrowRight"?1:-1))}};draw(0)</script></html>"""
    (out/'index.html').write_text(html.replace('RATE',str(fps)).replace('DATA',json.dumps([embed(x) for x in files])),encoding='utf-8')
    if movie:
        ff('-framerate',fps,'-start_number',0,'-i',Path(folder).resolve()/'orbit-%03d.png','-frames:v',len(ids),'-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2',
            '-c:v','libx264','-crf',14,'-pix_fmt','yuv420p','-movflags','+faststart',out/'turn.mp4')
        ff('-i',out/'turn.mp4','-f','null','-')
    print('Distinct camera samples',len(ids))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    cmds=parser.add_subparsers(dest='task',required=True)
    cmds.add_parser('doctor')
    s=cmds.add_parser('sample');s.add_argument('clip');s.add_argument('out');s.add_argument('-n',type=int,default=25)
    c=cmds.add_parser('compare');c.add_argument('reference');c.add_argument('render');c.add_argument('out');c.add_argument('--threshold',type=int,default=38)
    v=cmds.add_parser('viewer');v.add_argument('folder');v.add_argument('out');v.add_argument('--fps',type=int,default=12);v.add_argument('--movie',action='store_true')
    a=parser.parse_args()
    if a.task=='doctor':doctor()
    elif a.task=='sample':sample(a.clip,a.out,a.n)
    elif a.task=='compare':compare(a.reference,a.render,a.out,a.threshold)
    else:finish(a.folder,a.out,a.fps,a.movie)
