# Koa's courier run. Motion design in world coordinates at 24 fps.
# The little moon hare "Chime" appears twice, recognizable by the bell,
# stars on the cheeks, and squashy ears. Origins are at the hare's centre.
def pk_hare():
    shell=ink('Chime • porcelain','FFF1EC')
    iris=ink('Chime • indigo','6253B1')
    lavender=ink('Chime • amethyst','AA92F1')
    rose=ink('Chime • inner ear','FF8CA3')
    pee=ctrl('CHIME • Moon hare')
    b(pee,'Plush',(0,0,.026),(1.13,1.4,1.058),shell,.35,s=4)
    b(pee,'Little cloak',(-.316,0,-.237),(.827,1.08,.714),iris,.289,s=3)
    b(pee,'Scalloped bib',(.246,0,-.442),(.544,.838,.31),lavender,.142,s=3)
    disc(pee,'Bell',(.54,0,-.473),.159,.145,gold,sides=10,v=.021)
    disc(pee,'Bell • charm',(.625,0,-.474),.067,.057,lightgold,sides=8)
    orb(pee,'Puff',(-.73,0,-.031),(.39,.52,.50),shell)
    b(pee,'Little nose',(.575,0,-.092),(.093,.135,.095),umber,.038)
    b(pee,'Star • forehead',(.558,0,.264),(.047,.173,.18),gold,.016,(45,0,0))
    b(pee,'Star • inset',(.589,0,.264),(.013,.075,.073),flash,.006,(45,0,0))
    ears=[];eyes=[];paws=[]
    for i in (-1,1):
        ear=ctrl('Chime • ear',pee);ear.location=(-.099,.34*i,.39)
        b(ear,'Ear',(.013,0,.412),(.332,.346,1.022),lavender,.155,s=3)
        b(ear,'Inner ear',(.161,0,.441),(.063,.189,.676),rose,.03,s=2)
        b(ear,'Gold band',(0,0,.163),(.402,.374,.1),gold,.044)
        ears.append(ear)
        eye=ctrl('Chime • lid',pee);eye.location=(.547,.331*i,.023)
        b(eye,'Chime • pupil',(0,0,0),(.134,.252,.306),dark,.062,s=3)
        b(eye,'Chime • shine',(.071,-.019,.053),(.041,.087,.096),white,.019)
        b(eye,'Chime • glint',(.067,.03,-.081),(.021,.116,.046),lavender,.01)
        eyes.append(eye)
        b(pee,'Rouge',(.494,.502*i,-.132),(.081,.169,.083),rose,.038,(0,0,-i*24))
        b(pee,'Chime • cheek trim',(-.112,.677*i,.041),(.426,.096,.401),lavender,.044,(0,45,0))
        b(pee,'Chime • cheek star',(-.11,.732*i,.046),(.201,.047,.206),lightgold,.021,(0,45,0))
        paw=ctrl('Chime • paw',pee);paw.location=(.121,.393*i,-.484)
        b(paw,'Little foot',(0,0,-.071),(.463,.35,.307),shell,.134,s=3)
        b(paw,'Little pad',(.047,0,-.208),(.207,.198,.052),rose,.024)
        paws.append(paw)
    def update(f,location,q,sz,fold,blink,bob):
        apply(pee,location,q,sz,f)
        for j,i in enumerate((-1,1)):
            apply(ears[j],rot=rxyz(-21*i+8*sin(f*.26+j),-11-fold+5*i,-8*i),f=f)
            apply(eyes[j],scale=(1,1,blink),f=f)
            apply(paws[j],rot=rxyz(i*6,bob+i*12,0),f=f)
    return update

def pk_palette():
    return [ink('Runner • tile '+str(j),c) for j,c in enumerate(('24243E','38385D','474973','5C5884','78445B','BE714E','E79562','257885'))]
def pk_shadow(n='Contact'):
    return cyl(n,(0,0,.018),1,.007,mat(n+' • plum','211934'),32)
def pk_mix(x,a,b):return ease(clamp((x-a)/(b-a)))
def pk_line(name,a,b,r,m,p=None,k=8):
    d=V(b)-V(a)
    o=cyl(name,(V(b)+V(a))*.5,r,d.length,m,k,p=p)
    apply(o,rot=d.to_track_quat('Z','Y'));return o
def pk_beacon(x,y,z,h,m,par=None):
    b(par,'Post',(x,y,z+h*.5),(.243,.261,h),m[4],.031)
    for q,sz,metal in ((.083,.361,blue),(h*.28,.285,brass),(h-.066,.314,gold)):
        b(par,'Binding',(x,y,z+q),(sz,sz,.137),metal,.029)
    for k in (-1,1):
        b(par,'Lantern • frame',(x,y,z+h+.37+k*.331),(.654,.654,.087),m[0],.031)
    b(par,'Lantern • paper',(x,y,z+h+.37),(.461,.453,.618),flash,.087)
    for j in (-1,1):
        for k in (-1,1):
            b(par,'Lantern • bamboo',(x+.22*j,y+.22*k,z+h+.379),(.041,.041,.617),m[4],.012)
    b(par,'Lantern • crown',(x,y,z+h+.848),(.182,.175,.181),gold,.036,(0,45,0))

