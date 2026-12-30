# Martial studies for Koa. Animation markers are one-based at 24 fps.
def combat(n):
    if n==6:return jammed()
    if n==8:return duel()
    if n==11:return boomerang()
    if n==13:return keeper()

def ramp(t,a,b):
    return ease(clamp((t-a)/(b-a)))

def key(t,*kv,soft=1):
    return sample(t,kv,soft)

def slash_at(deg):
    return rxyz(0,-deg,0)

def armpos(origin,q,x=0,y=0,z=0):
    return V(origin)+q@V((x,y,z))

def shadowdisc(name):
    return cyl(name,(0,0,.024),1,.005,mat('Shadow • '+name,'201932'),40)

def combatmarks(*beats):
    for t,label in beats:marker(t,label.upper())

def flecks(name,where,f0,amount=16,force=1,stone=False):
    rnd=random.Random(f0*101)
    O=V(where)
    for j in range(amount):
        a=2*pi*(j+rnd.random())/amount
        v=V((cos(a),rnd.uniform(-.63,.63),abs(sin(a))+.12 if stone else sin(a)))
        mag=rnd.uniform(.73,1.29)*force
        dur=rnd.randint(9,19) if stone else rnd.randint(6,13)
        st=rnd.randint(0,1)+f0
        d=rnd.uniform(.093,.31)*mag if stone else rnd.uniform(.033,.091)*mag
        if stone:
            o=b(None,name,(0,0,0),(.87,1,.91),armor if j%4 else brass,.078)
        else:
            o=mesh(name,[(0,0,-.68),(-.5,-.26,0),(.5,-.26,0),(0,.5,0),(0,0,.32)],[(0,2,1),(0,1,3),(0,3,2),(4,1,2),(4,3,1),(4,2,3)],(heat,flash,white)[j%3])
        apply(o,scale=.00001,f=st-1)
        for f in range(st,st+dur+1):
            u=(f-st)/dur
            s=d*(.0001+1-u**2)
            pt=O+v*(.12+2.34*mag*(u if stone else 2*u-u*u))
            if stone:
                pt.z=max(0,O.z)*(1-u)+4*mag*u*(1-u)*(1.58*v.z+.24)
                apply(o,pt,rxyz(513*u,330*u+j*173,180*u),s,f)
            else:
                pt.z-=.39*u*u
                apply(o,pt,along(v),(s,s,s*5.35),f)

def halo(name,point,start,duration,rmax,material,orient=None,width=.044):
    p=V(point)
    q=orient or rxyz(0,0,0)
    o=ring(name,1,width,.036,material,k=56)
    apply(o,scale=.00001,f=start-1)
    for f in range(start,start+duration+1):
        u=(f-start)/duration
        r=.04+rmax*(2*u-u*u)
        apply(o,p,q,(r,r,.001+2*(1-u)),f)
    apply(o,scale=.00001,f=start+duration+1)

def dashline(name,points,start,end,shade,thickness=.071,life=7):
    # Each streak follows the sampled motion of one locus on the weapon.
    # The opacity-free taper keeps the hand-drawn line legible in Solid too.
    for f in range(start+1,end+1):
        old,new=points[f-1],points[f]
        if (new-old).length<.045:continue
        o=cyl(name,(0,0,0),1,1,shade,6)
        axis=new-old
        amp=thickness*min(1,(f-start)/3,(end-f+2)/3)
        apply(o,scale=.00001,f=f-1)
        apply(o,(old+new)*.5,along(axis),(amp,amp,axis.length+.045),f)
        apply(o,scale=(.001,.001,axis.length+.005),f=f+life-1)
        apply(o,scale=.00001,f=f+life)

