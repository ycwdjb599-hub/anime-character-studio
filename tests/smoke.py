"""Small offline end-to-end check. Optional first argument is an unpacked skill folder."""
from pathlib import Path
import sys, json, tempfile, subprocess as sp, hashlib, re
sys.dont_write_bytecode = True
skill=(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'skills'/'anime-character-studio').resolve()
sys.path.insert(0,str(skill/'scripts'))
from studio import tool

def check(*cmd):
    r=sp.run([str(v) for v in cmd],stdout=sp.PIPE,stderr=sp.STDOUT)
    if r.returncode:
        raise RuntimeError(r.stdout.decode('utf-8','replace')[-2500:])
    return r.stdout

def verify(folder):
    for path in skill.rglob('*.md'):
        for name in re.findall(r'\]\(([^)]+)\)',path.read_text('utf-8')):
            if not name.startswith('https://'):
                assert (path.parent/name).is_file(), (path,name)
    for name in ('blender','ffmpeg','ffprobe'):
        if not tool(name):raise RuntimeError('Missing '+name)
    b=[tool('blender'),'-b','--factory-startup','--disable-autoexec','-t','6']
    exe=['--python-exit-code','11','-P']
    cli=[sys.executable,skill/'scripts/studio.py']
    def js(p):return json.loads(p.read_text('utf8'))
    model=folder/'sample.blend'
    take=folder/'renders'
    check(*b,*exe,skill/'scripts/portrait.py','--',model,'--profile',skill/'assets/indigo.json')
    sha=lambda:hashlib.sha256(model.read_bytes()).hexdigest()
    before=sha()
    check(*b,model,*exe,skill/'scripts/review.py','--',take,'--angles',0,45,-45,90,'--expressions','--size',240,'--samples',2,'--orbit',8)
    audit=js(take/'review.json')
    assert before==sha() and audit['rig_bones']==2 and audit['shape_keys']>0
    assert not audit['invalid_drivers_after'] and not audit['external_files']
    assert len(audit['frames'])==18 and all((take/v['file']).is_file() for v in audit['frames'])
    dig=lambda p: hashlib.sha256(check(tool('ffmpeg'),'-v','error','-i',p,'-f','rawvideo','-pix_fmt','rgb24','pipe:1')).hexdigest()
    assert len({dig(f) for f in take.glob('orbit-*.png')})==8
    assert dig(take/'half.png')!=dig(take/'closed.png')
    check(*cli,'viewer',take,folder/'viewer','--fps',8,'--movie')
    assert (folder/'viewer/index.html').stat().st_size>2000
    check(*cli,'sample',folder/'viewer/turn.mp4',folder/'picked','-n',5)
    assert js(folder/'picked/stream.json')['frame_count']==8
    assert len(list((folder/'picked').glob('frame-*.png')))==5
    check(*cli,'compare',take/'yaw-45.0.png',take/'orbit-001.png',folder/'aligned')
    data=js(folder/'aligned/edges.json')
    assert data['valid_rows']>100 and data['median_abs_horizontal_error']==0
    check(*cli,'compare',take/'yaw-0.0.png',take/'yaw-90.0.png',folder/'changed')
    assert js(folder/'changed/edges.json')['median_abs_horizontal_error']>0
    print('PASS',audit['version'],audit['objects'],'meshes',audit['shape_keys'],'shapes',len(audit['frames']),'renders. Original file unchanged. Visual quality not scored.')
if __name__=='__main__':
    with tempfile.TemporaryDirectory(prefix='studio-check-') as tmp:verify(Path(tmp))
