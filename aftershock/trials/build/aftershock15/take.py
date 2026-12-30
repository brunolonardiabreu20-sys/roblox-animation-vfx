"""Sample object motion once, preserve contacts and split disconnected trails."""
import math, struct, json, base64, importlib, sys
from math import sin,cos,pi,tau
from mathutils import Vector as V, Quaternion as Q, Euler
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OUT=ROOT.parents[1]/'outputs'/'Aftershock15'
OUT.mkdir(exist_ok=True,parents=True)
NAMES=['','Thunder Step','Perfect Dodge','Molten Cut','Frost Bloom','Echo Punch','Chain Storm','Gravity Sling','Portal Shot','Spell Thief','Mirror Maze','Frozen Second','Origami Dragon','Glassstorm','Arena Rewind','Heavenfall']
ACCENTS='47D4FF 94F6FD FF8144 8BEAFF FFB65F 90A4FF D995FF 5EEEE7 FFA45F F988D3 97FBFB FF8498 FFBE67 76ECB8 F8D089'.split()
KINDS=['box','ball','gem','rod','wedge','cone','rock']
def slug(i):return f'{i:02d}-'+NAMES[i].replace(' ','-')
class Take:
    def __init__(self):
        self.paths={}
        self.f=0
    def obj(self,name,kind,pos,size,color,rot=(0,0,0),glow=0,lite=True):
        if isinstance(size,(float,int)):size=(size,size,size)
        if min(size)<=.000001:return
        if not isinstance(rot,Q):rot=Euler(tuple(rot),'XYZ').to_quaternion()
        rgb=color.lstrip('#').upper()
        k=(str(name),kind,rgb,float(glow),bool(lite))
        p=self.paths.setdefault(k,[])
        if p and p[-1][0]==self.f:raise ValueError(('Duplicate track',k,self.f))
        if p and sum(a*b for a,b in zip(rot,p[-1][1][6:]))<0:rot=-rot
        data=(*pos,*size,*rot)
        assert len(data)==10 and len(rgb)==6 and all(math.isfinite(a) for a in data) and kind in KINDS,(k,data)
        p.append((self.f,data))
    def line(self,name,a,b,width,color,glow=1,lite=True,kind='rod'):
        a,b=V(a),V(b)
        v=b-a
        if v.length<.0001 or width<.00001:return
        q=V((0,0,1)).rotation_difference(v)
        self.obj(name,kind,(a+b)*.5,(width,width,v.length),color,q,glow,lite)
    def ring(self,name,center,radius,width,color,glow=1,normal=(0,0,1),lite=True,n=24,start=0,sweep=tau):
        if radius<.0001:return
        c=V(center)
        q=V((0,0,1)).rotation_difference(V(normal))
        prev=None
        for j in range(n+1):
            t=start+sweep*j/n
            b=c+q@V((radius*cos(t),radius*sin(t),0))
            if j:self.line(f'{name}~{j}',prev,b,width,color,glow,lite)
            prev=b
def linear(path):
    # Error-limited track reduction. Six transform values plus a unit quaternion.
    if len(path)<3:return path
    keep={0,len(path)-1}
    stack=[(0,len(path)-1)]
    while stack:
        a,b=stack.pop()
        f,x=path[a];g,y=path[b]
        if g-f<2:continue
        delta=tuple((u-v)/(g-f) for v,u in zip(x,y))
        err=.0009;ind=None
        for j in range(a+1,b):
            t,v=path[j]
            d=max(abs(v[k]-x[k]-delta[k]*(t-f)) for k in range(10))
            if d>err:err,ind=d,j
        if ind is not None:
            keep.add(ind)
            stack.extend([(a,ind),(ind,b)])
    return [path[i] for i in sorted(keep)]
def segments(path):
    prev=-2
    chunk=[]
    for f,val in path:
        if f!=prev+1 and chunk:
            yield linear(chunk)
            chunk=[]
        prev=f
        chunk.append((f,val))
    if chunk:yield linear(chunk)
def collect(i):
    mod=importlib.import_module(['impact','motion','boss'][(i-1)//5])
    t=Take()
    for t.f in range(121):mod.draw(t,i,t.f)
    return mod.PEAK[i],[(k,list(segments(path))) for k,path in t.paths.items()]
def pack(i,peak,tracks):
    buf=bytearray()
    counts=[0,0]
    for (name,kind,color,glow,lite),spans in tracks:
        label=name.encode()[:128]
        buf.extend(struct.pack('<BBBB',KINDS.index(kind),min(255,round(glow*32)),int(lite),len(label)))
        buf.extend(label);buf.extend(bytes.fromhex(color));buf.append(len(spans))
        for path in spans:
            buf.append(len(path))
            for f,data in path:
                buf.extend(struct.pack('<Bhhhhhh4h',f,*[round(v*800) for v in data[:6]],*[round(v*32760) for v in data[6:]]))
                counts[1]+=1
        counts[0]+=int(lite)
    d=ROOT/'cache';d.mkdir(exist_ok=True)
    (d/f'{i}.b64').write_bytes(base64.b64encode(buf))
    meta=dict(index=i,title=NAMES[i],file=slug(i),peak=peak,accent=ACCENTS[i-1],full=len(tracks),lite=counts[0],keys=counts[1],bytes=len(buf))
    (d/f'{i}.json').write_text(json.dumps(meta))
    print('TRACKS',meta,flush=True)