def jammed():
    setup(5.75,'Sunbreaker • third time lucky',hammer=True)
    combatmarks((1,'Pinned'),(18,'Tug I'),(39,'Tug II'),(62,'Brace'),(69,'Break free'),(81,'Tuck'),(93,'Sit'),(102,'Bonk'),(123,'Dazed'))
    lock=V((1.24,-.425,2.254))
    q=slash_at(-59)
    core=armpos(lock,q,2.144)
    site=V((core.x,core.y,.049))
    # A split basalt anvil framing the embedded gold striking face.
    cyl('Anvil • pit',site,.926,.057,dark,13)
    for j in range(10):
        az=2*pi*j/10
        pt=site+V((1.05*cos(az),.79*sin(az),-.034))
        b(None,'Anvil • basalt',pt,(.531,.59,.37+.19*sin(7*az)),armor,.063,(-13,18,36*j))
        b(None,'Anvil • fracture',pt+V((.49*cos(az),.49*sin(az),.022)),(.73,.066,.026),brass,.008,(0,0,36*j-8))
    flecks('Anvil • pull',core,18,6,.43)
    flecks('Anvil • pull',core,39,9,.69)
    flecks('Anvil • release',core,69,19,1.02,True)
    flecks('Anvil • flash',core,69,18,1.23)
    halo('Break • shock',site,69,9,2.17,flash)
    flecks('Pavement • bounce',(.42,-1.41,.04),102,13,.71)
    halo('Pavement • shock',(.45,-1.36,.059),102,8,1.46,heat)
    shadow_o=shadowdisc('Ballistic shadow')
    stars=[]
    for j in range(3):
        coord=[((.258 if k%2==0 else .12)*sin(2*pi*k/10),(.258 if k%2==0 else .12)*cos(2*pi*k/10)) for k in range(10)]
        stars.append(shape('Dazed • star',coord,0,.056,flash if j==0 else lightgold,None,.013))
    streak={}
    for f in range(1,N+2):
        # The two failed pulls have independent amplitude, rhythm and settling.
        x,z,tilt=curve(f,(1,.074,1.762,10),(10,.206,1.295,24),(13,.195,1.32,22),(18,-.139,1.88,-5),(21,-.125,1.84,-3),(25,.12,1.47,16),
                    (31,.231,1.276,23),(35,.119,1.51,17),(39,-.141,1.934,-9),(42,-.122,1.9,-7),
                    (46,.085,1.46,21),(51,.07,1.69,9),(58,.163,1.512,19),(62,.242,1.18,26),
                    (66,.091,1.49,16),(69,-.183,1.904,-7),(72,-.54,2.855,-39),
                    (77,-1.32,3.828,-107),(82,-2.18,4.135,-194),(87,-2.85,3.233,-286),
                    (91,-3.121,1.84,-347),(93,-3.203,.588,-377),(96,-3.305,.87,-382),
                    (102,-3.322,.586,-365),(108,-3.322,.633,-364),(112,-3.322,.58,-371),(138,-3.322,.611,-366),soft=.6)
        hips=V((x,0,z))
        pitch=key(f,(1,27),(11,38),(19,9),(25,25),(33,38),(40,3),(48,25),(52,-1),(61,36),(69,8),
                  (74,-43),(80,-161),(88,-311),(93,-331),(97,-365),(104,-338),(110,-376),(120,-357),(138,-361))
        spin=rxyz(0,tilt,0)
        movement=ramp(f,69,75)
        seated=ramp(f,87,93)
        feet=[]; footq=[]; paws=[]
        for i in (-1,1):
            rest=V((.33*i+.029,.54*i,.285))
            heel=V((x+1.61,.637*i,.453))
            tuck=armpos(hips,spin,.86+i*.227,.56*i,-.849)
            feet.append(rest.lerp(tuck,movement).lerp(heel,seated))
            footq.append((0,tilt*movement-61*seated,-8+i*16))
        # Hammer separates on release and tumbles about its physical head.
        ang=key(f,(1,-59),(69,-59),(75,32),(82,169),(89,307),(96,452),(102,540),(108,563),(114,540),(117,545),(122,540),(139,540),soft=.16)
        if f<=69:
            grip=lock;toolrot=q;point=core
        else:
            toolrot=slash_at(ang)
            point=curve(f,(69,*core),(72,1.83,-.75,2.384),(76,1.672,-.995,4.82),(82,1.532,-1.286,6.074),
                         (88,1.329,-1.409,5.89),(96,.978,-1.43,4.103),(102,.461,-1.433,.985),
                         (107,.45,-1.437,1.588),(114,.427,-1.44,.985),(117,.419,-1.44,1.123),(122,.4,-1.44,.985),(139,.4,-1.44,.985),soft=.44)
            grip=armpos(point,toolrot,-2.144)
        apply(tool,grip,toolrot,f=f)
        streak[f]=armpos(point,toolrot,.627,-.264,.941)
        sd=clamp(1.27-point.z*.241)+.001
        apply(shadow_o,(point.x,point.y,.026),None,(1.153*sd,.845*sd,1),f)
        for i in (-1,1):
            front=armpos(grip,toolrot,.718 if i==1 else 0)
            flail=armpos(hips,spin,.84,1.39*i,1.12+.38*sin(.38*f+i))
            after=V((x+.244,1.14*i,.417+.278*arc(f,93,100)))
            paws.append(front.lerp(flail,ramp(f,69,74)).lerp(after,ramp(f,89,95)))
        squeeze=1-.92*max(arc(f,14,21),arc(f,35,43),arc(f,64,72),ramp(f,87,91)*(1-ramp(f,100,109)),arc(f,118,122))
        koa(f,hips,torso=(0,tilt,-7),gaze=(2*sin(f*.17),pitch,-33-17*seated),feet=feet,hands=paws,footrot=footq,
             handrot=[rxyz(0,tilt+45*(1-movement),-12*i) for i in (-1,1)],tailwave=17*seated+11*sin(.265*f),scarfwave=11*sin(.156*f),blink=squeeze)
        for j,star in enumerate(stars):
            ang=(f-95)*.184+j*2*pi/3
            s=ramp(f,94,101)*(1-ramp(f,127,137))
            apply(star,(-3.52+1.305*cos(ang),.742*sin(ang),4.475+.266*sin(2*ang)),rxyz(ang*13,0,-74),max(.0001,s),f)
        px,pz,w=curve(f,(1,.187,2.48,12.52),(17,.386,2.61,11.99),(34,.556,2.518,11.78),(51,.537,2.623,11.96),
                    (62,.315,2.575,12.272),(70,.074,2.91,14.14),(79,-.873,3.777,17.885),(88,-1.246,3.68,17.96),
                    (95,-1.61,2.708,15.808),(104,-1.483,2.531,15.268),(139,-1.518,2.262,13.442))
        camera(f,(px,0,pz-.149*arc(f,92,95)),w,offset=(8,-22,3.79))
    dashline('Sparks • ejection',streak,69,77,heat,.077,4)


