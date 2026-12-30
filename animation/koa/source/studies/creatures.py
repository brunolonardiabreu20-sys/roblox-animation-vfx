# Koa’s companions  |  Four performance studies
def creatures(n):
    setup({1:4,4:4,9:5,15:8}[n],{1:'Biscuit • Look before you leap',4:'Pepper • Five more minutes',9:'Pip • The long pause',15:'Sol • Dawn guardian'}[n],hero=n==15)
    # palette shared by the hatchlings
    peach=ink('Watermelon','FE7370')
    sugar=ink('Sugar','FFF2C8')
    minty=ink('Pistachio','93EB55')
    sky=ink('Glacial','66E4FF')
    aub=ink('Boysenberry','5B348B')
    iris=ink('Iris','9662EB')
    plumshade=mat('Plum • contact','201735')
    def sh(name,x=0,y=0,z=.022):
        return cyl(name,(x,y,z),1,.005,plumshade,48)
    def portrait(p,at,dims,m):
        # Rounded rectangular orbital masks, amber catchlight and paired pupils.
        x,y,z=at
        eyes=[]
        for i in (-1,1):
            eye=ctrl('Lid • blink',p)
            eye.location=(x,y*i,z)
            eye.scale=(dims,)*3
            b(eye,'Lid • deep indigo',(0,0,0),(.215,.438,.607),dark,.102,s=4)
            b(eye,'Iris • horizon',(.116,0,-.177),(.043,.266,.115),m,.019)
            b(eye,'Iris • star',(.116,-.075,.127),(.033,.146,.155),white,.015)
            b(eye,'Iris • glimmer',(.116,.075,-.03),(.034,.067,.061),white,.013)
            eyes.append(eye)
        return lambda f,v:[apply(o,scale=(dims,dims,dims*v),f=f) for o in eyes]
    def motes(parent,count,t0,duration,r,h,shade):
        # Little diamond flashes, animated independently of the body silhouette.
        dots=[]
        for j in range(count):
            a=2*pi*j/count
            obj=b(parent,'Gold dust',(0,0,0),(.093,.093,.17),shade,.031,(20,0,33))
            start=t0+j%4
            for t in (1,start,start+3,start+duration*.6,start+duration,start+duration+1):
                u=clamp((t-start)/duration)
                s=.001+sin(u*pi)
                apply(obj,(r*cos(a)*(.32+.68*u),r*sin(a)*(.32+.68*u),h*(1.7-.06*(j%6))*u*(1-u)),rxyz(0,90-180*u,24),s,round(t))
    def sill(f,*keys):
        return sample(f,keys)
    if n==1:
        # A cloud bunny spots a falling carrot. Gaze is intentionally delayed behind hearing.
        snow=ink('Periwinkle','BAAEFF')
        vanilla=ink('Silky white','FFF5EE')
        bunny=ctrl('Biscuit • leap')
        torso=ctrl('Biscuit • breathe',bunny)
        b(torso,'Cotton body',(0,0,0),(2.05,1.54,1.49),snow,.51,s=4)
        b(torso,'Bib',(.49,0,-.16),(1.25,1.46,1.193),vanilla,.445,s=4)
        b(torso,'Bow • silk',(.665,0,.25),(1.18,1.655,.371),jade,.164,s=3)
        b(torso,'Bow • knot',(.788,-.756,.121),(.4,.272,.47),gold,.085,(0,45,0))
        pom=ctrl('Biscuit • bobtail',torso)
        b(pom,'Cotton tail',(0,0,0),(.811,.833,.86),vanilla,.352,s=4)
        skull=ctrl('Biscuit • listen',bunny)
        b(skull,'Pillow cheeks',(0,0,0),(1.699,2.22,1.776),vanilla,.474,s=4)
        b(skull,'Cap',(-.226,0,.43),(1.312,2.134,1.036),snow,.391,s=4)
        blink=portrait(skull,(.819,.527,-.021),1,iris)
        ears=[];paws=[]
        for i in (-1,1):
            e=ctrl('Biscuit • pinna',skull)
            e.location=(-.24,i*.63,.561)
            b(e,'Pinna • plush',(0,0,.803),(.48,.672,1.782),snow,.23,s=4)
            b(e,'Pinna • rose',(.217,0,.812),(.107,.398,1.31),peach,.052,s=3)
            b(e,'Pinna • down',(.17,0,.212),(.235,.492,.299),vanilla,.109)
            b(skull,'Brow',(.833,.537*i,.39),(.146,.334,.104),aub,.044,(11*i,0,0))
            b(skull,'Blush',(.754,.804*i,-.319),(.1,.291,.137),peach,.045,(8*i,0,-9*i))
            b(skull,'Muzzle',(.886,.166*i,-.337),(.356,.42,.35),sugar,.156,s=3)
            ears.append(e)
            for j in (-1,1):
                p=ctrl('Biscuit • paw',bunny)
                b(p,'Paw • sock',(0,0,.156),(.61,.521,.66),snow,.203)
                b(p,'Marshmallow toe',(.115,0,0),(.722,.56,.465),vanilla,.166,s=3)
                joint=ctrl('Biscuit • hock',bunny)
                b(joint,'Hock',(0,0,0),(.48,.47,1.19),snow,.176,s=3)
                paws.append((p,i,j,joint))
        b(skull,'Nose • berry',(.992,0,-.237),(.204,.248,.166),rust,.069)
        b(skull,'Incisor',(.981,0,-.529),(.114,.234,.199),white,.036)
        snack=ctrl('Carrot • drop and bite')
        def rootveg(r,name,m,angles,off,h,w):
            e=ctrl(name,r);apply(e,off,rxyz(*angles))
            vs=[(rr*cos(2*pi*j/8),rr*sin(2*pi*j/8),z) for z,rr in [(-.5*h,.2*w),(.5*h,w)] for j in range(8)]
            mesh(name,vs,rimfaces(8),m,e,bevel=.034)
        rootveg(snack,'Carrot',fire,(0,0,0),(0,0,0),1.12,.32)
        for j in (-1,0,1):
            rootveg(snack,'Leaf',minty if not j else jade,(j*29,-7,0),(0,-.182*j,.762),.536,.121)
        for j in range(3):
            cyl('Stripe',(0,0,-.26+.265*j),.13+.068*j,.058,gold,8,p=snack)
        shade=sh('Biscuit • shadow')
        crumbs=ctrl('Carrot • crumbs');crumbs.location=(2.31,-.36,.722)
        motes(crumbs,10,67,16,1.1,2,gold)
        for k,label in [(10,'Ears'),(17,'Look'),(33,'Load'),(38,'Pounce'),(55,'Catch'),(68,'Munch')]:marker(k,label)
        for f in range(1,N+2):
            u=clamp((f-37)/18);fly=arc(f,37,55)
            crunch=sin((f-60)*pi/6)**2*clamp((f-60)*.3)*clamp((88-f)*.28)
            x=-2.685+3.618*u**1.05
            squat=sill(f,(1,0),(26,0),(34,1),(39,0),(51,0),(57,1),(63,0))
            rise=1.333*fly
            pitch=sill(f,(1,0),(27,0),(34,8),(40,-16),(45,-5),(52,24),(55,11),(62,2),(76,0))
            apply(bunny,(x,0,rise),rxyz(0,0,-5),f=f)
            apply(torso,(0,0,.997-.285*squat+.045*sin(f*.26)),rxyz(0,pitch,0),(1+.15*squat,1+.05*squat,1-.17*squat),f)
            apply(pom,(-1.147,0,.296+.111*sin(f*.45)),rxyz(0,19*sin(f*.41),0),f=f)
            for p,i,j,joint in paws:
                tip=V((j*(.64+.676*fly)+.127*squat,j*.02+i*.568,.234+(.21-.119*j)*fly))
                apply(p,tip,rxyz(0,j*34*fly,0),f=f)
                shoulder=V((.596*j,i*.501,.912-.27*squat-.134*j*fly))
                segment(joint,shoulder,tip,f)
            yaw=sill(f,(1,-83),(16,-81),(22,-8),(27,-19),(37,-16),(50,-21),(61,-21),(72,-45),(96,-52))
            nod=sill(f,(1,0),(16,-4),(24,27),(29,20),(35,23),(43,7),(52,22),(55,31),(58,33),(65,12),(81,-6),(97,-4))
            mouth=V((.67+.127*squat,.04,1.798-.38*squat+.041*sin(.26*f)-.119*crunch))
            rot=rxyz(5*sin(f*.22),nod+crunch*5,yaw)
            apply(skull,mouth,rot,f=f)
            blink(f,sill(f,(1,.76),(8,.78),(11,1.18),(25,1),(51,1),(55,.08),(58,1),(74,1),(78,.12),(86,.15),(90,1),(97,1)))
            for i,e in enumerate(ears):
                pitch_e=sill(f-i*2,(1,-70),(9,-69),(13,11),(17,-7),(26,-4),(36,-42),(47,-62),(58,-25),(66,4),(72,-14),(96,-9))
                apply(e,rot=rxyz((1-2*i)*(18+6*sin(.42*f)),pitch_e,0),f=f)
            grip=V((x,0,rise))+rxyz(0,0,-5)@(mouth+rot@V((1.109,0,-.516)))
            carrot=V((2.477,-.408,.304+4.213*(1-clamp((f-5)/16)**2)+.478*arc(f,21,30)+.17*arc(f,30,36)))
            mix=ease(clamp((f-53)/6))
            carrot=carrot.lerp(grip,mix)
            bite=sill(f,(1,1),(59,1),(66,.87),(69,.62),(74,.54),(78,.284),(82,.002))
            apply(snack,carrot,rxyz(-32+23*mix,82+4*mix+27*arc(f,21,30),24-f*.48),bite,f)
            apply(shade,(x+.132,0,.025),None,(1.657-.377*fly,.882-.19*fly,1),f)
            camera(f,(-.52+1.51*ease(clamp((f-34)/41)),0,2.17+.299*fly),10.674-1.58*ease(clamp((f-55)/25)))
        return

    if n==4:
        # Nasal bubble + swaying tail. Every animated channel repeats at 97.
        bluefin=ink('Blueberry','3653A3')
        lilac=ink('Lavender','B99DFF')
        deep=ink('Emerald','048689')
        melon=ink('Dragon • green','29C4AF')
        floater=mat('Soap • ocean','69D1FF')
        def cushion(label,rad_,depth,z,m):
            o=cyl(label,(0,0,z),rad_,depth,m,48,bevel=min(.167,depth*.46));o.scale.y=.73
        cushion('Pouffe • base',2.47,.51,.255,aub)
        cushion('Pouffe • seam',2.53,.07,.302,gold)
        cushion('Pouffe • velvet',2.42,.39,.483,iris)
        cushion('Pouffe • quilt',2.191,.163,.621,lilac)
        for j in range(22):
            a=j*2*pi/22
            b(None,'Pouffe • rivet',(2.452*cos(a),1.796*sin(a),.443),(.129,.11,.111),lightgold,.036,(0,0,360*j/22))
        cushion('Nap • contact',1.612,.012,.707,plumshade)
        bean=ctrl('Pepper • breath')
        b(bean,'Body • scales',(0,0,0),(2.094,1.96,1.931),deep,.739,s=4)
        for j in range(3):
            b(bean,'Belly • bands',(.665+j*.093,0,-.63+.388*j),(.637,1.53-.1*j,.51),[cream,sugar,lightgold][j],.222,s=4)
        skull=ctrl('Pepper • droop')
        b(skull,'Head • scales',(0,0,0),(1.975,2.372,1.894),melon,.538,s=4)
        b(skull,'Head • jaw',(.67,0,-.583),(1.374,1.791,.645),sugar,.311,s=4)
        b(skull,'Head • muzzle',(.986,0,-.297),(.988,1.664,.716),minty,.334,s=4)
        blink=portrait(skull,(.897,.641,.133),.9,gold)
        wings=[]
        for side in (-1,1):
            b(skull,'Nostril',(1.446,side*.358,-.218),(.097,.137,.126),deep,.038)
            b(skull,'Cheek • dot',(.702,side*1.066,-.176),(.305,.108,.155),peach,.052,(0,0,-side*42))
            b(skull,'Horn • root',(-.29,.761*side,.851),(.563,.509,.686),gold,.128,(-23*side,-21,0))
            b(skull,'Horn • point',(-.499,.987*side,1.147),(.308,.293,.632),lightgold,.113,(-31*side,-39,0))
            b(skull,'Ear',(-.503,1.192*side,.226),(.515,.731,.455),deep,.154,(19*side,-14,-21*side))
            b(skull,'Brow',(.963,.561*side,.527),(.168,.518,.121),deep,.056,(12*side,0,-6*side))
            b(None,'Toes • foot',(.11,side*.916,.986),(1.141,.713,.558),melon,.269,(0,0,side*18),4)
            for k in (-1,0,1):
                b(None,'Toes • claw',(.636-k*side*.049,side*1.078+k*.171,.926),(.379,.163,.158),sugar,.069)
            wing=ctrl('Pepper • membrane',bean)
            wing.location=(-.426,.691*side,.398);wings.append((side,wing))
            shape('Wing • trailing edge',[(side*y,z) for y,z in [(-.1,-.14),(.063,.875),(1.02,1.476),(1.641,.531),(1.069,.617),(.966,.054),(.586,.256),(.22,-.197)]],0,.207,bluefin,wing,.065)
            shape('Wing • silk',[(side*y,z) for y,z in [(.127,.116),(.163,.771),(.939,1.275),(1.417,.724),(1.027,.791),(.877,.292),(.552,.421)]],.112,.064,iris,wing,.022)
            orb(wing,'Wing • pearl',(0,.984*side,1.341),(.307,.307,.307),gold)
            b(bean,'Arm • mitten',(.89,.743*side,-.059),(.772,.561,.686),melon,.244,(0,18,side*-21))
        for j in range(3):
            b(skull,'Spine • coral',(.404-j*.396,0,.888),(.513,.246+j*.015,.527),gold if j==0 else flame,.089,(0,45,0))
        train=[]
        for j in range(7):
            l=ctrl('Pepper • tail %d'%j)
            w=.756-.071*j
            b(l,'Tail • scale',(0,0,0),(w,w,.685),deep if j%2 else melon,w*.365,s=3)
            b(l,'Tail • spine',(w*.445,0,.029),(.275,.16,.252),gold,.038,(0,45,0))
            if j==6:
                b(l,'Tail • blaze',(0,0,.522),(.571,.372,.772),flame,.147,(0,-17,0))
                b(l,'Tail • tip',(-.141,0,.861),(.268,.217,.475),gold,.087,(0,-27,0))
                b(l,'Tail • light',(.081,-.196,.461),(.288,.127,.431),flash,.054,(0,-14,0))
            train.append(l)
        bubble=ctrl('Pepper • soap')
        orb(bubble,'Bubble',(0,0,0),(1.1,1.1,1.1),floater,20,12)
        b(bubble,'Bubble • gleam',(.086,-.439,.287),(.312,.108,.087),white,.041,(-24,-30,0))
        b(bubble,'Bubble • gleam',(-.083,-.511,.127),(.086,.089,.084),white,.038)
        glowring=ring('Bubble • corona',.562,.046,.057,white,p=bubble,k=44)
        glowring.rotation_euler=(rad(81),0,rad(21))
        for j in range(3):
            zed=ctrl('Pepper • snooze')
            for zz in (-.202,.202):
                b(zed,'Z',(0,0,zz),(.463,.078,.085),white,.036)
            b(zed,'Z',(0,0,0),(.512,.071,.09),white,.03,(0,44,0))
            for f in range(1,N+2):
                u=clamp((f-(2+j*11))/32)
                apply(zed,(1.889+u*.737,0,3.665+u*1.036),rxyz(0,10-34*u,21),.001+sin(u*pi)*(.965-.08*j),f)
        sparks=ctrl('Pepper • bubble pop');sparks.location=(1.714,-1.706,1.245)
        motes(sparks,11,59,12,1.05,3,white)
        for k,label in ((1,'Inhale'),(16,'Nod'),(39,'Slump'),(59,'Pop'),(63,'Wide awake'),(92,'Exhale')):marker(k,label)
        for f in range(1,N+2):
            w=(f-1)*2*pi/N
            puff=sin(w*2-.6)
            startle=sill(f,(1,0),(58,0),(64,1),(71,.323),(76,.47),(86,0))
            nod=sill(f,(1,.2),(6,.193),(15,.659),(21,.237),(26,.286),(36,.721),(41,.437),(51,.816),(57,1),(60,.983),(64,-.256),(71,.073),(79,.016),(88,.17),(97,.2))
            press=1+.027*puff-.076*nod+.084*startle
            apply(bean,(-.265,0,.698+.943*press),rxyz(0,nod*7,-34),(1.01,1.04-.047*puff,press),f)
            q=rxyz(3+5*nod,30*nod-11*startle,-43+7*sin(w)-11*startle)
            z=V((.397+.387*nod,-.112-.206*nod,3.021-.641*nod+.199*startle+.053*puff))
            apply(skull,z,q,f=f)
            for i,e in wings:
                diff=sill(f-(i+1),(1,0),(60,0),(65,42),(74,-4),(81,8),(89,0))
                apply(e,rot=rxyz((17+.041*nod+diff)*i,0,(42+14*nod-.456*diff)*i-28),f=f)
            blink(f,sill(f,(1,.163),(7,.166),(15,.093),(23,.463),(32,.108),(48,.09),(59,.081),(62,1.165),(68,1),(78,1),(81,.083),(84,.775),(92,.239),(97,.163)))
            base=V((-1.019,.254,1.184))
            for j,t in enumerate(train):
                whip=sill(f-j*.88,(1,0),(59,0),(65,26),(72,-14),(77,7),(88,0))
                angle=rad(-7+17*j+5*sin(2*w-j*.61)+whip)
                d=V((-cos(angle),-.248,sin(angle))).normalized()
                tip=base+d*.348
                apply(t,(base+tip)*.5,along(d),f=f);base=tip
            bubblesize=sill(f,(1,.049),(9,.231),(17,.428),(23,.084),(39,.498),(43,.294),(58,1.177),(59,1.2),(60,.001),(90,.001),(97,.049))
            apply(bubble,z+q@V((1.443+.442*bubblesize,-.317,-.21)),None,bubblesize,f)
            camera(f,(-.052,0,2.321+.158*startle),9.945+.63*startle)
        return


    # The brothers Pip and Sol share a nest, an eggshell and a family resemblance.
    elder = n==15
    egg=ctrl('Speckle • rocker')
    lid=ctrl('Speckle • top',egg)
    basehalf=ctrl('Speckle • base',egg)
    shellmat=ink('Ivory • shell','FFEBD5') if not elder else ink('Cerulean • shell','4683F0')
    trim=ink('Speckle • jasper','00BBB0') if not elder else lightgold
    count=24
    def ringrow(radius,z,j):
        a=j*2*pi/count
        return (radius*cos(a),radius*sin(a),z+(.216*(-1)**j if abs(z)<.2 else 0))
    for half,sgn,rings in [(basehalf,-1,[(1.75,.012),(1.70,-.454),(1.551,-.938),(1.321,-1.351),(.861,-1.769),(.534,-1.886)]),(lid,1,[(1.75,.012),(1.668,.499),(1.51,1.035),(1.217,1.575),(.832,2.031),(.382,2.279)])]:
        # Watertight, hollow shell. Double zigzag cut is exposed when the halves separate.
        verts=[]
        for radius,z in rings+[(radius-.104,z-.13*sgn*(k/5)) for k,(radius,z) in reversed(list(enumerate(rings)))]:
            verts.extend(ringrow(radius,z,j) for j in range(count))
        fs=[]
        for a in range(len(rings)*2):
            if a==len(rings)-1:continue
            bidx=(a+1)%(len(rings)*2)
            for j in range(count):
                k=(j+1)%count
                fs.append((a*count+j,a*count+k,bidx*count+k,bidx*count+j))
        fs.extend([tuple((len(rings)-1)*count+j for j in range(count)),tuple(len(rings)*count+j for j in reversed(range(count)))])
        if sgn<0:fs=[row[::-1] for row in fs]
        mesh('Porcelain • %s'%('lid' if sgn>0 else 'cup'),verts,fs,shellmat,half)
        for j in range(10):
            a=j*2*pi/10
            xyz=lambda r,z:(r*cos(a),r*sin(a),z)
            b(half,'Pattern • lozenge',xyz(1.572,.853*sgn),(.069,.379,.379),trim,.028,(45,sgn*16,36*j))
            b(half,'Pattern • pin',xyz(1.67,.539*sgn),(.078,.118,.118),gold,.021,(45,sgn*16,36*j))
        ring('Filigree',1.488 if sgn==1 else 1.474,.101,.102,gold,z=1.132*sgn,p=half,k=48)
        ring('Filigree • pale',1.512 if sgn==1 else 1.513,.053,.031,lightgold,z=1.064*sgn,p=half,k=48)
    for j in range(5):
        a=(j*-12-33)*pi/180
        b(lid,'Shell • gleam',(1.246*cos(a),1.246*sin(a),1.581),(.075,.189,.302),white,.03,(0,27,-12*j-33))
    crack=ctrl('Crack • dawn',egg)
    seam=[V(ringrow(1.759,.012,j)) for j in range(count)]
    for j in range(count):
        p,q=seam[j],seam[(j+1)%count]
        out=cyl('Crack • glint',(p+q)*.5,.029,(q-p).length+.039,flash if elder else brass,6,p=crack)
        apply(out,rot=along(q-p))
        start=9+abs(j-18)%6 if elder else 26+abs(j-18)
        end=25 if elder else 68
        for ff,vv in [(1,.001),(start-1,.001),(start,1.1),(end,1.1),(end+1,.001)]:
            apply(out,scale=(vv,vv,vv),f=ff)
    # Pip’s plumage grows into Sol’s crest and pinions.
    chick=ctrl('Sol • heart' if elder else 'Pip • tumble')
    chickbody=ctrl('Bird • chest',chick)
    headpiece=ctrl('Bird • gaze',chick)
    b(chickbody,'Sun • chest',(0,0,0),(1.04,1.31,1.006),gold,.382,s=4)
    b(chickbody,'Sun • down',(.356,0,-.066),(.497,.96,.777),sugar,.23,s=3)
    b(headpiece,'Sun • crown',(0,0,0),(1.378,1.752,1.42),lightgold,.433,s=4)
    b(headpiece,'Bill • upper',(.739,0,-.195),(.422,.58,.233),fire,.098,s=3)
    mandible=b(headpiece,'Bill • lower',(.72,0,-.345),(.354,.448,.137),flame,.063,s=3)
    blink=portrait(headpiece,(.682,.431,.011),.655,gold)
    for j in range(3):
        b(headpiece,'Crest • tuft',(-.041-j*.198,0,.726),(.245,.219,.436-j*.071),flame,.093,(0,-35,0))
    littlewings=[];talons=[]
    for i in (-1,1):
        b(headpiece,'Marigold • cheek',(.623,i*.625,-.246),(.105,.246,.135),peach,.043,(0,0,-23*i))
        p=ctrl('Kicker',chick);talons.append((i,p))
        b(p,'Foot',(.071,0,0),(.58,.439,.226),fire,.103)
        b(p,'Shank',(-.017,0,.204),(.231,.216,.411),gold,.073)
        for j in (-1,0,1):b(p,'Toe',(.302,.121*j,-.011),(.27,.109,.175),fire,.052)
        w=ctrl('Fledgling • wing',chickbody);littlewings.append((i,w))
        w.location=(-.027,.535*i,.226)
        b(w,'Fluff',(0,.337*i,-.091),(.513,.806,.414),lightgold,.178)
        for j in range(3):
            b(w,'Plumes',(.157-.16*j,i*(.615+j*.048),-.126),(.19,.73,.235),sugar,.088,(-21*i,0,0))
    chickbody.location=(0,0,-.219)
    shadowegg=sh('Egg • soft contact')
    if not elder:
        # Rock. Crack ... wait. Both feet punch up first. Tuck and land on the lip.
        crumb=ctrl('Kick • spray');crumb.location=(0,0,2.326)
        motes(crumb,14,71,28,3.551,5.281,gold)
        rim=ctrl('Kick • halo');rim.location=(0,0,2.238)
        ring('Kick • arc',1,.044,.065,flash,p=rim,k=56)
        for k,v in ((1,.001),(71,.001),(72,1.586),(74,2),(78,3.564),(79,.001)):
            apply(rim,scale=(v,v,.001 if v<.1 or k==78 else .94),f=k)
        for k,label in [(12,'Knock'),(26,'Crack'),(40,'Hold'),(68,'Feet first'),(72,'Kick'),(87,'Land'),(104,'Cheep')]:marker(k,label)
        for f in range(1,N+2):
            wob=sill(f,(1,0),(6,0),(11,14),(15,-13),(20,5),(23,-3),(26,0),(31,6),(36,-4),(40,0),(67,0),(71,-5),(75,6),(81,0),(88,-6),(93,2),(98,0))
            bounce=.325*arc(f,21,28)+.082*arc(f,28,33)+.129*arc(f,85,90)
            apply(egg,(.023*wob,0,1.889+bounce+.006*abs(wob)),rxyz(0,wob,0),f=f)
            pop=arc(f,72,99)
            lidtime=clamp((f-71)/28)
            lidlift=sill(f,(1,0),(24,0),(28,.276),(33,.098),(39,.132),(65,.132),(68,.139),(71,.752),(72,1.368),(80,1.118),(99,-.151),(103,.187),(108,-.151))
            lidq=sill(f,(1,0),(24,0),(27,-9),(32,0),(40,1.5),(65,1.5),(69,-4),(72,7),(99,180),(103,189),(109,178),(113,180))
            # Land upside down on crown. Compensate for the bowl's Z offset.
            final=.544*ease(clamp((f-88)/11))
            apply(lid,(3.936*lidtime,0,lidlift+pop*2.314+final),rxyz(0,lidq,0),f=f)
            apply(shadowegg,(0,0,.021),None,(1.589-.455*bounce,1.247-.295*bounce,1),f)
            kick=sill(f,(1,0),(67,0),(72,1),(75,.1),(84,0))
            raise_=.546*arc(f,92,103)
            pos=sill(f,(1,1.082),(66,1.082),(71,2.018),(72,2.576),(75,3.539),(79,3.946),(87,2.636),(90,2.517),(96,2.626))+raise_
            flip=sill(f,(1,-170),(68,-168),(73,-152),(77,-88),(84,4),(88,11),(92,-4),(97,0),(104,0),(110,0))
            yrot=sill(f,(1,-56),(75,-58),(83,-49),(95,-48),(104,-72),(117,-61))
            ledge=ease(clamp((f-75)/12))
            apply(chick,(-.079+.53*ledge,-1.677*ledge,pos),rxyz(7*cos(f*.31),flip,yrot),.761,f)
            headbob=.022*cos(f*.45)+.11*arc(f,103,110)
            apply(headpiece,(.071,0,.452+headbob-.09*arc(f,87,94)),rxyz(5*cos(f*.42),5*sin(f*.59)-17*arc(f,101,110),11*sin(f*.16)),f=f)
            apply(mandible,(.72,0,-.345-.176*arc(f,103,110)),f=f)
            blink(f,sill(f,(1,.111),(75,.08),(81,1),(86,1),(89,.106),(94,1),(107,1),(112,.1),(115,1)))
            for i,p in talons:
                apply(p,(.077,i*.291,-.761-.263*kick),rxyz(0,-15*kick,i*14),f=f)
            for i,w in littlewings:apply(w,rot=rxyz(i*(-42+47*arc(f,72,90)+29*sin(f*1.27)*arc(f,73,98)+41*arc(f,102,110)),0,0),f=f)
            wide=arc(f,62,104)
            camera(f,(1.117*wide,.0,2.133+1.359*wide+.554*ease(clamp((f-93)/14))),9.666+6.411*wide-2.321*ease(clamp((f-88)/18)))
        return


    # 15 | The sun bird grows into a guardian, unfurls its pinions,
    # takes three shots on its seal, then answers with a concussive wave.
    twilight=ink('Aegis • indigo','32428E')
    ruby=ink('Aegis • ruby','CE2D49')
    purple=mat('Thorns • charge','E252FF',2.8)
    crown=ctrl('Guardian • aureole',headpiece)
    mantle=ctrl('Guardian • gorget',chickbody)
    for i in (-1,1):
        b(crown,'Brow • gold',(.655,.455*i,.298),(.156,.561,.132),fire,.055,(21*i,0,-12*i))
        shape('Guard • helm',[(i*.17,.509),(i*.456,.839),(i*.846,1.09),(i*.837,.626),(i*.639,.458)],.237,.456,twilight,crown,.072)
        shape('Guard • helm rim',[(i*.31,.537),(i*.746,.959),(i*.681,.626),(i*.567,.538)],.495,.071,lightgold,crown,.031)
        for j in range(3):
            b(crown,'Wattle • blade',(-.311*j,i*(.799-.019*j),.161+j*.111),(.811,.174,.215),[ruby,flame,gold][j],.063,(0,28,0))
        b(mantle,'Guard • gold trim',(.546,i*.345,.02),(.238,.738,.18),gold,.051,(26*i,0,0))
        b(mantle,'Guard • upper trim',(.537,i*.339,-.173),(.168,.635,.088),sky,.028,(26*i,0,0))
    b(mantle,'Guard • regalia',(.168,0,-.038),(1.017,1.444,.884),twilight,.288,s=3)
    b(mantle,'Guard • clasp',(.731,0,-.083),(.133,.413,.413),gold,.06,(45,0,0))
    b(mantle,'Guard • sapphire',(.801,0,-.083),(.077,.26,.26),teal,.028,(45,0,0))
    b(mantle,'Guard • heart',(.847,0,-.083),(.046,.158,.158),glow,.016,(45,0,0))
    b(crown,'Circlet',(.143,0,.474),(1.04,1.564,.184),gold,.067)
    shape('Diadem',[(-.146,.407),(-.252,.681),(0,1.253),(.252,.681),(.146,.407)],.621,.204,gold,crown,.041)
    shape('Diadem • inlay',[(-.125,.644),(0,1.067),(.125,.644),(0,.467)],.735,.064,ruby,crown,.03)
    b(crown,'Diadem • light',(.779,0,.696),(.036,.122,.122),flash,.016,(45,0,0))
    primaries=[]
    for i,w in littlewings:
        p=ctrl('Guardian • fan',w);primaries.append((i,p))
        for j in range(5):
            dl=2.483-.235*j
            y=.484
            z=.165
            outline=[(i*y,z+.07),(i*(y+.51),z+.17),(i*dl,z+.276),(i*(dl-.297),z-.026),(i*(dl-.715),z-.124),(i*y,z-.141)]
            feather=shape('Guardian • quill',outline,-.05*j,.138,[flame,fire,lightgold,sugar,gold][j],p,.044)
            feather.rotation_euler.x=rad(i*(14-14*j))
            inlay=shape('Guardian • quill jewel',[(i*.627,z+.016),(i*(dl-.232),z+.201),(i*(dl-.578),z+.024)],-.05*j+.082,.036,[gold,lightgold,white,lightgold,white][j],p,.012)
            inlay.rotation_euler.x=rad(i*(14-14*j))
        disc(p,'Guard • pin',(.286,.445*i,-.024),.316,.195,twilight)
        disc(p,'Guard • gilding',(.397,.445*i,-.024),.239,.075,gold)
        b(p,'Guard • wing jewel',(.445,.445*i,-.024),(.094,.192,.192),glow,.041,(45,0,0))
    sunplate=ctrl('Aegis • seal')
    for radius,width,m in ((1.0,.038,gold),(.934,.015,glow),(.801,.025,flash),(.568,.014,glow),(.315,.022,flash)):
        ring('Aegis • aureole',radius,width,.022,m,p=sunplate,k=48)
    for j in range(12):
        a=2*pi*j/12
        b(sunplate,'Aegis • dash',(.867*cos(a),.867*sin(a),.016),(.137,.046,.041),white,.016,(0,0,j*30))
        b(sunplate,'Aegis • glyph',(.66*cos(a),.66*sin(a),.016),(.115,.115,.044),gold,.015,(0,0,j*30+45))
        b(sunplate,'Aegis • ray',(.42*cos(a),.42*sin(a),.016),(.124,.032,.047),flash,.012,(0,0,j*30))
    b(sunplate,'Aegis • lens',(0,0,.018),(.329,.329,.074),gold,.032,(0,0,45))
    b(sunplate,'Aegis • lens',(0,0,.064),(.239,.239,.045),glow,.014,(0,0,45))
    # Violet bolts follow individual ballistic in/out paths.
    for j,contact in enumerate((108,121,134)):
        bolt=ctrl('Thorn • incoming %d'%(j+1))
        b(bolt,'Thorn • core',(0,0,0),(.738,.528,.738),aub,.123,(0,45,0))
        b(bolt,'Thorn • eye',(0,-.248,0),(.497,.108,.497),purple,.036,(0,45,0))
        for k in (-1,0,1):
            b(bolt,'Thorn • tail',(1.103-.38*abs(k),0,k*.268),(1.914-.441*abs(k),.198,.105),iris if k else purple,.046,(0,-k*8,0))
        impact=V((3.718,-.289,3.007+[1.15,-.747,.326][j]))
        flecks=ctrl('Aegis • parry')
        flecks.location=impact
        motes(flecks,11,contact,14,1.516,4.383,flash)
        for f in range(contact-15,contact+16):
            t=f-contact
            v=impact+V((.46*abs(t)+.408,.063*t if t>0 else 0,(-.191*t if j!=1 else .128*t) if t<0 else [.35,-.121,.235][j]*t))
            apply(bolt,v,rxyz(t*8,(-6*t if t>0 else 0),0),.001+clamp((15-abs(t))/5)*(1-clamp(t/16)),f)
    for j in range(4):
        ripple=ctrl('Dawn • pulse')
        ring('Dawn • blast',1,.048 if j%2==0 else .014,.087,[glow,flash,white,gold][j],p=ripple,k=88)
        apply(ripple,scale=.0001,f=152+j*2)
        for f in range(153+j*2,177+j*2):
            u=(f-153-j*2)/23
            s=.01+(1-(1-u)**1.51)*10.055
            apply(ripple,(.46,0,.078+j*.091-.77*u**5),None,(s,s,.001+1-u),f)
    for j in range(7):
        # Projecting rays begin at the seal, then race beyond the camera.
        ray=ctrl('Dawn • comet')
        shape('Dawn • shard',[(-.149,-.03),(.104,-.119),(2.153,.034),(-.053,.176)],0,.182,glow if j%2 else flash,ray,.022)
        t0=154+j%3
        for k in range(17):
            t=k/16
            ang=(j-3)*.191
            pos=(3.686+9*t,0,3.12+(1.962+9*t)*sin(ang))
            apply(ray,pos,rxyz(ang*180/pi,0,-72),.001+sin(t*pi)*1.423,t0+k)
    flares=ctrl('Awakening')
    flares.location=(0,0,.126)
    motes(flares,16,54,34,4.992,12.416,flash)
    motes(flares,24,152,28,7.21,11.296,glow)
    for k,label in [(10,'Crack'),(22,'Emerge'),(48,'Gather'),(60,'Grow'),(88,'Protect'),(108,'Block I'),(121,'Block II'),(134,'Block III'),(146,'Load'),(155,'Shockwave'),(181,'Guardian')]:marker(k,label)
    for f in range(1,N+2):
        grow=ease(clamp((f-48)/36))
        grow2=ease(clamp((f-62)/22))
        hit=sum(arc(f,s,s+7) for s in (107,120,133))
        charge=arc(f,135,154)
        blast=arc(f,153,169)
        # Nest halves sink out as the chick comes up.
        shell=.684*(1-ease(clamp((f-25)/16)))+.001
        wob=sin(f*.811)*10*arc(f,1,19)
        apply(egg,(.414,0,shell*1.889),rxyz(0,wob,0),shell,f)
        apply(lid,(6.043*ease(clamp((f-18)/16))+.722*arc(f,24,37),0,.204*arc(f,12,20)+3.058*arc(f,18,43)),rxyz(0,101*ease(clamp((f-18)/24)),0),f=f)
        size=.443+.312*ease(clamp((f-19)/9))+1.517*grow+.236*arc(f,65,88)
        cx=.416+.181*grow-.316*hit-.221*charge+.337*blast
        cy=.216*grow
        hover=.171*sin(.17*f)*grow
        cz=size*.894+.836*(1-ease(clamp((f-24)/16)))+1.067*arc(f,19,38)+1.062*arc(f,49,86)+.846*grow+hover+.069*arc(f,39,47)-.338*charge+.217*blast
        throat=sill(f,(1,0),(18,0),(24,1),(37,0),(43,1),(49,0),(72,.9),(80,0),(151,0),(154,1),(166,.61),(171,0))
        apply(chick,(cx,cy,cz),rxyz(-5*hit,2*sin(f*.128)-7*hit+6*charge-9*blast,-56+17*grow),size,f)
        apply(shadowegg,(.356,0,.024),None,(.969+grow*1.534,.716+grow*.746,1),f)
        apply(headpiece,(.092+.024*grow,0,.433+.206*grow+.019*cos(f*.36)),rxyz(5*sin(f*.19),-7*throat+14*charge-3*hit,9*sin(f*.096)-7*grow),f=f)
        apply(mandible,(.721,0,-.345-.137*throat),f=f)
        blink(f,sill(f,(1,.13),(22,.128),(26,1),(41,1),(44,.18),(47,1),(53,.17),(61,.21),(65,1.12),(83,1),(149,1),(152,.139),(156,1),(193,1)))
        apply(crown,scale=.001+grow2,f=f)
        apply(mantle,scale=.001+grow2,f=f)
        for i,w in littlewings:
            feather=sill(f,(1,-54),(22,7),(31,-23),(36,6),(41,-45),(50,-39),(71,44),(87,28),(100,37),(138,24),(149,12),(155,45),(168,13),(188,32),(193,29))
            apply(w,rot=rxyz((feather+5*sin(f*.211+i)-9*hit)*i,0,i*(-8-37*charge-5*hit-6*blast)),f=f)
        for i,p in primaries:apply(p,scale=.001+grow2,f=f)
        for i,p in talons:apply(p,(.104+.162*grow,i*(.28+.065*grow),-.76+.048*grow),rxyz(0,16*grow,i*16),f=f)
        aegis=sill(f,(1,.001),(84,.001),(99,1.054),(104,.939),(138,.893),(149,.631),(155,1.14),(166,.001),(193,.001))
        apply(sunplate,(3.858-.38*hit-.39*charge+6.941*ease(clamp((f-154)/13)),-.081,3.003),rxyz(0,90,-9+3*cos(f*.138))@rxyz(0,0,f*1.71),3.028*aegis,f)
        # Owner ducks behind the near pinion; shield blocks are staggered.
        fright=arc(f,18,42)+.446*arc(f,49,89)+.483*hit+.449*blast
        t=ease(clamp((f-38)/22))
        x=-2.159-3.55*t
        z=1.264-.176*fright+.666*arc(f,38,60)
        koa(f,(x,-.597,z),torso=(0,4+9*fright,-18),gaze=(3,-4-17*grow+5*fright,-35),size=.642,
            feet=((x-.347,-.971,.183+.774*arc(f,38,60)),(x+.391,-.238,.183+.801*arc(f,38,60))),
            hands=((x+.354,-1.272,z+.316+.423*fright),(x+.911,-.186,z+.646+.293*fright)),blink=1-.78*hit)
        center=.884+2.733*grow+.181*arc(f,20,36)+.103*hit
        reframe=arc(f,36,72)
        arcspan=10.954+8.913*grow+1.255*reframe+.966*arc(f,54,85)+1.164*blast
        camera(f,(-.328-.167*grow-1.569*reframe,0,center+1.156*(1-grow)+.393*arc(f,54,86)),arcspan)
