"""Chaptered silent playblast. Render PNG originals are preserved."""
from review import *
import shutil,subprocess as sp,hashlib
import time
cuts=r/'cuts';cuts.mkdir(exist_ok=True)
(videos:=out/'Clips').mkdir(exist_ok=True)
def metadata(i):return json.loads((r/'cache'/f'{i}.json').read_text())
def clip(i):return videos/(metadata(i)['file']+'.mp4')
def frame(i,f):return r/'reel'/f'{i:02d}_{f:03d}.png'
BEATS=[
[16,30,44,58,72,86,100],[32,47],[25,57,85],[28,85],[27,51,75,99],
[25,42,59,76,93],list(range(57,98,5)),[13,61,79],[31,46,61,73,87,101],[17,24,31,38,45],
[35,79],[88],[44,75],[61,120],[11,24,45,55,65,75,85,95]]
GOALS=[
'Seven landings. Watch each splash follow the foot.',
'The double breaks where the sword hits.',
'Follow the glowing cut around the corner.',
'Ice spreads from the fingertip to the shore.',
'One punch sends three echoes through the target.',
'Each moving target lights up as the bolt arrives.',
'Watch nine stones leave orbit along a tangent.',
'The comet drops out of the ceiling as it enters the wall.',
'Three spells return in reverse order.',
'Four rotating mirrors keep one beam connected.',
'The camera moves while the blast stands still.',
'Paper charms fold into a dragon in flight.',
'Fire meets sand. Falling glass cracks the floor.',
'Watch 45 slabs return to their starting positions.',
'The green path stays clear through ten waves.']
GROUPS=['TIMING  /  IMPACT','MOTION  /  INTERACTION','BOSS ATTACKS']
def graphics(i):
    m=metadata(i)
    col='#'+m['accent']
    plate=Image.new('RGBA',(1280,720))
    d=ImageDraw.Draw(plate)
    for y in range(132):
        a=int(182*(1-y/132)**1.7)
        d.line((0,y,1279,y),fill=(6,11,26,a))
        d.line((0,719-y,1279,719-y),fill=(4,8,17,int(a*1.12)))
    d.rectangle((34,29,38,85),fill=col)
    d.text((54,23),f'{i:02d}    /    {GROUPS[(i-1)//5]}',font=font(15),fill=col)
    d.text((53,42),m['title'],font=font(32),fill='#FBFCFF',stroke_width=1,stroke_fill='#11172F')
    d.text((1244,26),'A F T E R S H O C K',font=font(16),anchor='ra',fill='#D9E3FB')
    d.text((36,660),GOALS[i-1],font=font(20,False),fill='#F1F5FF',stroke_width=1,stroke_fill='#06132A')
    d.line((847,678,1243,678),fill=(172,189,229,155),width=2)
    for beat in BEATS[i-1]:
        x=847+round((beat-1)*396/119)
        d.ellipse((x-3,675,x+3,681),fill=col)
    plate.save(cuts/f'{i:02d}.png')
    tip=Image.new('RGBA',(4,24),col)
    tip.save(cuts/f'tip{i:02d}.png')
def run(cmd):
    return sp.run(cmd,check=True,stdout=sp.PIPE,text=True).stdout
def ff(args):
    return run(['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2','-threads','2',*args])
def inspect(video,n):
    d=json.loads(run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate,nb_frames,duration,pix_fmt:format=duration','-show_chapters','-of','json',str(video)]))
    s=d['streams'][0]
    assert (s['width'],s['height'],s['r_frame_rate'],s['pix_fmt'],int(s['nb_frames']))==(1280,720,'24/1','yuv420p',n),s
    assert abs(float(s['duration'])-n/24)<.01,s
    return d
def encode(i):
    graphics(i)
    assert all(frame(i,k).stat().st_size>80000 for k in range(1,121))
    ff(['-framerate','24','-start_number','1','-i',str(frame(i,1)).replace('_001.png','_%03d.png'),
        '-i',str(cuts/f'{i:02d}.png'),'-i',str(cuts/f'tip{i:02d}.png'),
        '-filter_complex',"[0][1]overlay=format=auto:repeatlast=1[t];[t][2]overlay=x='845+396*t*24/119':y=666:repeatlast=1,format=yuv420p[v]",
        '-map','[v]','-an','-frames:v','120','-c:v','libx264','-preset','veryfast','-threads','3','-crf','16','-g','24','-movflags','+faststart',str(clip(i))])
    inspect(clip(i),120)
    print('ENCODED',clip(i).name,flush=True)
def join():
    def esc(path):return "file '"+path.as_posix()+"'\n"
    (cuts/'concat.txt').write_text(''.join(esc(clip(i)) for i in range(1,16)),encoding='utf8')
    tags=[';FFMETADATA1','title=Aftershock | 15 VFX challenges']
    for i in range(1,16):
        tags.extend(['[CHAPTER]','TIMEBASE=1/1000','START='+str(5000*(i-1)),'END='+str(5000*i),'title='+metadata(i)['title']])
    (cuts/'chapters.txt').write_text('\n'.join(tags)+'\n',encoding='utf8')
    video=out/'Aftershock-15.mp4'
    ff(['-f','concat','-safe','0','-i',str(cuts/'concat.txt'),'-i',str(cuts/'chapters.txt'),'-map','0:v','-map_metadata','1','-map_chapters','1','-c:v','copy','-movflags','+faststart',str(video)])
    d=inspect(video,1800)
    assert len(d['chapters'])==15
    d['sha256']=hashlib.sha256(video.read_bytes()).hexdigest()
    (r/'video.json').write_text(json.dumps(d,indent=2))
    print('MASTER',video,d['sha256'],flush=True)
if __name__=='__main__':
    jobs=[int(x) for x in sys.argv[1:] if x.isnumeric()] or list(range(1,16))
    for i in jobs:
        if 'wait' in sys.argv:
            ticks=0
            while not frame(i,120).is_file():
                time.sleep(4)
                ticks+=1
                if ticks>180:raise TimeoutError(i)
            time.sleep(1)
        if not clip(i).exists() or 'force' in sys.argv:encode(i)
        else:inspect(clip(i),120)
    if len(jobs)==15:join()