def boomerang():
    setup(7.25,'Aether • blind catch',hammer=True)
    combatmarks((1,'Gather'),(23,'Weight back'),(36,'Airborne'),(42,'Let go'),(59,'Apex'),(74,'Recall'),
                (84,'Low duck'),(92,'Clear'),(103,'Blind catch'),(109,'Drag'),(127,'Recover'),(153,'Shoulder'))
    shade_h=shadowdisc('Hammer • flight')
    # Aether spirals around the empty paw at the summons.
    loops=[]
    for j in range(2):
        loops.append(ring('Summon • curl',1,.055,.036,glow if j==0 else gold,k=36,start=0,end=5.083))
    for i in (0,1):
        halo('Contact • takeoff',(-1.48,.04,.044+i*.008),28+i*2,9,1.78+.69*i,glow if i==0 else jade)
        halo('Contact • landing',(-.934,.067,.045+i*.008),52+i*2,9,1.52+.62*i,heat if i==0 else gold)
    for i in (-1,1):
        halo('Clasp • charge',(-3.013,-.833,3.54),103,9,1.423,glow,rxyz(90,i*26,i*19))
    flecks('Clasp • sparks',(-3.017,-.808,3.517),103,22,.877)
    flecks('Rivet • spin', (6.49,-.338,4.971),74,15,.73)
    ribbon={};echo={};middle={};dart={}
    for f in range(1,N+2):
        flight=arc(f,28,52)
        pitch,yaw,hx,hz=curve(f,(1,3,-21,-1.441,1.96),(14,6,-6,-1.52,1.763),(22,17,11,-1.768,1.295),
                 (26,15,9,-1.794,1.371),(30,-4,5,-1.549,2.027),(36,-12,-2,-1.36,1.938),(40,4,-18,-1.203,1.819),
                 (43,15,-32,-1.117,1.711),(52,21,-42,-.891,1.861),(55,31,-37,-.76,1.332),(62,16,-33,-.858,1.833),
                 (72,4,-18,-1.031,1.947),(77,16,-31,-.934,1.638),(84,48,-24,-.935,1.037),(91,53,-23,-.908,.969),
                 (95,41,-15,-1.081,1.237),(100,5,-37,-1.25,1.809),(103,-13,-46,-1.389,1.988),
                 (109,-18,-65,-1.62,1.663),(119,-4,-38,-1.461,1.555),(131,7,-20,-1.296,1.837),(144,9,-18,-1.422,1.775),
                 (154,-1,-23,-1.467,2.024),(166,3,-21,-1.441,1.942),(175,3,-21,-1.441,1.96),soft=.79)
        hips=V((hx,0,hz+1.397*flight))
        nod,pan=curve(f,(1,-4,-51),(24,23,-36),(35,-14,-28),(41,-4,-37),(55,3,-37),(64,-11,-32),
                 (72,-6,-23),(79,9,-39),(87,38,-55),(92,34,-62),(99,2,-64),(103,-6,-66),
                 (108,1,-104),(113,12,-119),(124,16,-85),(137,10,-53),(151,-9,-49),(175,-4,-51))
        if f<=42:
            hand=hips+curve(f,(1,.027,-1.373,.563),(16,-.51,-1.375,.72),(25,-1.112,-1.196,.793),
                (31,-1.207,-1.203,.779),(36,-.822,-1.521,1.215),(39,.413,-1.726,1.796),
                (42,1.521,-1.309,1.125),soft=.531)
            a=key(f,(1,144),(11,141),(25,191),(30,198),(36,165),(39,102),(42,24),soft=.594)
            rot=slash_at(a)
            point=armpos(hand,rot,2.144)
            if f==42:
                release=point.copy()
                empty=hand.copy()
        elif f<103:
            # Spin once per 13 frames, then align the handle with the waiting paw.
            point=curve(f,(42,*release),(47,4.396,-1.289,6.043),(54,5.759,-.948,6.472),
                   (61,6.393,-.627,6.211),(70,6.647,-.253,5.247),(74,6.49,-.338,4.971),
                   (78,6.075,-.511,4.864),(84,4.516,-.78,5.163),(88,2.641,-.814,5.411),
                   (92,.212,-.82,5.368),(98,-3.012,-.844,4.972),(103,-5.146,-.833,3.912),soft=.21)
            a=key(f,(42,24),(49,-151),(62,-511),(74,-738),(82,-889),(86,-907),(91,-888),(97,-893),(103,-910),soft=.123)
            rot=slash_at(a); hand=armpos(point,rot,-2.144)
        else:
            grip=curve(f,(103,-3.035,-.833,3.54),(109,-3.185,-.686,2.337),(116,-2.854,-.733,1.986),
                (125,-2.368,-1.127,2.212),(137,-1.781,-1.386,2.321),(145,-1.601,-1.405,2.468),
                (154,-1.392,-1.383,2.679),(164,-1.428,-1.372,2.487),(175,-1.414,-1.373,2.523))
            a=key(f,(103,170),(110,190),(118,196),(131,183),(143,166),(154,137),(165,147),(175,144))
            rot=slash_at(a)
            hand=grip;point=armpos(grip,rot,2.144)
        apply(tool,hand,rot,f=f)
        ribbon[f]=armpos(point,rot,.628,-.731,-.964)
        echo[f]=armpos(point,rot,.47,-.726,-.772)
        middle[f]=point+V((0,.146,.312))
        dart[f]=point+V((0,.134,-.241))
        s=clamp(1.4-point.z*.201)+.001
        apply(shade_h,(point.x,point.y,.026),None,(1.063*s,.836*s,1),f)
        caught=f<=42 or f>=103
        near=hand if caught else curve(f,(42,*empty),(46,.57,-1.258,3.627),(54,.457,-1.366,1.368),
                (63,.062,-1.231,2.34),(69,-.571,-1.3,2.787),(74,.697,-1.171,3.385),(79,.452,-1.264,2.219),
                (87,.069,-1.342,.641),(92,-.212,-1.36,.621),(96,-1.383,-1.484,1.627),
                (100,-2.561,-1.16,2.759),(103,-3.035,-.833,3.54),soft=.61)
        far=hips+curve(f,(1,1.139,.516,1.06),(21,1.503,.281,1.118),(35,1.267,.361,1.221),
              (43,.591,1.231,.281),(55,.665,1.303,.44),(70,1.233,.454,.885),(80,1.661,.761,.313),
              (91,1.85,.463,-.419),(101,1.247,.193,.618),(109,.891,-.82,.731),(125,1.237,.416,.695),(175,1.139,.516,1.06))
        for j,o in enumerate(loops):
            s=.0001+ramp(f,61,72)*(1-ramp(f,74,79))
            apply(o,near,rxyz(83,0,18-j*21)@rxyz(0,0,f*(1-2*j)*17),s*(.766+.247*j),f)
        feet=[]
        # Shift the trailing and leading feet on separate beats.
        for i in (-1,1):
            bx=-1.44+.567*ramp(f,28,52)-.567*ramp(f,95 if i==-1 else 106,102 if i==-1 else 114)
            hop=arc(f,95,102) if i==-1 else arc(f,106,114)
            feet.append((bx+i*.643+(.25 if i==1 else -.294)*flight,.513*i,.285+flight*(1.865+.244*i)+.345*hop))
        koa(f,hips,torso=(0,pitch,yaw),gaze=(7*sin(f*.122),nod,pan),feet=feet,hands=(near,far),
            footrot=((0,29*flight,-32),(0,-24*flight,-5)),handrot=(rot if caught else rxyz(0,-33-134*ramp(f,92,103),-17),(0,-17,3)),
            tailwave=19*sin(f*.168)+32*arc(f,80,96),scarfwave=13*sin(.182*f)-16*flight-31*arc(f,78,102),blink=1-.906*max(arc(f,21,25),arc(f,84,89),arc(f,144,148)))
        cx,cz,span=curve(f,(1,-1.14,2.66,12.835),(23,-2.06,2.354,13.82),(35,-1.492,3.884,17.842),
                   (41,.001,4.203,18.26),(48,.917,4.277,19.83),(58,1.127,4.37,21.89),
                   (71,1.593,3.88,19.49),(82,1.931,3.27,17.943),(92,-.137,3.27,16.272),
                   (103,-2.069,2.674,14.813),(110,-2.594,2.368,14.563),(129,-1.789,2.522,13.46),(175,-1.14,2.66,12.835))
        camera(f,(cx-.19*arc(f,103,106),0,cz),span,offset=(10,-26,4.26))
    dashline('Release • sun',ribbon,36,46,heat,.119,6)
    dashline('Release • core',echo,36,46,flash,.042,5)
    dashline('Return • spiral',ribbon,77,105,glow,.061,6)
    dashline('Return • underglow',echo,77,105,jade,.129,5)
    dashline('Return • wake',middle,77,103,glow,.04,9)
    dashline('Return • wake',dart,77,103,jade,.081,8)






