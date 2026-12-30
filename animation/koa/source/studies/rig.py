from colorsys import rgb_to_hsv,hsv_to_rgb
include('model')
include('backdrop')
def orb(parent,name,position,dimensions,material,segments=16,rings=10):
    u,v,w=dimensions
    verts=[(0,0,-w*.5)]
    for i in range(1,rings):
        a=pi*i/rings
        for j in range(segments):
            t=j*2*pi/segments
            verts.append((.5*u*sin(a)*cos(t),.5*v*sin(a)*sin(t),-.5*w*cos(a)))
    top=len(verts);verts.append((0,0,.5*w));faces=[]
    for j in range(segments):
        a=1+j;b1=1+(j+1)%segments
        faces.append((0,b1,a))
        for i in range(rings-2):
            faces.append((a,b1,b1+segments,a+segments))
            a+=segments;b1+=segments
        faces.append((a,b1,top))
    return mesh(name,verts,faces,material,parent,position)
def marker(frame,label):
    return sc.timeline_markers.new(label,frame=int(round(frame)))
def qrot(t):
    return t if isinstance(t,Q) else rxyz(*t)
def camera(f,target,span,offset=(8,-20,3.1)):
    a=V(offset); apply(cam,V(target)+a,(-a).to_track_quat('-Z','Y'),f=f)
    cam.data.lens=36*a.length/span;cam.data.keyframe_insert(data_path='lens',frame=f)
def setup(seconds,title,court=True,hero=True,hammer=False):
    global N,cam,shade,eyes,SHOTNAME
    N=round(seconds*24)
    SHOTNAME=title
    sc.name=f'{NUM:02}  /  {title}'
    sc.frame_end=N;sc.render.fps=24;sc.render.filepath=f'//renders/{NUM:02}_'
    if not hammer:
        for o in list(tool.children):bpy.data.objects.remove(o,do_unlink=True)
        bpy.data.objects.remove(tool,do_unlink=True)
    if not hero:
        for o in list(next(c for c in bpy.data.collections if c.name.startswith('01 ')).objects):
            if o!=root:bpy.data.objects.remove(o,do_unlink=True)
    else:eyes=[(o,o.location.z) for o in head.children if o.name.startswith('Eye •')]
    if court:include('court')
    group('06   /   Painted sky')
    def sky(n,h):
        hh,ss,val=rgb_to_hsv(*[int(h[t:t+2],16)/255 for t in (0,2,4)])
        shift=[0,.005,-.014,.033,-.29,.05,0,-.36,-.103,.014,-.32,-.145,-.357,-.091,.007,-.18][NUM]
        if n in ('Setting sun','Apricot rim'):shift=shift*.13
        if shift<-.22:hh=.50+hh*.16 if hh<.6 else .63+(hh-.84)*.4
        else:hh+=shift
        rgb=hsv_to_rgb(hh%1,min(1,ss*.94),val)
        return mat(n,''.join(f'{round(v*255):02X}' for v in rgb))
    backdrop(box,cyl,sky)
    group('04   /   Shot camera')
    cd=bpy.data.cameras.new('Koa  •  Prime')
    cam=link('Lens',cd);sc.camera=cam;cd.clip_end=350;cd.passepartout_alpha=1
    shade=[cyl('Contact '+str(i),(0,0,.018),1,.002,mat('Umbra '+str(i),'20152F' if i==0 else '130F28'),40) for i in range(3)] if hero else []
    group('03   /   Action')
def koa(f,hip,torso=(0,3,-24),gaze=(3,-5,-49),feet=None,hands=None,footrot=None,handrot=None,bend=(0,0),shadow=True,tailwave=0,scarfwave=0,floor=0,blink=1,size=1):
    h=V(hip);q=qrot(torso);g=qrot(gaze)
    if feet is None:feet=[h+size*V(p) for p in ((-.55,-.49,-1.695),(.565,.49,-1.695))]
    if hands is None:hands=[h+size*V(p) for p in ((.48,-1.25,.45),(1.25,.49,1))]
    if footrot is None:footrot=[(0,0,-29),(0,0,-6)]
    if handrot is None:handrot=[(0,-7,-21),(0,-9,-11)]
    apply(body,h,q,size,f)
    face=h+size*(q@V((0,0,1.39))+q.slerp(g,.41)@V((.089,0,.916)))
    apply(head,face,g,size,f)
    for o,z in eyes:
        o.location.z=-.07+(z+.07)*blink
        o.scale.z=max(.001,blink if 'pupil' in o.name else blink**3)
        o.keyframe_insert(data_path='location',frame=f,group='Lids')
        o.keyframe_insert(data_path='scale',frame=f,group='Lids')
    def limb(ob,a,b):
        d=a-b
        apply(ob,(a+b)*.5,along(d,q@V((0,1,0))),(size,size,max(.01,d.length)),f)
    for k,i in enumerate((-1,1)):
        thigh,shin,boot,arm,cuff,fist=limbs[i]
        leg=h+size*(q@V((-.01,i*.355,.062)))
        ft=V(feet[k])
        knee=solve(leg,ft,1.025*size,q@V((1,i*.42,-.014)))
        limb(thigh,leg,knee);limb(shin,knee,ft)
        apply(boot,ft,qrot(footrot[k]),size,f)
        shoulder=h+size*(q@V((0,i*.797,1.052)))
        hand=V(hands[k])
        elbow=solve(shoulder,hand,.794*size,q@V((-.57,i*.98,-.81)))
        limb(arm,shoulder,elbow);limb(cuff,elbow,hand)
        apply(fist,hand,qrot(handrot[k]),size,f)
        v=size/(1+1.2*max(0,ft.z-floor-.285*size)) if shadow else .00001
        apply(shade[k+1],(ft.x+.11*size,ft.y,floor+.024+.003*k),None,(.745*v,.478*v,.5),f)
    v=size/(1+max(0,h.z-floor-1.97*size)*.19) if shadow else .00001
    apply(shade[0],(h.x-.185*size,h.y,floor+.019),None,(1.79*v,.918*v,.7),f)
    ph=2*pi*(f-1)/N
    # The trailing elements follow the body's pitch through a roll.
    pitch=math.atan2(-(q@V((1,0,0))).z,(q@V((0,0,1))).z)
    roll=Q((0,1,0),pitch)
    for iscloth,parts in [(False,tail),(True,cloth)]:
        start=h+size*(q@V((-.63,.047,1.418) if iscloth else (-.286,.218,.232)))
        for j,o in enumerate(parts):
            if iscloth:
                a=rad(16+23*sin(.795*j-3*ph-1.2)+scarfwave)
                d=V((-cos(a),-.162+.08*sin(ph*4-j*.29),sin(a)))
                length=.38
            else:
                a=rad(-19+10.33*j+7*sin(2*ph-.57*j)+tailwave)
                d=V((-cos(a),.147+.09*cos(ph*2-.32*j),sin(a)))
                length=.397 if j==7 else .461
            d=roll@d.normalized()
            stop=start+d*(length*size)
            if shadow and not iscloth and stop.z<floor+.41*size:
                stop.z=floor+.41*size
                stop=start+(stop-start).normalized()*length*size
            apply(o,(start+stop)*.5,along(stop-start),size,f)
            start=stop