def pk_skid(first,last,where,mats,axis=0,amount=21,direction=-1):
    # Dust rolls out from the heel as the body brakes.
    rng=random.Random(9891+first)
    for n in range(amount):
        a=rng.randint(first,last)
        life=rng.randint(6,14)
        v=V((rng.uniform(.6,2.19)*direction,rng.uniform(-.89,.89),0))
        if axis:v=V((0,v.y,v.x))
        h=rng.uniform(.18,1.12)
        o=box('Heel • flakes',(0,0,0),(1,.67,.62),rng.choice(mats),bevel=.104)
        size=rng.uniform(.071,.195)
        start=V(where(a))
        apply(o,scale=.00001,f=max(1,a-1))
        for j in range(life+1):
            u=j/life
            p=start+v*u+(V((-1,0,0)) if axis else V((0,0,1)))*h*4*u*(1-u)
            apply(o,p,rxyz(n*40,u*179,43+u*130),.00001+size*(1-u*u),a+j)
def pk_run(f,path):
    # Contact is locked to the same ground point for four frames.
    def plant(t,i):
        return V((*path(t+2),.285))+V((.049,.418*i,0))
    x,y=path(f)
    phase=(f-1)%7
    pace=cos((phase-2)*2*pi/7)
    hip=V((x,y,1.83-.178*pace))
    torso=rxyz(-4*cos(.4488*(f-1)),16-3*pace,-5+9*cos(.4488*(f-1)))
    face=rxyz(1,3-2*pace,-31)
    feet=[];boots=[];hands=[]
    for j,i in enumerate((-1,1)):
        t=(f-1+7*j)%14;start=f-t
        u=clamp((t-4)/10)
        s=sin(u*pi)
        toe=plant(start,i).lerp(plant(start+14,i),ease(u))+V((-.245*sin(u*2*pi),i*.067*s,s*(1.023+.291*cos(u*pi))))
        feet.append(toe);boots.append(rxyz(0,42*sin(u*2*pi)+18*s,6*i))
        swing=cos((t+1)*pi/7)
        hands.append(hip+V((.378-.948*swing,i*(1.018+.061*swing),.531-.447*swing+.262*swing*swing)))
    return hip,torso,face,feet,boots,hands
def pk_blend(data,other,w):
    return (*[a.lerp(b,w) if type(a)==V else a.slerp(b,w) for a,b in zip(data[:3],other[:3])],
            *[[a.slerp(b,w) if len(a)==4 else a.lerp(b,w) for a,b in zip(xs,ys)] for xs,ys in zip(data[3:],other[3:])])
def pk_play(f,d,**kwargs):
    hip,torso,gaze,feet,boots,hands=d
    koa(f,hip,torso,gaze,feet,hands,footrot=boots,**kwargs)

def pk_roof(m,end,y=0,w=6.9,left=-24):
    x=(end+left)/2;L=end-left
    b(None,'Eave • underside',(x,y,-2.274),(L,w-.561,3.974),m[0],.061)
    b(None,'Eave • lip',(x,y,-.246),(L,w,.291),m[4],.045)
    b(None,'Eave • edge glint',(x,y,-.144),(L+.012,w+.031,.063),gold,.019)
    for side in (-1,1):
        for i in range(int(L/.794)):
            X=end-.38-.794*i
            b(None,'Ceramic roof tile',(X,y+side*(w/2-.396),-.088),(.785,.803,.221),m[1+i%3],.043)
            disc(None,'Ceramic • end cap',(X,y+side*(w/2+.041),-.209),.179,.092,m[1+i%3],(90,0,0),8)
            disc(None,'Ceramic • pin',(X,y+side*(w/2+.092),-.207),.089,.031,brass,(90,0,0),8)
        b(None,'Eave stripe',(x,y+side*(w/2-.874),-.014),(L,.083,.072),brass,.013)
    for i in range(math.ceil(L)):
        X=end-i-.5
        b(None,'Roof • runner',(X,y,-.080),(.991,w-1.779,.16),m[1+(i%3)],.026)
    for i in range(int(L/2.3)):
        X=end-i*2.3-.574
        b(None,'Rafter',(X,y,-.674),(.19,w-.05,.609),m[4],.032)
        for j in (-1,1):
            b(None,'Glass',(X-.702,y+j*(w/2-.254),-1.632),(1.114,.075,1.628),heat,.03)
            b(None,'Lattice',(X-.702,y+j*(w/2-.215),-1.632),(.116,.033,1.67),m[4],.01)
    for y0 in (-w*.275,0,w*.275):
        b(None,'Eave bracket',(end-.047,y+y0,-.728),(.347,.296,.716),m[4],.046)
        b(None,'Eave bracket • gold',(end+.141,y+y0,-.618),(.055,.197,.193),gold,.024,(45,0,0))