# A hollow lunar sentry. In its second form, four floating basalt fists
# are linked to the pauldrons by telescoping rods and painted bands.
class Sentinel:
    def __init__(self,giant=False):
        self.giant=giant
        self.size=1.46 if giant else 1
        self.suit=ink('Verdigris • lacquer','175974' if giant else '484296')
        self.seam=ink('Beryl • bevel','31A997' if giant else '8574DA')
        self.fire=mat('Moon • light','FA477E' if not giant else 'FFA437',1.93)
        self.base=ctrl('Sentinel • hips')
        self.chest=ctrl('Sentinel • ribcage',self.base)
        self.mask=ctrl('Sentinel • mask',self.chest)
        self.shadow=shadowdisc('Sentinel')
        self.soles=[shadowdisc('Sentinel • grounded') for i in range(2)]
        self.legs=[];self.arms=[];self.cues=[]
        h,c,m=self.base,self.chest,self.mask
        b(h,'Skirt',(0,0,.064),(1.51,1.11,.748),blue,.18)
        b(h,'Belt',(0,0,.31),(1.663,1.242,.217),brass,.064)
        b(h,'Clasp',(0,-.67,.29),(.441,.142,.434),gold,.036,(0,45,0))
        b(h,'Clasp • ember',(0,-.754,.29),(.27,.051,.273),self.fire,.014,(0,45,0))
        b(c,'Scale shirt',(0,0,.557),(1.745,1.19,1.206),self.suit,.201)
        for j in range(2):
            b(c,'Scale • edge',(0,0,.271+.262*j),(1.803,1.266,.091),self.seam,.041)
        b(c,'Gorget',(0,.029,1.159),(1.617,1.348,.455),dark,.162)
        b(c,'Gorget • trim',(0,.029,1.14),(1.668,1.371,.097),self.seam,.044)
        b(c,'Breastplate',(0,-.594,.699),(.718,.153,.714),gold,.042,(0,45,0))
        b(c,'Breastplate • enamel',(0,-.684,.699),(.525,.092,.523),dark,.036,(0,45,0))
        b(c,'Breastplate • heart',(0,-.745,.699),(.313,.057,.316),self.fire,.021,(0,45,0))
        b(m,'Kabuto • shell',(0,0,.036),(2.025,1.632,1.668),self.suit,.319,s=3)
        b(m,'Kabuto • shadow',(0,-.659,-.04),(1.776,.489,1.191),dark,.188,s=3)
        b(m,'Menpo • fangs',(0,-.903,-.392),(1.083,.25,.593),armor,.113)
        for j in (-1,0,1):
            b(m,'Menpo • slit',(j*.239,-1.031,-.43),(.098,.061,.297),dark,.018,(0,-j*12,0))
        b(m,'Kabuto • rim',(0,-.342,.446),(2.133,1.45,.233),gold,.075)
        b(m,'Kabuto • crest',(0,-.912,.715),(.53,.344,.528),brass,.061,(0,45,0))
        b(m,'Kabuto • stone',(0,-1.105,.714),(.331,.094,.331),self.fire,.028,(0,45,0))
        for i in (-1,1):
            b(h,'Fauld',(i*.759,-.114,-.052),(.413,1.139,.917),self.suit,.097,(0,-17*i,0))
            b(h,'Fauld • edge',(i*.861,-.114,-.362),(.468,1.18,.112),self.seam,.041,(0,-17*i,0))
            b(c,'Pectoral',(i*.572,-.614,.856),(.799,.135,.136),gold,.037,(0,-26*i,0))
            b(m,'Mask • gaze',(i*.423,-.922,.058),(.565,.087,.166),self.fire,.04,(0,-16*i,0))
            b(m,'Mask • glare',(i*.394,-.97,.049),(.236,.029,.109),white,.014,(0,-16*i,0))
            b(m,'Mask • brow',(i*.437,-.911,.262),(.829,.125,.126),self.seam,.046,(0,-19*i,0))
            b(m,'Menpo • tusk',(i*.447,-1.015,-.282),(.137,.137,.313),lightgold,.035,(0,i*13,0))
            for k in range(3):
                b(m,'Kabuto • shikoro',(i*(.939+k*.071),.054,.151-k*.307),(.279,1.464,.405),self.suit,.065,(0,-16*i,0))
                b(m,'Kabuto • edge',(i*(.96+k*.071),.054,.012-k*.307),(.318,1.498,.075),self.seam,.029,(0,-16*i,0))
            # A swept crescent rises from both sides of the helmet.
            horn=ctrl('Kabuto • crescent',m)
            apply(horn,(0,-.921,0),rxyz(0,0,-90))
            shape('Crescent',[(i*x,z) for x,z in ((.074,.711),(.163,.539),(.742,.637),(1.217,.969),(1.363,1.724),(.919,1.176),(.577,.959))],0,.224,lightgold,horn,.035)
            thigh,shin,foot=[ctrl('Sentinel • '+x) for x in ('thigh','shin','boot')]
            self.legs.append((thigh,shin,foot))
            b(thigh,'Cuisses',(0,0,0),(.663,.666,1.203),dark,.164)
            b(shin,'Greaves',(0,0,.084),(.753,.746,1.074),self.suit,.117)
            b(shin,'Greaves • band',(0,0,.251),(.786,.789,.133),gold,.054)
            b(shin,'Greaves • boot',(0,0,-.283),(.676,.671,.545),blue,.11)
            b(foot,'Sabatons',(0,-.165,.02),(.824,1.071,.515),blue,.108)
            b(foot,'Sabatons • sole',(0,-.165,-.193),(.837,1.123,.184),dark,.062)
            b(foot,'Sabatons • steel',(0,-.471,.051),(.852,.511,.345),self.seam,.078)
        signals=[self.fire,glow,mat('Violet • charge','EE4BFF',2.25),mat('Scarlet • charge','FF360A',2.72)]
        for j in range(4 if giant else 2):
            i=(-1,1)[j%2]
            shoulder=ctrl('Sentinel • pauldron',c)
            apply(shoulder,(i*(1.11 if j<2 else .99),.024,.919 if j<2 else .139),rxyz(0,0,0))
            b(shoulder,'Sode',(0,0,.027),(.887,.966,.762),self.suit,.143)
            b(shoulder,'Sode • rim',(0,0,-.16),(.928,.997,.163),gold,.047)
            b(shoulder,'Sode • gleam',(0,-.491,.136),(.471,.051,.112),self.seam,.021)
            upper,lower,paw=[ctrl('Sentinel %d • '%(j+1)+x) for x in ('bicep','forearm','fist')]
            self.arms.append((upper,lower,paw))
            b(upper,'Upper arm',(0,0,0),(.545,.548,1.126),blue,.089)
            b(lower,'Forearm',(0,0,0),(.675,.679,1.109),self.suit,.124)
            for k in (-1,1):
                b(lower,'Vambrace • edge',(0,0,k*.348),(.709,.716,.154),brass,.041)
            if giant:
                cue=signals[j]
                b(paw,'Stone glove',(0,0,0),(1.305,1.215,1.238),armor,.145)
                b(paw,'Stone glove • cuff',(0,.449,0),(1.371,.452,1.311),self.suit,.136)
                b(paw,'Stone glove • gold seam',(0,.266,0),(1.415,.119,1.343),gold,.042)
                for k in (-1,0,1):
                    b(paw,'Stone • knuckle',(k*.43,-.528,0),(.388,.453,1.178),self.suit,.082)
                b(paw,'Stone • thumb',(-i*.585,-.299,-.325),(.487,.734,.531),self.seam,.117)
                b(paw,'Gauntlet • channel',(0,-.784,0),(.747,.092,.737),dark,.039,(0,45,0))
                b(paw,'Gauntlet • badge',(0,-.854,0),(.538,.058,.528),cue,.023,(0,45,0))
                b(paw,'Gauntlet • gem',(0,-.894,0),(.341,.052,.341),gold,.021,(0,45,0))
                aura=ctrl('Telegraph %d'%(j+1),paw)
                for k in range(3):
                    o=ring('Gauntlet • warning',1.03,.061,.031,cue,k=14,start=k*2*pi/3,end=k*2*pi/3+1.752)
                    o.parent=aura
                    b(aura,'Gauntlet • flash',(0,1.062,0),(.111,.302,.119),cue,.044,(0,0,0)) if k==0 else None
                self.cues.append(aura)
            else:
                b(paw,'Glove',(0,0,0),(.742,.679,.73),blue,.155)
                b(paw,'Glove • cuff',(0,-.327,0),(.517,.146,.511),self.suit,.065)
                b(paw,'Glove • emblem',(0,-.405,0),(.242,.049,.237),self.fire,.021,(0,45,0))
    def pose(self,f,hip,feet,hands,lean,yaw,look,roll=0,dirs=None,charge=None):
        h=V(hip);s=self.size
        baseq=rxyz(0,0,yaw*.63)
        chestq=rxyz(lean,roll,yaw)
        apply(self.base,h,baseq,s,f)
        apply(self.chest,(0,0,.26),baseq.inverted()@chestq,f=f)
        apply(self.mask,(0,0,1.941),chestq.inverted()@rxyz(*look),f=f)
        apply(self.shadow,(h.x,h.y,.022),None,(s*1.96,s*1.169,1),f)
        def limb(o,a,b):
            axis=a-b
            side=(0,1,0) if abs(axis.normalized().y)<.89 else (1,0,0)
            apply(o,(a+b)*.5,along(axis,side),(s,s,axis.length),f)
        for k,(thigh,shin,boot) in enumerate(self.legs):
            i=(-1,1)[k]
            leg=h+baseq@V((i*.461*s,0,.05*s));foot=V(feet[k])
            knee=solve(leg,foot,1.01*s,baseq@V((.36*i,-1,0)))
            limb(thigh,leg,knee);limb(shin,knee,foot)
            apply(boot,foot,rxyz(0,0,yaw+16*i),s,f)
            apply(self.soles[k],(foot.x,foot.y-.07,.031+k*.003),None,(s*.72,s*.587,1),f)
        for j,(upper,lower,paw) in enumerate(self.arms):
            i=(-1,1)[j%2]
            shoulder=h+V((0,0,.26*s))+chestq@V((s*i*(1.11 if j<2 else .99),.024*s,(.919 if j<2 else .139)*s))
            grip=V(hands[j])
            elbow=solve(shoulder,grip,s*(1.375 if self.giant else .861),chestq@V((i*.83,.593,-.715 if j<2 else -1.35)))
            limb(upper,shoulder,elbow);limb(lower,elbow,grip)
            apply(paw,grip,rxyz(*(dirs[j] if dirs else (0,0,0))),s,f)
            if self.giant:
                c=charge[j]
                apply(self.cues[j],(0,-.867,0),rxyz(90,0,0)@rxyz(0,0,f*11+i*50),max(.001,c),f)


