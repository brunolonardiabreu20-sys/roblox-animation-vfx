# Choreography. 145 matches frame 1.
def clamp(x):return min(max(x,0),1)
def ease(u):return u*u*(3-2*u)
def sample(f,keys,soft=1):
    if f<=keys[0][0]:return keys[0][1]
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if f<=b:
            t=(f-a)/(b-a);t=t*(1-soft)+ease(t)*soft
            return x+(y-x)*t
    return keys[-1][1]
def curve(f,*items,soft=1):
    return sample(f,[(a,V(b)) for a,*b in items],soft)
def arc(f,start,end):
    u=clamp((f-start)/(end-start));return 4*u*(1-u)
def pose(f):
    # Local design controls (degrees, studs)
    rise=2.38*arc(f,35,69)+.784*arc(f,100,123)
    hx,hz,lean,yaw=curve(f,(1,-1.44,1.98,3,-24),(11,-1.44,2.032,1,-25),(20,-1.57,1.81,8,-12),
        (30,-1.773,1.354,19,7),(32,-1.756,1.371,18,8),(36,-1.496,2.069,-6,2),(47,-1.11,1.886,-16,2),
        (56,-.674,1.827,-9,-9),(62,-.39,1.858,0,-20),(69,-.04,1.943,13,-37),(73,.118,1.312,33,-45),
        (76,.095,1.298,32,-44),(83,.015,1.528,20,-39),(91,-.047,1.629,17,-34),(98,-.114,1.402,17,-38),
        (102,-.237,1.97,2,-31),(112,-.92,1.998,-8,-17),(123,-1.431,1.987,2,-21),(128,-1.536,1.6,13,-20),
        (138,-1.44,1.979,3,-24),(145,-1.44,1.98,3,-24),soft=.77)
    hip=V((hx,0,hz+rise));chest=rxyz(0,lean,yaw)
    tilt,nod,pan=curve(f,(1,3,-5,-49),(14,-1,-9,-42),(25,-4,4,-39),(32,-6,9,-42),(39,-8,-13,-36),
        (51,6,-4,-42),(60,9,10,-38),(68,-4,15,-36),(74,-6,26,-37),(80,-4,14,-43),
        (90,2,1,-49),(98,4,7,-44),(108,-7,-8,-38),(119,-5,-6,-45),(128,-2,8,-47),(138,4,-5,-50),(145,3,-5,-49))
    face=hip+chest@V((0,0,1.43))+rxyz(0,lean*.58,yaw)@V((.07,0,.875))
    # A low hammer drags behind the load. It accelerates near contact.
    grip=hip+curve(f,(1,.131,-1.426,.471),(13,.083,-1.444,.567),(24,-.501,-1.34,.668),
        (32,-.89,-1.25,.692),(39,-1.34,-1.28,.7),(48,-1.081,-1.375,1.014),(58,-.894,-1.456,1.431),
        (63,-.29,-1.631,1.724),(67,.52,-1.683,2.01),(71,1.266,-1.451,.888),
        (77,1.17,-1.451,.686),(84,1.133,-1.38,.77),(91,1.163,-1.377,.729),(98,1.226,-1.44,.773),
        (103,1.34,-1.514,1.19),(109,.851,-1.814,1.633),(113,-.097,-1.727,1.526),
        (118,-.426,-1.594,.965),(128,.015,-1.49,.5),(136,.037,-1.427,.626),(145,.131,-1.426,.471),soft=.68)
    ang=sample(f,[(1,142),(13,137),(22,159),(32,197),(40,202),(49,176),(57,154),(61,140),
        (64,119),(66,97),(68,67),(70,28),(72,-24),(76,-24),(81,-13),(89,-18),(96,-22),
        (100,-16),(104,2),(107,38),(110,84),(114,132),(119,149),(129,155),(137,138),(145,142)],soft=.28)
    lock=V((1.25,-1.451,.985*cos(rad(24))+2.804*sin(rad(24))))
    grip=grip.lerp(lock,ease(clamp((f-69)/3))*ease(clamp((81-f)/5)))
    return hip,chest,face,rxyz(tilt,nod,pan),grip,rxyz(0,-ang,0),rise,ang
def solve(a,b,l,pole):
    u=(b-a).normalized()
    n=(V(pole)-u*u.dot(V(pole))).normalized()
    return (a+b)*.5+n*sqrt(max(.006,l*l-(b-a).length_squared*.25))
def segment(ob,a,b,f):
    delta=a-b;apply(ob,(a+b)*.5,along(delta),(1,1,delta.length),f)