def pk_skidtest():
    setup(3.75,'Rooftop brake',court=False)
    m=pk_palette()
    pk_roof(m,3.887)
    for j in range(3):
        pk_beacon(-1.212-6.034*j,3.052,0,1.376,m)
    for x in (-11.3,-8.12,-6.7,-5.04,-2.11,.51,2.09):
        for side in (-1,1):
            b(None,'Relay • inlay',(x,side*1.6,.009),(.33,.329,.014),gold,.005,(0,0,45))
    # distant skyline with stylized lit windows
    for x,y,h in [(6.72,5.67,-2.51),(9.95,7.45,-.387),(10.35,2.13,-3.16)]:
        b(None,'Townhouse',(x,y,h-4),(3.87,3.87,8.01),m[1],.132)
        for j in range(2):
            b(None,'Roof cap',(x,y,h+.051+j*.248),(4.43-.715*j,4.43-.715*j,.292),m[3-j],.072)
        for j in (-1,0,1):
            b(None,'Distant lamps',(x+j,y-1.945,h-.852),(.421,.052,.614),gold,.022)
    def path(t):return (.277*(t-36),0)
    def slide(t):return 2.215*(1-(1-clamp((t-36)/16))**2)
    pk_skid(36,50,lambda t:(slide(t)-.227,-.606,.12),[gold,lightgold,m[5],m[6],flash],amount=29)
    for t,label in [(1,'Sprint'),(36,'Brake'),(52,'Lock'),(61,'Teeter'),(80,'Look down')]:marker(t,label)
    for f in range(1,N+2):
        run=pk_run(f,path)
        x=slide(f)
        X,Z,lean,yaw=curve(f,(29,-.64,1.906,19,-12),(35,-.011,1.46,-13,-16),
            (42,.21,1.29,-27,-31),(49,.09,1.46,-16,-31),(54,.083,1.706,1,-25),
            (61,.368,1.934,28,-16),(70,.033,1.809,0,-36),(79,.093,1.928,12,-25),(91,.144,1.906,15,-21))
        hip=V((x+X,0,Z))
        face=rxyz(*curve(f,(34,4,0,-42),(43,-8,-8,-53),(54,6,-1,-39),(61,7,18,-39),(69,-3,-6,-42),(83,5,31,-39),(91,6,34,-43)))
        feet=[V((x+.915,-.423,.285)),V((x-.538,.538,.285))]
        boots=[rxyz(0,0,-18),rxyz(0,0,10)]
        near=curve(f,(31,1.11,-1.21,.967),(41,1.193,-1.18,.957),(53,.751,-1.273,.436),
                   (62,-.757,-1.354,1.47),(70,.861,-1.11,1.09),(80,.619,-1.191,.083),(91,.605,-1.263,.107))
        far=curve(f,(31,-.638,.819,.32),(43,.714,1.26,1.332),(53,.486,1.193,.622),
                 (61,1.59,1.396,1.37),(68,1.318,.89,1.267),(80,1.056,.97,.311),(91,1.044,.932,.241))
        data=pk_blend(run,(hip,rxyz(0,lean,yaw),face,feet,boots,[hip+near,hip+far]),pk_mix(f,28,36))
        delayed=sample(f,[(1,-6),(34,-8),(43,29),(52,5),(64,21),(75,-12),(91,5)])
        pk_play(f,data,tailwave=delayed,scarfwave=delayed+2-26*arc(f,53,70),blink=1-.94*arc(f,51,55))
        cx=data[0].x+sample(f,[(1,.312),(24,.945),(37,.664),(52,.4),(69,.217),(91,.769)])
        camera(f,(cx,0,2.438),sample(f,[(1,14.85),(37,13.93),(52,14.43),(68,14.92),(91,13.41)]),(8,-20,4.66))

def parkour(n):
    if n==2:pk_skidtest()
    if n==7:pk_wallrun()
    if n==10:pk_shortcut()
    if n==14:pk_rescue()