def sunblade(name,trim,steel):
    grip=ctrl(name+' • grip')
    disc(grip,'Hilt',(0,0,0),.131,1.39,umber,v=.019)
    for j in range(5):
        disc(grip,'Wrap',(-.517+j*.268,0,0),.145,.09,trim,v=.012)
    disc(grip,'Pommel',(-.724,0,0),.175,.164,gold,sides=8,v=.026)
    disc(grip,'Tsuba',(.591,0,0),.426,.131,gold,sides=8,v=.029)
    disc(grip,'Tsuba • edge',(.652,0,0),.331,.109,blue,sides=8,v=.026)
    b(grip,'Tang',(.799,0,0),(.318,.236,.37),gold,.051)
    # Blade occupies x=.89..3.22 and y=±.052 in grip coordinates.
    basis=ctrl(name+' • steel',grip)
    apply(basis,(0,0,0),rxyz(0,0,-90))
    shape('Edge',[(.76,-.189),(2.93,-.143),(3.22,.017),(2.86,.152),(.76,.172)],0,.104,steel,basis,.023)
    for i in (1,-1):
        shape('Fuller',[(.92,-.088),(2.79,-.068),(3.04,.013),(2.8,.063),(.92,.091)],.055*i,.012,trim,basis)
    return grip

def duel():
    setup(5.5,'Perfect parry • moon against sun')
    foe=Sentinel()
    amber=mat('Daylight steel','FFE994',1.32)
    pearl=mat('Moonlit steel','F6D5FF',1.29)
    blade=sunblade('Koa',glow,amber)
    rival=sunblade('Sentry',foe.fire,pearl)
    combatmarks((1,'Guard'),(26,'Wind up'),(40,'Step through'),(46,'Parry'),(51,'Deflect'),
                (62,'Gather'),(76,'Counter'),(85,'Recoil'),(107,'Reset'))
    # Solve for the blade crossing analytically. Adjacent blade faces are
    # separated in Y until frame 46, then flush at the point of impact.
    ta,tb=math.tan(rad(55)),math.tan(rad(145))
    u=(3.171-2.64-1.36*ta-1.41*tb)/(ta-tb)
    hit=V((u,-1.099,2.64+ta*(u+1.36)))
    flecks('Parry • star',hit,46,32,1.15)
    halo('Parry • echo',hit,46,7,1.729,flash,rxyz(89,12,11))
    halo('Parry • echo',hit,47,9,1.395,glow,rxyz(89,12,11),.021)
    for k in range(2):
        star=shape('Parry • flash',[( (.612 if j%2==0 else .106)*sin(j*pi/4),(.925 if j%2==0 else .126)*cos(j*pi/4)) for j in range(8)],0,.023,flash if k==0 else white,None)
        for t,s in [(45,.0001),(46,1),(47,.61),(50,.001)]:
            apply(star,hit+V((0,-.211-.039*k,0)),rxyz(30*k,0,-84),s*(1-.27*k),t)
    cut=V((2.113,-.627,2.62))
    flecks('Counter • star',cut,76,25,.941)
    halo('Counter • echo',cut,76,8,1.416,heat,rxyz(71,21,-16))
    rim={};tip={};back={};glint={}
    for f in range(1,N+2):
        # The striking arm compresses at contact, then rebounds up the line.
        kx,kz,lean=curve(f,(1,-3.132,1.91,5),(16,-3.015,1.94,2),(28,-3.25,1.647,11),
                        (37,-3.196,1.471,14),(45,-2.58,1.827,9),(46,-2.636,1.711,4),(49,-2.772,1.49,-2),
                        (55,-2.673,1.967,0),(64,-2.656,1.336,15),(71,-2.26,1.606,12),
                        (76,-1.667,1.511,21),(80,-1.571,1.247,28),(91,-1.759,1.657,17),
                        (107,-2.176,1.851,4),(118,-2.812,1.629,15),(132,-3.117,1.909,5))
        h=V((kx,0,kz))
        px,py,pz,a=curve(f,(1,-2.084,-1.278,2.441,58),(20,-2.017,-1.279,2.597,65),(34,-2.444,-1.475,1.823,22),
                        (40,-1.847,-1.363,2.064,15),(44,-1.65,-1.239,2.291,17),(45,-1.47,-1.208,2.399,24),(46,-1.36,-1.16,2.64,55),
                        (49,-1.588,-1.198,2.416,61),(54,-1.468,-1.284,3.737,89),
                        (59,-2.71,-1.539,3.095,127),(64,-3.195,-1.336,2.96,148),
                        (69,-2.52,-1.597,3.549,96),(73,-1.001,-1.154,3.165,46),
                        (76,-.593,-.714,2.606,1),(81,-.238,-.941,1.548,-12),
                        (94,-.42,-1.161,2.082,3),(109,-1.171,-1.227,2.779,39),(121,-1.837,-1.277,2.23,47),
                        (133,-2.084,-1.278,2.441,58),soft=.56)
        hand=V((px,py,pz));rot=slash_at(a)
        apply(blade,hand,rot,f=f)
        rim[f]=armpos(hand,rot,2.916,-.081,-.139)
        tip[f]=armpos(hand,rot,3.171,-.081,.021)
        feet=[]
        for i in (-1,1):
            x0=-3.11+.635*i
            bx=x0+.551*ramp(f,32 if i==1 else 45,42 if i==1 else 55)
            bx+=1.03*ramp(f,64 if i==1 else 76,74 if i==1 else 85)
            bx-=1.58*ramp(f,97 if i==-1 else 107,109 if i==-1 else 118)
            lift=.339*(arc(f,32,42)+arc(f,64,74)+arc(f,107,118) if i==1 else arc(f,45,55)+arc(f,76,85)+arc(f,97,109))
            feet.append((bx,.507*i,.285+lift))
        other=h+curve(f,(1,1.08,.36,.932),(26,1.223,.268,.85),(45,.862,.657,.956),
                      (55,.412,1.23,.126),(66,1.28,.345,.638),(76,.195,1.282,.322),
                      (91,.574,1.08,.357),(111,1.23,.513,.953),(133,1.08,.36,.932))
        koa(f,h,torso=(0,lean,-19-15*arc(f,64,88)),gaze=(4*sin(f*.226),2+9*arc(f,72,89),-32),
            hands=(hand,other),handrot=(rot,(0,-7,-16)),feet=feet,tailwave=12*sin(f*.177),scarfwave=13*sin(f*.253))
        # The sentry whips the blade over its helm, yields, then retreats.
        ox,oz,turn=curve(f,(1,3.337,1.971,-37),(16,3.46,1.817,-28),(28,3.642,1.476,-15),
                    (39,3.103,1.953,-21),(46,2.631,1.677,-43),(50,2.595,1.453,-51),
                    (56,2.915,2.042,-28),(68,3.062,1.865,-27),(76,3.026,1.624,-32),
                    (80,3.627,2.248,-7),(86,4.361,1.903,-19),(90,4.399,1.296,-9),(104,4.19,1.763,-21),(133,3.565,1.865,-31))
        ex,ey,ez,beta=curve(f,(1,2.285,-.959,2.873,117),(16,2.603,-.946,3.047,93),
                   (28,3.705,-1.295,3.521,32),(34,3.061,-1.464,4.11,51),
                   (39,2.325,-1.393,4.337,87),(43,1.591,-1.249,3.966,123),
                   (45,1.458,-1.015,3.446,137),(46,1.41,-1.038,3.171,145),
                   (49,1.181,-.931,3.014,148),(55,1.886,-.771,4.218,102),
                   (62,2.799,-1.259,3.554,61),(72,2.673,-1.333,2.882,73),
                   (76,2.472,-1.24,2.93,81),(80,3.728,-1.484,3.706,54),
                   (88,4.453,-1.573,2.088,28),(100,3.833,-1.24,2.297,75),
                   (116,2.967,-1.077,2.712,102),(133,2.539,-.986,2.828,115),soft=.516)
        # Keep blades separated in depth until the contact beat.
        if f<46:ey-=.53*ramp(f,22,34)*(1-ramp(f,40,44))
        if f<46:ey+=.16*ramp(f,40,44)*(1-ramp(f,45,46))
        ey-=.243*arc(f,55,79)
        rivalhand=V((ex,ey,ez));rarc=slash_at(beta)
        apply(rival,rivalhand,rarc,f=f)
        back[f]=armpos(rivalhand,rarc,3.149,-.051,0)
        glint[f]=armpos(rivalhand,rarc,2.855,-.051,.088)
        enemyfeet=[]
        for i in (-1,1):
            rel=.76*ramp(f,29 if i==-1 else 40,39 if i==-1 else 53)
            rel-=1.781*ramp(f,76,87)-.761*ramp(f,106 if i==-1 else 119,117 if i==-1 else 128)
            lift=.44*arc(f,76,87)+.291*(arc(f,29,39)+arc(f,106,117) if i==-1 else arc(f,40,53)+arc(f,119,128))
            enemyfeet.append((3.336+i*.541-rel,.126-i*.397,.285+lift))
        offhand=(ox+.871+.343*arc(f,76,99),-.799,oz+.484+.441*sin(f*.154))
        foe.pose(f,(ox,.073,oz),enemyfeet,(rivalhand,offhand),9+12*arc(f,24,41)-26*arc(f,76,88),turn,
                 (3+7*sin(f*.145),2,-47),roll=13*arc(f,76,92)-8*arc(f,37,53),dirs=((0,-beta,0),(0,0,-21)))
        cx,cz,w=curve(f,(1,.17,2.826,15.086),(27,.426,3.358,16.777),(38,.177,3.639,17.272),(41,.158,3.57,16.993),
                   (46,-.062,2.895,13.579),(54,.136,3.59,16.361),(68,.322,3.432,16.115),
                   (76,.568,2.998,14.645),(85,1.441,3.088,16.202),(98,1.03,2.813,15.736),(133,.24,2.872,15.261))
        camera(f,(cx+.132*arc(f,76,80),0,cz-.147*arc(f,46,49)),w,offset=(3,-24,3.591))
    dashline('Moon edge',back,34,46,foe.fire,.127)
    dashline('Moon edge • light',glint,34,46,pearl,.048)
    dashline('Parry edge',tip,41,54,glow,.064,4)
    dashline('Counter • gold',rim,65,79,heat,.191,6)
    dashline('Counter • core',tip,65,79,flash,.08,6)



