def flight(n):
    if n==3:juggle()
    elif n==5:bounce()
    else:rider()
def juggle():
    setup(4,'Koa • Hot egg')
    egg=ctrl('Saffron • Flight and roll')
    cream2=ink('Sugar shell','FFF5D6')
    shell=orb(egg,'Egg shell',(0,0,0),(.915,.915,1.19),cream2,24,18)
    for v in shell.data.vertices:
        v.co.x*=1-v.co.z*.252;v.co.y*=1-v.co.z*.252
    for j in range(9):
        t=2*pi*j/9
        orb(egg,'Pepper spots',(.417*cos(t),.417*sin(t),.093+.063*(j%2)),(.107,.108,.153 if j%2 else .204),flame if j%2 else gold,10,6)
    ring('Heat • enamel',.48,.04,.122,heat,-.122,egg,36)
    ring('Heat • rim',.47,.032,.041,gold,-.248,egg,36)
    for i in (0,1,2):
        pt=ctrl('Curl of steam',egg)
        b(pt,'Steam',(-.147+i*.144,0,.748+i*.048),(.031,.033,.159),white,.014,(0,18-12*i,0))
    q0=rxyz(0,0,-68.2)
    def palm(k,z):return q0@V((1.231,k*1.486,z))
    for i in range(0,96,24):
        marker(i+1,'Catch • '+('right' if i%48==0 else 'left'))
        marker(i+8,'Flick');marker(i+16,'Apex')
    for f in range(1,N+2):
        a=(f-1)%24;j=(f-1)//24;k=-1 if j%2==0 else 1
        phase=2*pi*(f-1)/48
        t=clamp((a-7)/17);x=-cos(pi*t)*k
        z=sample(a,[(0,2.765),(3,2.343),(6,2.692),(7,2.91),(12,2.144),(16,2.125),(20,2.453),(24,2.765)])
        waiting=sample(a,[(0,2.38),(5,2.116),(10,2.156),(16,2.627),(21,2.946),(24,2.765)])
        # Returns to its pre-catch height as the opposite hand receives.
        if a>15:z=sample(a,[(15,2.118),(20,2.257),(24,2.38)])
        paw=palm(k,z);other=palm(-k,waiting)
        hands=(paw,other) if k<0 else (other,paw)
        center=paw+V((0,0,.951))
        if a>7:
            center=palm(k,2.91).lerp(palm(-k,2.765),t)+q0@V((.832*4*t*(1-t),0,.951+(2.854+.147*(j%2))*4*t*(1-t)))
        apply(egg,center,q0@rxyz(360*t*k,0,0),f=f)
        for e,pt in enumerate([o for o in egg.children if o.type=='EMPTY']):
            u=((a+e*8)%24)/24
            apply(pt,(0,0,.332*u),None,.001+math.sin(u*pi)*clamp(1-5*t*(1-t)),f)
        lean=-k*math.cos(t*pi)
        lift=.175*math.sin(pi*t)-.155*arc(a,0,7)
        h=q0@V((0,-lean*.156,1.984+lift))
        feet=[q0@V((i*.14,i*.658,.285)) for i in (-1,1)]
        koa(f,h,torso=(-3*lean,1-lift*22,-68-lean*9),gaze=(6*lean,12-42*sin(pi*t),-68-lean*24),feet=feet,hands=hands,footrot=((0,0,-80),(0,0,-53)),handrot=((-8*lift,0,-71),(8*lift,0,-64)),tailwave=7*sin(phase),scarfwave=9*cos(phase),blink=1-.87*arc(a,1,5))
        camera(f,(0,0,3.365+.287*sin(pi*t)),13.236+1.251*sin(pi*t))