def pk_wallrun():
    setup(5,'Three steps to sky',court=False)
    m=pk_palette(); wall=3.08
    pk_roof(m,5.5,w=7,left=-14)
    # The wall lights up at each step. Edge studs are visible in side view.
    b(None,'Tower • spire',(wall+2.75,0,5.48),(5.28,4.6,10.96),m[0],.048)
    for j in range(12):
        z=.456+.91*j
        b(None,'Tower • steps',(wall+.158,0,z),(.316,4.68,.882),m[2+j%2],.033)
        b(None,'Tower • fascia',(wall+2.884,-2.331,z),(5.131,.2,.862),m[1+j%2],.026)
        b(None,'Tower • trim',(wall+1.941,-2.468,z),(.097,.068,.901),m[4],.018)
    for x in (.52,1.61,3.69):
        b(None,'Tower • pillar',(wall+x,-2.427,5.46),(.29,.276,11.05),m[4],.04)
        for j in (1,3.26,5.52,7.78,10.04):
            b(None,'Tower • brass',(wall+x,-2.427,j),(.323,.322,.154),gold,.021)
    b(None,'Tower • cap',(wall+2.81,0,11.078),(5.984,5.23,.348),blue,.051)
    b(None,'Tower • cap glint',(wall+2.828,0,10.932),(5.72,5.077,.145),brass,.043)
    pk_beacon(wall+1,-1.81,11.2,1.43,m)
    pk_beacon(-8.42,2.91,0,1.65,m)
    for t in (26,36,46):
        z=2.12+.177*(t-26)
        disc(None,'Seal • brass',(wall+1.06,-2.457,z),.498,.122,brass,(90,0,0),12)
        disc(None,'Seal • ebony',(wall+1.06,-2.532,z),.399,.063,blue,(90,0,0),12)
        sigil=b(None,'Seal • light',(wall+1.06,-2.59,z),(.387,.094,.387),glow,.027,(0,45,0))
        bar=b(None,'Charge',(wall+.265,-2.449,z),(.715,.056,.089),glow,.017)
        for o in (sigil,bar):
            for frame,w in ((t-1,.00001),(t+1,1.23),(t+5,1)):apply(o,scale=w,f=frame)
        pk_skid(t,t+1,lambda f:(wall-.05,-.43,z),[jade,cyan,glow],axis=1,amount=9)
    pk_skid(88,90,lambda f:(-4.3,-.28,.168),[gold,m[3],lightgold],amount=18,direction=1)
    for t,label in [(1,'Approach'),(18,'Drive'),(26,'Step 1'),(36,'Step 2'),(46,'Step 3'),(52,'Release'),(67,'Invert'),(78,'Turn'),(88,'Stick')]:marker(t,label)
    def path(t):return (-1.36+.287*(t-18),.0)
    for f in range(1,N+2):
        run=pk_run(f,path)
        X,Z,tilt=curve(f,(16,-1.937,1.673,14),(18,-1.404,1.538,11),(22,-.143,2.379,-18),
                  (26,1.227,2.617,-43),(29,1.586,2.943,-48),(33,.992,3.739,-61),
                  (36,1.223,4.387,-46),(39,1.588,4.71,-51),(43,.991,5.509,-64),
                  (46,1.211,6.157,-43),(49,1.61,6.359,-48),(52,.875,6.731,-71),soft=.54)
        hip=V((X,.0,Z));torso=rxyz(0,tilt,-8)
        gaze=rxyz(0,tilt*.84,-35)
        feet=[];boots=[];hands=[]
        for j,i in enumerate((-1,1)):
            # Boots sit exactly 0.285 from the vertical face for the contact.
            step=26+j*10
            start=step+20*math.floor((f-step)/20)
            phase=f-start; swing=clamp((phase-5)/15)
            lift=sin(swing*pi)
            z=2.12+.177*(start-26)+3.54*ease(swing)
            if f<26 and j==1:
                z=max(.285,z)
            p=V((wall-.285-.866*lift,.46*i,z))
            if f<26 and j==1:p.x=min(p.x,X-.43+(f-16)*.135)
            feet.append(p)
            boots.append(rxyz(0,-90+lift*23*sin(swing*pi*2),0))
            pumping=cos(phase*pi/10)
            hands.append(hip+torso@V((.291-.897*pumping,i*1.047,.621-.417*pumping+.17*pumping**2)))
        data=pk_blend(run,(hip,torso,gaze,feet,boots,hands),pk_mix(f,17,26))
        # Lift both boot pivots slightly through the foot-to-wall rotation.
        if 18<=f<=24:
            for v in data[3]:v.z+=.17*arc(f,17,25)
        if f>=50:
            u=clamp((f-52)/36)
            h=6.731-4.783*u+18.68*u*(1-u)
            x=.875-5.25*u
            if f>88:
                x,h=curve(f,(88,-4.375,1.948),(93,-4.652,1.193),(102,-4.381,1.966),(111,-4.429,1.867),(121,-4.393,1.92))
            hip=V((x,0,h))
            pitch=sample(f,[(50,-55),(52,-71),(58,-114),(63,-164),(70,-259),(76,-327),(84,-372),(88,-357),(93,-332),(101,-359),(111,-353),(121,-354)],soft=.27)
            turn=pk_mix(f,70,87)
            torso=rxyz(0,pitch,-8-150*turn)
            gaze=rxyz(-8*sin(pi*u),pitch+7*cos(3*pi*u),-35-100*turn)
            tuck=arc(f,52,84)
            feet=[];boots=[];hands=[]
            for j,i in enumerate((-1,1)):
                pose=hip+torso@V((i*.554+.552*tuck,i*.469,-1.65+(.723+i*.19)*tuck))
                settle=pk_mix(f,79,88)
                feet.append(pose.lerp(V((-4.375-i*.639,-i*.468,.285)),settle))
                boots.append((torso@rxyz(0,29*tuck*i,0)).slerp(rxyz(0,0,-156+i*14),settle))
                hands.append(hip+torso@V((.711+.235*i+.35*tuck,i*(1.18-.45*tuck),.345-.196*tuck+.281*cos(pi*u*4))))
            data=pk_blend(data,(hip,torso,gaze,feet,boots,hands),pk_mix(f,50,55))

        tailang=sample(f,[(1,0),(17,7),(26,42),(39,21),(51,19),(61,-7),(72,-29),(84,143),(92,160),(110,136),(121,137)])
        sash=sample(f,[(1,-8),(21,15),(27,33),(41,2),(52,15),(62,-29),(70,-11),(84,122),(92,157),(111,137),(121,141)])
        pk_play(f,data,tailwave=tailang,scarfwave=sash,blink=1-.905*arc(f,89,93))
        cx,cz,span=curve(f,(1,-4.441,2.62,14.971),(17,-1.608,2.71,15.686),(28,.13,3.167,14.332),
                (46,.28,5.574,15.73),(55,-.394,7.06,16.962),(65,-1.436,8.003,17.657),(73,-2.514,8.83,18.37),(78,-3.296,8.011,18.922),
                (82,-3.967,5.392,18.49),(89,-4.309,2.637,15.57),(96,-4.525,2.419,14.873),(121,-4.695,2.612,13.97))
        camera(f,(cx,0,cz),span,(1.227,-21,3.83))