def keeper():
    setup(8.25,'Keeper • four-fist rhythm',hero=False)
    enemy=Sentinel(giant=True)
    combatmarks((1,'Read the seals'),(14,'Violet tell'),(30,'Left jab'),(41,'Ice tell'),(49,'Cross'),
                 (67,'Red tell'),(84,'Uppercut'),(112,'Solar tell'),(139,'Lift'),(151,'Hammerfall'),(169,'Recovery'))
    # Follow the fight from a near-player camera. Distinct silhouettes and
    # hovering glyphs identify the next active arm even in the hold beats.
    punch=[(111,140,151,161,185),(34,45,49,52,69),(10,25,30,32,46),(66,80,84,91,113)]
    pupils=[flash,glow,mat('Bramble','F888FA',1.6),heat]
    for j,(x,y,z) in enumerate([(-1.499,-3.37,1.067),(1.007,-4.02,4.055),(-1.517,-3.941,3.006),(1.37,-3.427,6.057)]):
        t=punch[j][2]
        if not j:continue
        halo('Rush • air',(x,y,z),t,8,1.67,pupils[j],rxyz(84,17,21),width=.025)
        flecks('Rush • bursts',(x,y,z),t,12,.743)
    ground=(-1.499,-3.37,.061)
    for delay,m,w in ((0,flash,.077),(1,heat,.057),(5,gold,.03)):
        halo('Hammerfall • ripple',ground,151+delay,17,4.675-.32*delay,m,width=w)
    flecks('Hammerfall • rocks',ground,151,28,1.467,True)
    flecks('Hammerfall • flash',ground,151,32,1.723)
    # Rotating four-way compass above the shoulders.
    dial=ctrl('Sun dial')
    ring('Sun dial • outer',3.801,.074,.054,gold,p=dial)
    ring('Sun dial • shadow',3.691,.024,.044,lightgold,p=dial)
    for k in range(12):
        r=k*pi/6
        o=b(dial,'Sun dial • tooth',(3.743*cos(r),3.743*sin(r),0),(.652 if k%3==0 else .26,.144,.136),lightgold,.026,(0,0,k*30))
        if k%3==0:
            b(dial,'Sun dial • emblem',(4.159*cos(r),4.159*sin(r),0),(.348,.348,.174),pupils[k//3],.029,(0,0,k*30+45))
    path=[{} for j in range(4)]
    trails=[{} for j in range(4)]
    tele=ctrl('Hammerfall • landing target')
    ring('Landing • border',1.82,.042,.027,heat,p=tele)
    for j in range(4):ring('Landing • warning',1.64,.125,.03,flash,p=tele,k=12,start=j*pi/2,end=j*pi/2+1.18)
    # Origins, anticipation, contact and follow-through in stage space.
    targets=[
        ((-4.081,.263,5.91),(-3.413,1.122,8.949),(-1.499,-3.37,1.344),(-1.499,-3.37,1.344)),
        ((4.015,.298,5.811),(4.724,1.601,6.484),(1.007,-4.02,4.055),(.824,-3.983,4.189)),
        ((-3.283,-.326,2.63),(-3.903,.752,2.89),(-1.517,-3.941,3.006),(-1.635,-3.831,3.037)),
        ((3.351,-.409,2.532),(3.971,-.119,1.493),(1.37,-3.427,6.057),(1.683,-2.983,6.716))]
    for f in range(1,N+2):
        x,y,z,twist=curve(f,(1,0,1.197,2.767,8),(15,-.077,1.27,2.65,10),(25,-.305,1.416,2.302,-11),
                   (30,-.462,.687,2.358,27),(37,.064,1.083,2.627,11),(44,.205,1.539,2.72,30),
                   (49,.609,.876,2.211,-22),(57,.467,.966,2.237,-16),(66,.17,1.211,2.68,4),
                   (79,.581,1.038,1.916,25),(84,.24,.669,3.142,-19),(91,.176,.859,3.207,-17),
                   (101,.124,1.148,2.43,8),(112,.057,1.219,2.536,9),(131,.23,1.437,2.893,-4),
                   (140,.069,1.55,3.031,-9),(145,-.217,1.287,2.895,2),(151,-.636,.264,1.754,24),
                   (157,-.578,.301,1.827,22),(169,-.39,.676,2.223,15),(183,.01,1.201,2.84,7),(199,0,1.197,2.767,8),soft=.795)
        lean=key(f,(1,5),(25,-6),(30,16),(44,-5),(49,20),(60,9),(79,13),(84,-15),(95,-3),(113,6),(141,-11),(151,32),(160,26),(181,4),(199,5))
        hip=V((x,y,z))
        poses=[];dirs=[];charges=[]
        for j,(a,b1,c,d,e) in enumerate(punch):
            i=(-1,1)[j%2]
            idle,wind,hits,rest=[V(v) for v in targets[j]]
            idle+=V((.16*sin(.133*f+j*2.33),.11*sin(.121*f+j),.195*cos(.183*f+j)))
            idle+=V((x*.73,y*.53-.608,z-2.76))
            if j==2:idle+=V((-1.021,.53,.25))*arc(f,130,180)
            if j==1:idle+=V((.55,.32,.32))*arc(f,69,99)
            prep=ramp(f,a,b1)
            p=idle.lerp(wind,prep)
            if b1<f<=c:
                u=(f-b1)/(c-b1)
                p=wind.lerp(hits,u**1.636)
                p.x+=i*(.141 if j==2 else .721)*4*u*(1-u)
                p.z+=(.121,.626,.162,-.451)[j]*4*u*(1-u)
            elif f>c:
                p=hits.lerp(rest,ramp(f,c,d)).lerp(idle,ramp(f,d,e))
            poses.append(p)
            strength=prep*(1-ramp(f,c,e))
            tone=(.89+.165*sin(f*.67))*ramp(f,a,b1-4)*(1-ramp(f,c,c+4))
            charges.append(1.23*tone)
            tilt=(90*ramp(f,b1,c) if j==0 else -43*strength if j==3 else 9*strength)
            if j==0:tilt=tilt*(1-ramp(f,d,e))
            dirs.append((tilt,i*(4+25*strength)*(1-tilt/90 if j==0 else 1),11-i*13*(1-strength)))
            path[j][f]=p+V((.647*i,0,.385))
            trails[j][f]=p+V((.437*i,.016,-.352))
        feet=[(-1.291,.776,.285*1.46),(1.419,1.097,.285*1.46)]
        enemy.pose(f,hip,feet,poses,lean,twist,(3+.47*lean,3*sin(f*.096),7+.34*twist),roll=.26*twist,dirs=dirs,charge=charges)
        apply(dial,(0,3.163,5.157+.174*cos(.071*f)),rxyz(90,0,8)@rxyz(0,0,f*.741+58*ramp(f,112,151)),.913,f)
        target_size=.0001+ramp(f,110,124)*(1-ramp(f,151,154))
        apply(tele,(-1.499,-3.37,.052),rxyz(0,0,4.816*f),target_size,f)
        cx,cz,span=curve(f,(1,0,4.499,19.484),(25,-.241,4.291,18.243),(30,-.419,4.05,17.88),(44,.185,4.365,18.525),
            (50,.521,4.042,17.676),(66,.133,4.37,18.584),(79,.125,4.091,17.691),(86,.276,4.831,19.934),
            (101,.12,4.473,18.468),(126,-.08,4.691,21.867),(143,-.336,4.707,22.695),(151,-.692,3.544,20.647),
            (166,-.431,3.87,19.995),(185,0,4.489,19.584),(199,0,4.499,19.484))
        pulse=sum(.21*math.cos((f-t)*2.39)*(1-clamp((f-t)/7))**2 for t in (30,49,84,151) if f>=t)
        camera(f,(cx+pulse,0,cz-.72*pulse),span,offset=(4.8,-27,5.82))
    for j,(a,b1,c,d,e) in enumerate(punch):
        dashline('Rush • seam',path[j],b1,c,pupils[j],.161,6)
        dashline('Rush • core',trails[j],b1,c,pupils[j],.08,5)