group('04   /   Frame and contact shadows')
cd=bpy.data.cameras.new('Cinderfall • variable prime')
cam=link('CAM  /  Sunset',cd,root)
sc.camera=cam;cd.clip_end=200;cd.passepartout_alpha=1
shadow=mat('Penumbral plum','24162F')
core_shadow=mat('Umbra','160F27')
shadows=[cyl(n,(0,0,0),1,.003,m,48,p=root) for n,m in [('Soft shadow',shadow),('Shadow • core',core_shadow),('Hammer • shadow',shadow),('Boot • R',core_shadow),('Boot • L',core_shadow)]]
for f in range(1,146):
    hip,chest,face,headq,grip,toolq,rise,ang=pose(f)
    apply(body,hip,chest,f=f);apply(head,face,headq,f=f)
    apply(tool,grip,toolq,f=f)
    for i,(thigh,shin,boot,arm,cuff,fist) in limbs.items():
        t=ease(clamp((f-35)/34))-ease(clamp((f-100)/23))
        shift=-1.44+1.44*t
        leg=hip+chest@V((-.01,i*.355,.062))
        tuck=arc(f,35,69);back=arc(f,100,123)
        foot=V((shift+i*.576+.055, i*.495,.285+rise))
        if i<0:
            foot+=V((-.39*tuck+.173*back,-.056*tuck,.327*tuck+.497*back))
        else:
            foot+=V((.213*tuck+.19*back,.091*tuck,.786*tuck+.12*back))
        knee=solve(leg,foot,1.025,(1,.47*i,-.014))
        segment(thigh,leg,knee,f);segment(shin,knee,foot,f)
        apply(boot,foot,rxyz(4*tuck*i,-i*26*tuck+(18 if i<0 else 9)*back,i*14-17),f=f)
        shoulder=hip+chest@V((0,i*.797,1.052))
        if i==-1:
            hand=grip;handq=toolq
        else:
            hand=hip+curve(f,(1,1.25,.49,1),(14,1.204,.48,1.062),(31,1.44,.535,.591),(37,1.351,.551,1.044),
            (47,1.407,.513,1.42),(56,1.453,.646,1.331),(63,1.32,.93,.785),(70,1.017,1.28,.154),(74,.225,1.315,.192),
            (83,.848,1.014,.516),(97,1.01,.741,.592),(108,1.332,.677,1.194),(120,1.389,.754,.881),
            (128,1.287,.494,.631),(139,1.253,.49,1.02),(145,1.25,.49,1))
            handq=rxyz(6,-9-rise*6,-11)
        elbow=solve(shoulder,hand,.806,(-.55,i*.98,-.82))
        segment(arm,shoulder,elbow,f);segment(cuff,elbow,hand,f)
        apply(fist,hand,handq,f=f)
        a=1/(1+1.22*max(0,foot.z-.285))
        apply(shadows[3+(i>0)],(foot.x+.127,foot.y,.031),None,(.792*a,.521*a,1),f)
    wave=2*pi*(f-1)/144
    # Linked tail, carried from the hips in a delayed curl.
    start=hip+chest@V((-.286,.218,.232))
    for j,t in enumerate(tail):
        delayed=(f-j*1.1-1)%144+1
        drag=sample(delayed,[(1,-10),(17,-9),(33,28),(44,-17),(54,-37),(67,18),(74,48),(87,-9),(98,9),(111,-21),(124,24),(137,-10),(145,-10)])
        a=rad(-18+11.8*j+7.3*sin(2*wave-.57*j)+drag)
        d=V((-cos(a),.14+.09*cos(wave*2-.32*j),sin(a))).normalized()
        stop=start+d*(.397 if j==7 else .461)
        apply(t,(start+stop)*.5,along(d),f=f);start=stop
    start=hip+chest@V((-.65,.107,1.43))
    for j,t in enumerate(cloth):
        delayed=(f-j*1.32-1)%144+1
        turn=sample(delayed,[(1,13),(20,-9),(32,38),(39,-25),(57,2),(70,15),(75,29),(88,-12),(98,22),(107,-38),(123,37),(133,-6),(145,13)])
        a=rad(19+26*sin(.83*j-3*wave-1.2)+turn)
        d=V((-cos(a),-.19+.08*sin(wave*4-j*.29),sin(a))).normalized()
        stop=start+d*.382
        apply(t,(start+stop)*.5,along(d)@rxyz(0,0,9*cos(4*wave-.6*j)),f=f);start=stop
    hammer=grip+toolq@V((2.144,0,0))
    for j,h in enumerate([1,.62]):
        v=1/(1+rise*.149)
        apply(shadows[j],(hip.x-.165,0,.019+j*.005),None,(1.986*v*h,.977*v*h,1),f)
    v=clamp((3.5-hammer.z)*.4)+.001
    apply(shadows[2],(hammer.x,hammer.y,.027),None,(1.138*v,.871*v,1),f)
    # Ease in, pull back for the aerial silhouette, follow contact.
    cx,cz,span=curve(f,(1,-1.129,2.686,12.97),(20,-1.24,2.529,12.514),(31,-1.716,2.437,12.987),
        (44,-1.315,3.874,15.93),(55,-.873,4.491,16.69),(63,-.165,4.65,16.615),
        (68,.561,3.91,16.21),(72,.978,2.446,14.423),(83,1.089,2.509,14.83),
        (98,.685,2.587,13.115),(110,-.326,3.669,15.699),(126,-1.126,2.417,13.123),(145,-1.129,2.686,12.97))
    kick=clamp((83-f)/11)**2 if f>=72 else 0
    focus=V((cx+.153*kick*cos((f-72)*2.27),0,cz-.145*kick*cos((f-72)*2.37)))
    off=V((8,-20,3.1-.7*arc(f,35,69)+.51*arc(f,69,96)))
    apply(cam,focus+off,(-off).to_track_quat('-Z','Y'),f=f)
    cd.lens=36*off.length/span;cd.keyframe_insert(data_path='lens',frame=f)
for fr,n in [(1,'GUARD'),(30,'COIL'),(36,'LIFT'),(53,'HANG'),(65,'SWING'),(69,'PLANT'),(72,'IMPACT'),(77,'REBOUND'),(98,'GATHER'),(111,'RETURN'),(128,'SETTLE')]:
    sc.timeline_markers.new(n,frame=fr)



# Two quick blinks in the quiet beats. Keep a sliver of pupil for the lid.
for o in head.children:
    if o.name.startswith('Eye •'):
        z=o.location.z
        for f,s in [(1,1),(15,1),(17,.106),(18,.106),(20,1),(131,1),(133,.12),(135,1),(145,1)]:
            o.location.z=-.07+(z+.07)*s
            o.scale.z=s if 'pupil' in o.name else max(.001,s**3)
            o.keyframe_insert(data_path='location',frame=f,group='Blink')
            o.keyframe_insert(data_path='scale',frame=f,group='Blink')