def pk_shortcut():
    setup(5.5,'Chime takes the shortcut',court=False)
    m=pk_palette();pearl=pk_hare();shadepet=pk_shadow('Chime • on track')
    b(None,'Promenade',(.5,.713,-.473),(40,12.1,.827),m[1],.115)
    for i in range(28):
        x=-15+1.2*i
        for y,col in ((-3.611,1),(-.69,2),(2.231,1),(5.152,2)):
            b(None,'Pavers',(x,y,-.086),(1.186,2.882,.172),m[col+i%2],.014)
        b(None,'Trail divider',(x,-2.326,.011),(1.135,.062,.023),gold,.008)
    for i in range(9):
        x=-15+4.1*i
        b(None,'Rail • beam',(x+2.053,6.038,.775),(4.12,.176,.17),m[4],.029)
        b(None,'Rail • beam',(x+2.053,6.038,.359),(4.12,.149,.132),m[4],.026)
        pk_beacon(x,6.038,0,1.16,m)
    # The long lane climbs behind the low lintel, while the hare ducks under it.
    lane=-.712
    for side in (-1,1):
        for width,depth,z,metal in ((.519,.472,1.22,m[4]),(.639,.567,.154,m[0]),(.614,.542,2.288,gold),(.593,.544,.335,gold)):
            b(None,'Gate • pillar',(0,lane+1.478*side,z),(width,depth,2.363 if z==1.22 else .219),metal,.049)
        b(None,'Gate • silk',(0,lane+1.478*side,1.306),(.54,.489,.761),teal,.029)
        b(None,'Gate • inlay',(.062,lane+1.724*side,1.298),(.288,.035,.288),glow,.014,(0,45,0))
    b(None,'Gate • lintel',(0,lane,2.557),(.833,4.27,.324),m[4],.062)
    b(None,'Gate • roof',(0,lane,2.793),(.963,4.467,.221),m[0],.051)
    b(None,'Gate • eave',(0,lane,2.821),(.972,4.502,.052),gold,.021)
    for side in (-1,1):
        b(None,'Gate • symbol',(.444*side,lane,2.652),(.126,.613,.614),gold,.041,(45,0,0))
        b(None,'Gate • medallion',(.523*side,lane,2.652),(.082,.427,.428),teal,.034,(45,0,0))
        b(None,'Gate • medallion light',(.582*side,lane,2.652),(.059,.219,.22),glow,.026,(45,0,0))
    def path(t):
        x=-9.867+.204*(t-1)
        y=.659+2.562*(pk_mix(t,21,43)-pk_mix(t,57,78))
        if t>95:
            u=clamp((t-95)/12)
            x=-9.867+.204*94+1.224*(1-(1-u)**2)
        return x,y
    for i in range(0,110,5):
        x,y=path(i)
        b(None,'Long way',(x,y,.007),(.564,.094,.012),brass,.005,(0,0,math.degrees(math.atan2(path(i+3)[1]-path(i-3)[1],path(i+3)[0]-path(i-3)[0]))))
    for i in range(11):
        x=-7.13+1.213*i
        for k in (-1,1):
            b(None,'Short way',(x,lane+.116*k,.018),(.363,.07,.013),jade,.005,(0,0,-k*37))
    for fr,txt in [(1,'Partners'),(19,'Sleeps in'),(34,'Spots shortcut'),(56,'Duck'),(68,'Through'),(78,'Long bound'),(105,'Brake'),(120,'Back together')]:marker(fr,txt)
    def hare_at(t):
        x=sample(t,[(1,-11.718),(11,-10.504),(27,-10.297),(34,-9.696),(46,-6.366),(55,-3.609),
                 (66,-.092),(74,2.864),(90,7.921),(98,9.516),(105,10.974),(115,11.867),(133,11.87)],soft=.22)
        y=lane-.77+.77*pk_mix(t,35,51)-1.54*pk_mix(t,70,83)+.682*pk_mix(t,104,117)
        z=.711+.54*arc(t,1,11)+.128*arc(t,26,33)+1.17*arc(t,33,46)+.861*arc(t,46,56)
        z+=.208*arc(t,56,64)+.149*arc(t,64,71)+1.393*arc(t,71,85)+1.231*arc(t,85,97)+.689*arc(t,97,106)
        z+=.137*arc(t,115,123)
        return V((x,y,z))
    pk_skid(105,111,lambda f:hare_at(f)+V((-.19,-.014,-.51)),[lightgold,glow,m[6]],amount=12)
    # A dotted streak follows the curved trajectory in screen space.
    motes=[b(None,'Chime • stardust',(0,0,0),(.154,.112,.153),glow if j%3 else flash,.028) for j in range(9)]
    for f in range(1,N+2):
        run=pk_run(f,path);hx,hy=path(f)
        if f<80:
            turn=math.degrees(math.atan2(path(f+3)[1]-path(f-3)[1],path(f+3)[0]-path(f-3)[0]))
            run=(run[0],rxyz(0,0,turn*.62)@run[1],rxyz(0,0,turn*.43)@run[2],
                 run[3],[rxyz(0,0,turn)@q for q in run[4]],[run[0]+rxyz(0,0,turn*.65)@(v-run[0]) for v in run[5]])
        x,z,yaw,tilt=curve(f,(94,-.25,1.69,-18,14),(102,-.076,1.567,-21,-8),(111,0,1.981,-37,3),
                           (120,.012,1.822,-44,12),(133,.017,1.92,-45,10))
        hip=V((hx+x,hy,z))
        face=rxyz(*curve(f,(95,-2,4,-46),(105,1,23,-91),(119,-9,32,-55),(130,0,29,-63)))
        feet=[V((hx+.43,hy-.46,.285)),V((hx-.439,hy+.51,.285))]
        boots=[rxyz(0,0,-43),rxyz(0,0,-16)]
        hands=[hip+V((.097,-1.253,.302)),hip+V((1.22,.364,.462))]
        data=pk_blend(run,(hip,rxyz(0,tilt,yaw),face,feet,boots,hands),pk_mix(f,95,105))
        pk_play(f,data,tailwave=-7+16*arc(f,99,112),scarfwave=-9+16*arc(f,100,111),blink=1-.91*arc(f,106,110))
        pt=hare_at(f);z=pt.z
        pitch=sample(f,[(1,4),(11,8),(18,19),(28,-9),(35,-15),(43,9),(55,-1),(60,9),(68,3),(75,-17),
                        (83,12),(88,-9),(94,8),(104,1),(111,-6),(123,-27),(133,-30)])
        yaw=sample(f,[(1,-36),(18,-55),(29,-44),(40,-18),(68,-12),(80,-34),(101,-39),(113,-66),(125,-124),(133,-117)])
        fold=sample(f,[(1,31),(14,1),(19,12),(28,0),(42,41),(57,43),(61,59),(70,57),(77,11),(86,23),(100,36),(108,-5),(115,6),(133,2)])
        # Keep the lowest paw just on the paving and flatten ears under the arch.
        pt.z+=.066*abs(sin(rad(pitch*2)))
        pearl(f,pt,rxyz(5*sin(f*.26),pitch,yaw),1,fold,1-.92*(arc(f,15,24)+arc(f,109,114)),(z-.71)*-46)
        s=.90/(1+(z-.71)*.77)
        apply(shadepet,(pt.x,pt.y,.031),scale=(s,.732*s,1),f=f)
        for j,o in enumerate(motes):
            u=(j+1)/10
            p=hare_at(f-1-6*u)+V((-.631,.095,-.092+.264*sin(j*.76+f*.56)))
            apply(o,p,rxyz(0,j*45+f*11,22),.00001+min(1,arc(f,28,108)*2)*(1-.81*u),f)
        cx=hx*.575+pt.x*.425
        follow=pk_mix(f,100,128)
        span=sample(f,[(1,14.67),(25,16.8),(44,17.21),(65,16.52),(85,15.892),(104,14.99),(133,13.783)])
        camera(f,(cx-.27,.162,2.662),span,(5.142,-21,5.394+3.07*arc(f,17,93)))