def bounce():
    setup(4,'Koa • Spring to the sky')
    net=ink('Trampoline • ocean','196687')
    piping=ink('Trampoline • aqua','2DCFC0')
    plum=ink('Shock absorbers','2D183F')
    z0=1.324
    cyl('Spring • footplate',(0,0,.068),3.026,.112,armor,64,bevel=.045)
    ring('Spring • foot binding',3.1,.186,.144,gold,.183,k=64)
    for j in range(12):
        a=2*pi*j/12
        x,y=2.864*cos(a),2.864*sin(a)
        cyl('Piston',(x,y,.707),.115,.998,brass,10)
        cyl('Shock',(x,y,.436),.18,.469,plum,10,bevel=.04)
        for z in (.526,.67,1.043):
            cyl('Shock • binding',(x,y,z),.193,.068,flame if z<.6 else gold,10)
        for w in range(3):
            cyl('Spring',(x,y,.747+.088*w),.152,.049,jade,10)
    for r,w,h,z,m in [(3.22,.64,.244,1.203,blue),(3.239,.58,.153,1.332,teal),(3.244,.055,.062,1.255,glow),(3.218,.536,.043,1.406,piping)]:
        ring('Trampoline • hoop',r,w,h,m,z,k=96)
    for j in range(12):
        a=pi*j/6
        ring('Hoop • yellow chevron',3.256,.599,.051,gold,1.427,k=4,start=a-.055,end=a+.055)
    pad=ctrl('Bed • depression')
    cyl('Landing spot',(0,0,-.036),1.44,.072,net,72,p=pad)
    ring('Pad • inlay',1.358,.069,.009,piping,.003,pad)
    ring('Pad • gold',1.198,.027,.008,lightgold,.004,pad)
    spring=ctrl('Bed • radial tension')
    # Annular canvas slopes to the moving centre, with constant outer radius.
    def sleeve(ri,ro,zi,zo,m):
        vs=[];fs=[]
        for i in range(72):
            a=2*pi*i/72
            for r,z in [(ri,zi),(ro,zo),(ro,zo-.032),(ri,zi-.032)]:
                vs.append((r*cos(a),r*sin(a),z))
        for j in range(72):
            for k in range(4):
                h=(k+1)%4;i=4*j;u=4*((j+1)%72)
                fs.append((i+k,i+h,u+h,u+k))
        mesh('Spring cloth',vs,fs,m,spring)
    sleeve(1.423,2.69,-1,0,net)
    shadow0=cyl('Koa • contact',(0,0,0),1,.002,mat('Pulse blue','11213B'),48)
    for a,b0 in ((9,23),(30,51),(59,88)):
        marker(a,'Launch');marker((a+b0)//2,'Apex');marker(b0,'Plant')
    for f in range(1,N+2):
        d=sample(f,[(1,0),(5,.168),(9,0),(23,0),(26,.354),(30,0),(51,0),(54,.573),(59,0),(88,0),(91,.889),(95,.06),(97,0)])
        bed=z0-d
        apply(pad,(0,0,bed),f=f);apply(spring,(0,0,z0),None,(1,1,d+.003),f)
        floats=[arc(f,a,b) for a,b in [(9,23),(30,51),(59,88)]]
        h=sum(v*(dt/24)**2*3.55 for v,dt in zip(floats,(14,21,29)))
        tuck=sum(v*r for v,r in zip(floats,(.23,.46,.693)))
        z=bed+h
        sit=sample(f,[(1,0),(5,.623),(9,-.106),(17,.088),(23,0),(26,.681),(30,-.122),(42,.163),(51,0),(54,.744),(59,-.112),(74,.29),(88,0),(91,.805),(97,.003)])
        A=sample(f,[(1,28),(5,-22),(10,71),(17,48),(23,23),(26,-27),(32,93),(40,76),(51,27),(54,-31),(60,115),(74,139),(86,46),(91,-28),(97,28)])
        arms=[];boots=[]
        for i in (-1,1):
            t=rad(A+i*7)
            arms.append((.49+.46*sin(t)-.16*d,i*(.989+1.27*sin(t)),z+2.88-sit-1.11*cos(t)))
            boots.append((i*(.236+.837*tuck),i*(.517+.57*tuck),z+.285+tuck*(.67+i*.41)))
        lag=sample(f,[(1,0),(7,13),(12,-19),(20,-1),(25,23),(32,-26),(44,0),(53,33),(63,-34),(74,-16),(83,22),(91,42),(97,0)])
        koa(f,(0,0,z+1.97-sit),torso=(8*tuck,4+sit*18-13*tuck,-36+8*sin(f*pi/24)),gaze=(8*tuck,3+sit*15-19*tuck,-55),feet=boots,hands=arms,footrot=((0,33*tuck,-43),(0,-29*tuck,-6)),handrot=((0,-A+47,-23),(0,-A+47,29)),shadow=False,scarfwave=lag,tailwave=lag*.86,blink=1-.85*max(arc(f,3,7),arc(f,52,56),arc(f,89,94)))
        v=1/(1+.35*h)
        apply(shadow0,(0,0,bed+.014),None,(1.17*v,.922*v,1),f)
        span=sample(f,[(1,14.343),(15,15.776),(26,14.674),(41,17.991),(54,15.374),(74,22.674),(88,16.465),(95,14.344),(97,14.343)])
        camera(f,(-.143,0,3.782+h*.467-d*.163),span,offset=(7,-20,4.384))


def rider():
    setup(8,'Koa and Nimbus • First flight')
    scales=ink('Nimbus • scales','175686')
    sky=ink('Nimbus • sky','2B9BB8')
    foam=ink('Nimbus • foam','94F9EC')
    navy=ink('Nimbus • shadow','1E2858')
    coral=ink('Nimbus • sail','EC5737')
    watermelon=ink('Nimbus • tip','FF9946')
    trim=ink('Nimbus • plates','FFF1B2')
    ride=ctrl('Nimbus • spine')
    helm=ctrl('Nimbus • helm',ride)
    snout=ctrl('Nimbus • jaw',helm)
    def shaft(p,n,a,d,width,m):
        delta=V(d)-V(a)
        ob=cyl(n,.5*(V(a)+V(d)),width,delta.length,m,8,p=p,bevel=.014)
        ob.rotation_mode='QUATERNION'
        ob.rotation_quaternion=delta.to_track_quat('Z','Y')
        return ob
    def fang(p,n,a,z,r,m,tip=.006):
        v=V(z)-V(a)
        points=[(R*cos(j*pi/4),R*sin(j*pi/4),h) for R,h in ((r,0),(tip,v.length)) for j in range(8)]
        ob=mesh(n,points,rimfaces(8),m,p,a)
        ob.rotation_mode='QUATERNION';ob.rotation_quaternion=v.to_track_quat('Z','Y')
        return ob
    b(ride,'Nimbus • chest',(-.21,0,0),(3.826,2.452,2.022),scales,.815,s=4)
    b(ride,'Nimbus • keel',(-.082,0,-.392),(3.524,2.21,1.462),foam,.674,s=4)
    b(ride,'Nimbus • collar',(1.18,0,.474),(1.826,2.115,1.812),sky,.61,s=4)
    for k in range(4):
        b(ride,'Nimbus • throat',(1.652+.113*k,0,.31*k-.146),(.847,1.635,.476),trim,.186,(0,10,0),3)
    for k in (-1,1):
        b(ride,'Saddle • apron',(-.064,k*.913,.468),(1.706,.688,1.336),red,.172,(-11*k,0,0))
        b(ride,'Saddle • brass',(-.064,k*1.039,.128),(1.782,.568,.142),gold,.047,(-11*k,0,0))
        b(ride,'Stirrup • strap',(.044,k*1.269,.276),(.189,.128,1.221),umber,.054)
        b(ride,'Stirrup • tread',(.342,k*1.386,.202),(.802,.508,.109),gold,.038)
        shaft(ride,'Grip',(.721,k*.606,1.216),(.816,k*.617,1.789),.084,brass)
        shaft(ride,'Grip • bar',(.816,k*.36,1.788),(.816,k*.843,1.788),.083,gold)
        b(ride,'Grip • cap',(.816,k*.863,1.788),(.22,.086,.226),glow,.037,(0,45,0))
    b(ride,'Seat',(-.166,0,1.056),(1.594,1.784,.458),umber,.213)
    b(ride,'Seat • bow',(-.784,0,1.223),(.426,1.826,.488),brass,.173)
    b(ride,'Seat • pad',(-.148,0,1.176),(1.36,1.518,.297),red,.111)
    # Face
    b(helm,'Dragon • head',(0,0,.16),(2.05,2.362,1.932),sky,.57,s=4)
    b(helm,'Dragon • mask',(.46,0,.195),(1.217,2.463,1.169),scales,.316,s=3)
    b(helm,'Dragon • muzzle',(1.078,0,-.14),(1.346,1.989,.883),foam,.326,s=3)
    b(snout,'Dragon • chin',(.558,0,0),(1.706,1.773,.436),trim,.202,s=3)
    b(snout,'Dragon • mouth',(.521,0,.196),(1.656,1.591,.139),umber,.066)
    for i in (-1,1):
        b(helm,'Nostril',(1.582,i*.534,.207),(.3,.23,.124),navy,.055,(0,25,i*11))
        b(helm,'Eye • obsidian',(.839,i*1.012,.319),(.637,.456,.603),dark,.159,(-6*i,5,18*i),3)
        b(helm,'Eye • honey',(.996,i*1.157,.241),(.276,.211,.309),gold,.085,(0,0,20*i))
        b(helm,'Eye • white',(1.076,i*1.153,.393),(.156,.177,.134),white,.056)
        b(helm,'Brow',(.508,i*.984,.659),(1.312,.577,.32),sky,.141,(0,16,7*i))
        fang(helm,'Tooth',(1.321,i*.81,-.381),(1.256,i*.826,-.858),.143,white)
        fang(helm,'Horn • base',(-.529,.711*i,.764),(-1.074,.984*i,1.607),.337,trim,.197)
        fang(helm,'Horn • end',(-1.057,.98*i,1.581),(-1.565,i*1.141,1.817),.212,gold)
        fang(helm,'Spine • gill',(-.421,1.01*i,.126),(-1.661,1.52*i,.471),.368,foam)
        fang(helm,'Spine • gill',(-.418,1.003*i,-.217),(-1.448,1.4*i,-.351),.262,sky)
    b(helm,'Forehead • brass',(.793,0,.862),(.28,.691,.704),gold,.093,(45,-26,0))
    b(helm,'Forehead • cut gem',(.921,0,.92),(.207,.457,.435),glow,.077,(45,-26,0))
    # Armoured tail and the four springing legs
    whip=[]
    for j in range(10):
        t=ctrl(f'Nimbus • tail {j+1}',ride);whip.append(t)
        r=.94-.062*j
        b(t,'Plume',(.0,0,.0),(.85,r*1.35,r*1.26),scales if j%2 else sky,min(.3,r*.49),s=3)
        fang(t,'Fin',(0,0,.44*r),(-.38,0,1.07*r),.224*r,watermelon if j%2 else coral)
        if j==9:
            b(t,'Flare',(-.645,0,.03),(1.085,.229,.568),gold,.106,(0,36,0))
            b(t,'Flare',(-.754,0,.479),(.673,.192,.396),coral,.076,(0,49,0))
    legs=[]
    for i in (-1,1):
        for j in (-1,1):
            limb=ctrl('Nimbus • thigh',ride);ankle=ctrl('Nimbus • claw',ride)
            legs.append((i,j,limb,ankle))
            b(limb,'Shin',(0,0,0),(.801,.773,1.3),scales,.293,s=3)
            b(limb,'Torc',(0,0,-.21),(.865,.784,.181),gold,.064)
            b(ankle,'Paw',(.06,0,0),(1.134,.81,.604),navy,.223,s=3)
            for r in (-1,0,1):
                fang(ankle,'Talon',(.404,.233*r,-.015),(.889-.106*abs(r),.27*r,-.255),.148,trim)
    wings=[]
    for s in (-1,1):
        w=ctrl('Nimbus • wing root',ride);fore=ctrl('Nimbus • outer span',w)
        wings.append((s,w,fore))
        # two spans with solid scalloped membrane panels, articulated at the wrist
        def fan(parent,pts,anchor):
            contour=pts[:]
            if sum(a*d-b0*c for (a,b0),(c,d) in zip(contour,contour[1:]+contour[:1]))<0:contour=contour[::-1]
            verts=[(x,s*y,z) for z in (-.053,.053) for x,y in contour]
            faces=rimfaces(len(contour))
            if s<0:faces=[tuple(reversed(face)) for face in faces]
            mesh('Nimbus • wing membrane',verts,faces,coral,parent,bevel=.036)
            for j,pt in enumerate(pts):
                if j%2==1 and j>1:
                    shaft(parent,'Wing • rib',(anchor[0],s*anchor[1],.0),(pt[0],pt[1]*s,.008),.082 if j>1 else .125,scales if j==1 else watermelon)
        fan(w,[(0,0),(-.257,2.756),(-1.21,2.151),(-2.747,2.558),(-2.068,1.42),(-2.61,.172)],(0,0))
        fan(fore,[(0,0),(-1.666,3.661),(-2.224,2.616),(-3.593,2.248),(-2.719,1.212),(-3.561,.869),(-2.987,.42),(-2.473,-.199),(-1.036,-.572)],(0,0))
        orb(w,'Wing • joint',(-.257,2.755*s,0),(.565,.47,.514),gold)
        fang(w,'Wing • spike',(-.219,2.777*s,0),(.283,3.279*s,.266),.17,trim)
        shaft(w,'Wing • leading edge',(0,0,0),(-.257,2.756*s,0),.184,scales)
        shaft(fore,'Wing • silk',(.006,.008*s,0),(-1.666,3.661*s,0),.152,sky)
    shade2=cyl('Nimbus • shadow',(0,0,.044),1,.011,mat('Backdrop shadow','21142E'),56)
    for f,s in [(1,'Approach'),(29,'Grip'),(44,'Stirrup'),(63,'Swing over'),(75,'Lock in'),(91,'Spread'),(102,'Crouch'),(114,'Launch'),(143,'Bank'),(179,'Glide')]:marker(f,s)
    for f in range(1,N+2):
        run=ease(clamp((f-105)/88));up=ease(clamp((f-108)/43))
        flap=clamp((f-99)/12)*math.sin(2*pi*(f-100)/30)
        fly=ease(clamp((f-108)/22))
        dz=sample(f,[(1,1.977),(15,2.076),(31,1.714),(57,1.603),(75,1.651),(88,2.11),(103,1.531),(110,2.093),(124,4.193),(142,5.3),(165,5.67),(193,6.713)],soft=.71)
        profile=V((-1.06+5.94*run,0,dz+.338*fly*math.sin(2*pi*(f-109)/30)))
        apply(ride,profile,f=f)
        nod=sample(f,[(1,5),(16,0),(41,9),(74,-6),(86,-14),(102,18),(118,-15),(154,5),(193,-5)])
        apply(helm,(2.244,0,1.12-.014*nod),rxyz(4*sin(f/19),nod,-31+8*fly),f=f)
        apply(snout,(.282,0,-.597),rxyz(0,4+18*arc(f,101,128),0),f=f)
        apply(shade2,(profile.x,0,.05),None,(3.421-2.798*up,1.59-1.2*up,.6),f)
        for i,j,limb,ankle in legs:
            a=V((1.17*j-.159,1.016*i,-.25))
            end=V((1.238*j-.131-.68*fly,i*1.119,.302-profile.z)).lerp(V((1.142*j-.546+.133*flap,i*1.051,-1.255+.147*flap)),fly)
            apply(ankle,end,rxyz(0,28*fly,12*i),f=f)
            apply(limb,(a+end)*.5,along(a-end),(1,1,(a-end).length),f)
        end=V((-1.873,0,-.009))
        for j,t in enumerate(whip):
            angle=-11+3*j+11*sin(.71*j-.085*f)-15*fly
            q=rxyz(0,angle,12*sin(.494*j-.072*f))
            d=q@V((-.487,0,0))
            apply(t,end+d*.5,q,f=f);end+=d
        for s,w,fore in wings:
            fold=sample(f,[(1,81),(29,74),(75,67),(87,35),(98,0),(193,0)])
            a=sample(f,[(1,33),(30,19),(68,28),(92,53),(102,65),(114,-14),(126,54),(135,25),(193,26)])
            a+=clamp((f-123)/15)*32*sin((f-119)*pi/15)
            apply(w,(-1.325,.845*s,.408),rxyz(s*a,-3,s*(fold*.49+5)),f=f)
            apply(fore,(-.257,2.756*s,0),rxyz(-s*(fold*.83+10+11*flap),0,s*fold*.74),f=f)
        # Hard keys enter the saddle. The hands and stirrups share the dragon's local space.
        base0=curve(f,(1,-1.087,-3.83,1.224),(15,-.591,-2.628,1.301),(29,-.386,-2.003,1.487),
          (40,-.209,-1.851,1.391),(49,-.193,-1.564,1.555),(58,-.117,-.733,1.762),
          (68,-.142,-.121,1.71),(75,-.164,0,1.488),(193,-.164,0,1.488))
        base0.z-=min(1,max(0,(49-f)/8))*profile.z
        hip=profile+base0
        grip=V((.816,-.623,1.789));other=V((.816,.623,1.789))
        near=(hip+V((.692,.116,.416))).lerp(profile+V((.396,-1.237,.786)),ease(clamp((f-14)/15))).lerp(profile+grip,ease(clamp((f-39)/12)))
        far=(hip+V((-.222,.618,.629))).lerp(profile+V((.389,-.377,1.743)),ease(clamp((f-25)/15))).lerp(profile+other,ease(clamp((f-43)/21)))
        ft1=curve(f,(1,-.73,-4.061,.19),(11,-.73,-4.061,.19),(17,-.31,-3.123,.65),(24,.038,-2.491,.191),(30,.038,-2.491,.191),
            (39,.356,-1.651,2.053),(44,.342,-1.36,1.655))
        ft1+=V((profile.x,0,0));ft1=ft1.lerp(profile+V((.342,-1.386,.441)),ease(clamp((f-38)/6)))
        ft2=curve(f,(1,-1.44,-3.52,.19),(8,-1.119,-2.915,.538),(14,-.87,-2.204,.19),(31,-.87,-2.204,.19),
            (36,-.618,-1.889,.432),(41,-.612,-1.775,.19),(45,-.612,-1.775,.19),
            (53,-.996,-1.75,2.381),(59,-.949,-.279,3.013),(64,-.758,1.457,2.989),(68,.271,1.495,2.374),(74,.342,1.36,1.653))
        ft2+=V((profile.x,0,0));ft2=ft2.lerp(profile+V((.342,1.386,.441)),ease(clamp((f-67)/7)))
        yaw=sample(f,[(1,31),(33,43),(55,32),(72,-16),(193,-16)])
        lean=sample(f,[(1,7),(27,24),(41,8),(53,26),(75,4),(95,3),(106,22),(118,-4),(151,14),(193,11)])
        koa(f,hip,torso=(0,lean,yaw),gaze=(2*flap,lean*.59,-38+52*(1-ease(clamp(f/68)))),feet=(ft1,ft2),hands=(near,far),
             footrot=((0,0,yaw-3),(0,40*arc(f,48,66),yaw+6)),handrot=((0,0,4),(0,0,-4)),shadow=False,tailwave=13-18*up,scarfwave=20+11*flap,size=.656)
        # Stop the saddle contact moving with the torso as it leans into flight.
        if f>=75:
            saddle=rxyz(0,4,-16)
            for i,foot in ((-1,ft1),(1,ft2)):
                a=hip+.656*(saddle@V((-.01,i*.355,.062)))
                knee=solve(a,foot,1.025*.656,saddle@V((1,.42*i,-.014)))
                for ob,A,B in [(limbs[i][0],a,knee),(limbs[i][1],knee,foot)]:
                    apply(ob,(A+B)*.5,along(A-B,saddle@V((0,1,0))),(.656,.656,(A-B).length),f)
        span=sample(f,[(1,16.351),(37,15.095),(57,16.836),(72,15.793),(98,20.96),(131,22.641),(170,21.58),(193,21.121)])
        camera(f,(profile.x-.134,-1.277*(1-clamp(f/72)),3.017+.937*(profile.z-1.716)),span,offset=(6+1.9*up,-20,4.866-1.717*up))