def pk_rescue():
    setup(8,'Last plank rescue',court=False)
    m=pk_palette();pearl=pk_hare();shadepet=pk_shadow('Chime • bridge')
    rollshade=pk_shadow("Koa • roll contact")
    # Suspended boards peel away independently. The goal is solid stone.
    oak=ink('Redwood','7D393E')
    mallow=mat('Peach glow','FF4C87',1.27)
    b(None,'Cliff • basalt',(12.5,0,-5.075),(18,8.169,9.86),m[0],.118)
    b(None,'Cliff • cap',(12.5,0,-.328),(18,8.391,.409),m[4],.038)
    for j in range(13):
        b(None,'Sanctuary • stone',(4.207+1.42*j,0,-.128),(1.411,8.318,.256),m[2+j%2],.043)
        b(None,'Sanctuary • stud',(4.207+1.42*j,-4.181,-.437),(.196,.072,.196),gold,.021,(0,45,0))
    for i in (-1,1):
        b(None,'Sanctuary • gilding',(12.49,i*2.878,.008),(17.922,.074,.016),gold,.006)
    for j in range(4):
        pk_beacon(4.251+j*3.67,3.381,0,1.312,m)
    for j,x in enumerate(range(-21,4)):
        plate=ctrl('Plank %02d'%j)
        b(plate,'Bridge • plank',(0,0,-.132),(.939,4.835,.264),[m[5],m[4],oak,m[5]][j%4],.044)
        b(plate,'Bridge • grain',(-.321,.459,.001),(.039,2.571,.012),oak,.004)
        for i in (-1,1):
            b(plate,'Bridge • iron',(0,i*2.27,-.174),(.969,.327,.371),m[4],.044)
            b(plate,'Bridge • peg',(0,i*2.27,.043),(.177,.182,.085),gold,.029)
            pk_line('Bridge • hawser',(-.534,i*2.144,-.307),(.534,i*2.144,-.307),.117,brass,plate)
        t=round(23+(x+12.3)*4.21) if x<=-5 else { -4:64,-3:72,-2:85,-1:97,0:111,1:115,2:90,3:108 }[x]
        if x%3==0:
            b(plate,'Stay • post',(0,2.21,.524),(.213,.211,1.07),oak,.036)
            b(plate,'Stay • cap',(0,2.21,1.071),(.311,.304,.18),gold,.028)
            pk_line('Stay • cord',(0,2.17,.927),(1.46,2.17,.763),.055,gold,plate)
        elif x%3==1:pk_line('Stay • cord',(.46,2.17,.763),(1.97,2.17,.927),.055,gold,plate)
        apply(plate,(x,0,0),rxyz(0,0,0),f=max(1,t-5))
        for dt in range(24):
            a=dt/23
            pos=(x-.502*a,.318*sin(x)*a,-16.94*a*a)
            apply(plate,pos,rxyz(115*cos(x*4)*a,-123*a,76*sin(x*3)*a),f=max(1,t+dt))
    girder=ctrl('Falling crossbeam')
    b(girder,'Crossbeam • splinter wood',(0,0,0),(.879,5.632,.935),oak,.087)
    b(girder,'Crossbeam • bevel',(0,0,.323),(.894,5.66,.132),m[5],.039)
    for y in (-2.58,-1.874,1.874,2.58):
        b(girder,'Crossbeam • bronze',(0,y,0),(.942,.248,1.019),gold,.049)
    b(girder,'Crossbeam • end',(0,-2.815,0),(.661,.085,.672),m[5],.031)
    b(girder,'Crossbeam • crest',(0,-2.881,0),(.382,.063,.385),gold,.026,(0,45,0))
    for i in (-1,1):
        pk_line('Girder • drop cable',(0,i*1.875,.41),(0,i*2.231,6.28),.051,brass,girder)
    # Crack fragments follow the falling edge. Never fade the pet away.
    pk_skid(28,44,lambda f:(-4.694,-.16,3.285),[m[4],gold,brass,m[5]],amount=20)
    pk_skid(84,92,lambda f:(2.431,-1.251,.172),[m[4],lightgold,brass],amount=17)
    pk_skid(140,149,lambda f:(6.162,-.26,.141),[gold,m[5],lightgold,m[3]],amount=21)
    def path(t):return (-12.32+.238*(t-1),0.)
    def slider(f):
        u=clamp((f-29)/40)
        return -5.656+5.883*(1.46*u-.46*u*u)
    pk_skid(31,59,lambda f:(slider(f)-.098,-.491,.111),[gold,m[6],brass,flash],amount=26)
    heart=shape('Chime • thanks',[(0,-.493),(.505,.031),(.497,.271),(.292,.422),(.109,.36),(0,.244),(-.109,.36),(-.292,.422),(-.497,.271),(-.505,.031)],0,.118,mallow,None,.046)
    b(heart,'Heart • shine',(.061,-.237,.218),(.033,.132,.127),white,.014,(45,0,0))
    for t,label in [(1,'Bridge'),(20,'Falling beam'),(32,'Slide'),(56,'Clear'),(72,'Reach'),(81,'Leap'),(95,'Catch'),(112,'Dive'),(131,'Roll'),(148,'Safe'),(172,'Thanks')]:marker(t,label)
    for f in range(1,N+2):
        # The bridge buckles, the beam catches briefly on its cables, then drops.
        hz=sample(f,[(1,7.75),(13,6.096),(26,5.152),(32,4.329),(37,4.15),(45,4.075),(54,4.196),(66,4.157),(69,4.322),(71,4.28),(74,1.22),(84,-12.0)],soft=.46)
        apply(girder,(-4.408,.01,hz),rxyz(4*cos(f*.132)+67*pk_mix(f,66,83),3+59*pk_mix(f,65,83),-4),f=f)
        run=pk_run(f,path)
        h,lean,yaw=curve(f,(17,1.85,16,-6),(22,1.574,5,-11),(29,1.061,-42,-11),(36,.869,-70,-6),
                     (47,.857,-75,-7),(56,.90,-67,-11),(63,1.17,-32,-19),(70,1.633,7,-22),
                     (79,1.49,17,-25),(86,1.762,5,-38),(94,1.9,2,-39),(99,1.604,-8,-39),(105,1.729,-3,-33),
                     (110,1.447,17,-26),(116,2.534,57,-14),(122,3.261,104,0),
                     (130,3.769,177,0),(137,3.207,262,0),(142,2.647,314,-10),(148,1.794,371,-29),
                     (152,1.376,382,-36),(163,1.922,357,-42),(172,1.867,364,-38),(181,1.918,358,-39),(193,1.909,361,-41),soft=.42)
        x=slider(f) if f<=69 else sample(f,[(69,.227),(79,.426),(94,.447),(100,.31),(110,.516),(118,2.408),(130,4.497),
                       (142,6.742),(148,7.804),(152,8.125),(164,7.926),(193,7.96)],soft=.36)
        hip=V((x,0,h))
        torso=rxyz(0,lean,yaw)
        gaze=rxyz(0,lean+sample(f,[(20,-5),(33,32),(52,31),(65,16),(81,3),(93,19),(104,23),(116,5),(131,0),(148,5),(168,20),(177,4),(193,12)]),
                    sample(f,[(20,-23),(38,-29),(60,-31),(82,-44),(94,-57),(110,-53),(125,-31),(139,-34),(147,-55),(165,-58),(175,-45),(193,-55)]))
        feet=[];boots=[];hands=[]
        roll=arc(f,110,148)
        animal=hip+rxyz(0,lean,0)@V((1.061,-1.371,.732))
        animal.z+=.287*pk_mix(f,160,171)-.154*pk_mix(f,177,192)
        for j,i in enumerate((-1,1)):
            toe=V((x+1.552-.255*i,i*.452,.285))
            settle=pk_mix(f,52,71)
            toe=toe.lerp(V((.361-.474*i,i*.453,.285)),settle)
            leap=pk_mix(f,110,119)-pk_mix(f,141,148)
            swing=hip+torso@V((.554*i+.417*roll,.469*i,-1.706+roll*(.621+i*.145)))
            if f>=131:toe=V((7.955-.551*i,.488*i,.285))
            toe=toe.lerp(swing,leap)
            toe.z+=.157*arc(f,110,118)+.035*arc(f,144,148)
            feet.append(toe)
            boots.append(rxyz(0,0,-12+i*16).slerp(torso@rxyz(0,i*27*roll,0),leap))
            if i<0:
                reach=curve(f,(22,.535,-1.07,.673),(32,.222,-1.194,.506),(42,-.205,-1.193,.099),
                    (57,.427,-1.19,.236),(67,.815,-1.036,.817),(77,1.227,-1.267,.865),(90,1.145,-1.247,.382))
                grip=animal+rxyz(0,lean,0)@V((-.191,-.019,-.583))
            else:
                reach=curve(f,(22,1.135,.866,.427),(34,.735,1.107,.834),(54,.864,1.15,.838),
                    (65,1.093,.724,1.214),(74,1.407,.54,.826),(85,1.375,-.192,.774))
                grip=animal+rxyz(0,lean,0)@V((.411,.781,-.187))
            hands.append((hip+reach).lerp(grip,pk_mix(f,79,95)))
        data=pk_blend(run,(hip,torso,gaze,feet,boots,hands),pk_mix(f,17,29))
        scarf=sample(f,[(1,-6),(23,-11),(35,54),(54,56),(70,-4),(106,-12),(117,-19),(131,-35),(148,17),(164,-3),(193,6)])
        wave=sample(f,[(1,-4),(28,27),(35,59),(55,62),(70,9),(109,4),(121,-23),(130,-19),(143,25),(154,25),(169,-11),(193,-4)])
        pk_play(f,data,scarfwave=scarf-13*arc(f,63,73),tailwave=wave,shadow=f<83 or f>144,
                blink=1-.921*(arc(f,30,34)+arc(f,96,100)+arc(f,147,151)+arc(f,170,174)))
        if 83<=f<114:
            rwidth=(1-pk_mix(f,107,114))*(1.276-.49*pk_mix(f,83,93))
            apply(rollshade,(.316,0,.018),scale=(rwidth,.66*rwidth,1),f=f)
        elif 122<=f<=144:
            rwidth=pk_mix(f,122,130)*(1.082+.59*pk_mix(f,139,144))
            apply(rollshade,(max(3.528+rwidth,x-.11),0,.018),scale=(max(.00001,rwidth),max(.00001,.69*rwidth),1),f=f)
        else:apply(rollshade,scale=.00001,f=f)
        if 116<=f<=146:
            for iscloth,chain in ((True,cloth),(False,tail)):
                start=hip+torso@V((-.63,.047,1.418) if iscloth else (-.286,.218,.232))
                length=.38 if iscloth else .461
                for j,o in enumerate(chain):
                    if not iscloth and j==7:length=.397
                    d=o.rotation_quaternion@V((0,0,1))
                    stop=start+d*length
                    floorz=.232 if iscloth else .451
                    if stop.z<floorz:
                        dz=clamp((start.z-floorz)/length)
                        d=V((d.x,d.y,0)).normalized()*sqrt(max(.0001,1-dz*dz))+V((0,0,-dz))
                        stop=start+d*length
                    apply(o,(start+stop)*.5,along(d),f=f)
                    start=stop
        base=V((2.451,-1.418,.678+.15*arc(f,52,61)+.209*arc(f,67,74)))
        p=base.lerp(animal,clamp((f-81)/14))
        p.z+=1.23*arc(f,81,95)
        turn=sample(f,[(1,-121),(58,-143),(80,-148),(90,-113),(95,-79),(109,-61),(122,-75),(146,-75),(154,-68),(171,-115),(181,-73),(193,-69)])
        angle=sample(f,[(1,-15),(80,-21),(94,3),(103,-8),(108,-17),(155,-13),(171,-28),(184,-6),(193,-16)])
        q=rxyz(0,lean*pk_mix(f,98,112),0)@rxyz(0,angle,turn)
        fold=sample(f,[(1,22),(75,5),(85,38),(93,5),(99,24),(112,14),(127,48),(140,47),(152,31),(161,2),(170,23),(184,6),(193,13)])
        blink=1-.89*(arc(f,70,75)+arc(f,95,101)+arc(f,113,150)+arc(f,169,176))
        pearl(f,p,q,.938,fold,blink,-32*arc(f,81,95))
        apply(shadepet,(2.451,-1.418,.018),scale=tuple((1-pk_mix(f,81,88)+.00001)*q0 for q0 in (.827,.67,1)),f=f)
        apply(heart,p+V((1.312,.163,1.794+.872*pk_mix(f,169,191))),rxyz(-7*sin(f*.21),0,-76),
              .0001+.89*(pk_mix(f,166,174)-pk_mix(f,184,192)),f)
        cx,cz,span=curve(f,(1,-5.235,2.404,21.037),(17,-3.888,2.661,17.537),(27,-3.146,2.511,17.42),(37,-2.315,1.788,16.31),
                 (53,-1.684,1.481,15.265),(69,.58,2.118,14.74),(84,.846,2.713,14.26),(102,.314,2.702,13.85),
                 (113,1.367,3.193,16.576),(120,2.71,3.721,16.972),(129,4.342,3.447,16.917),(141,6.41,3.471,16.59),(151,7.742,2.368,15.26),
                 (169,7.886,2.841,13.783),(193,8.038,2.849,12.982),soft=.54)
        shake=arc(f,31,36)*.104+arc(f,147,153)*.081
        camera(f,(cx,0,cz+shake*cos(f*2.98)),span,(5.55,-21,3.632))
