"""Aftershock 1–5. Independent world-space choreography at 24 Hz.
The same pose and contact functions locate performers, weapon tips and FX.
"""
from math import sin, cos, atan2, sqrt, pi, tau

PEAK = {1:62, 2:50, 3:75, 4:95, 5:104}
STEPS = (15,29,43,57,71,85,99)
DODGE, STRIKE, CORNER, TOUCH = 46,24,56,27
PUNCHES = (26,50,74,98)
ZERO=(0,0,0)
X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
WHITE,SKY,MINT,BLUE='FFFAE9','3EC8FF','4BFFF1','216BFF'
RED,GOLD,CORAL,ORANGE='FF1747','FFB939','FF5549','FF6F0B'
INK,ARMOR,RIM='10152A','273453','59749A'

def v(a,b,t=1):
    return (a[0]+t*b[0],a[1]+t*b[1],a[2]+t*b[2])
def sub(a,b): return v(a,b,-1)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def length(a): return sqrt(dot(a,a))
def unit(a): return v(ZERO,a,1/max(length(a),.00001))
def sat(u): return max(0,min(1,u))
def ease(u):
    u=sat(u)
    return u*u*(3-2*u)
def mix(a,b,u): return v(a,sub(b,a),u)
def rad(t): return (cos(t),sin(t),0)
def scale(h): return (h,h,h)
def axes(yaw,lean):
    c,d=cos(lean),sin(lean)
    return (c*cos(yaw),c*sin(yaw),-d),rad(yaw+pi/2),(d*cos(yaw),d*sin(yaw),c)
def point(root,axes,x,y,z):
    return v(v(v(root,axes[0],x),axes[1],y),axes[2],z)
def joint(a,b,hint,span):
    # Bend in the plane defined by the pole hint, straighten at full reach.
    w=sub(b,a)
    n=unit(w)
    pole=unit(v(hint,n,-dot(hint,n)))
    return v(mix(a,b,.5),pole,.5*sqrt(max(0,span*span-dot(w,w))))

def suit(s,n,f,root,yaw,lean,feet,hands,mode='jet',wind=.3,tilt=0):
    """Rounded runner with asymmetrical scarf, two-part limbs and visor.
    Feet are sole contacts. Hands and feet are ordered near to far.
    """
    enemy=mode=='edge'
    ghost=mode=='glass'
    dark,metal,trim,plate,accent,light,scarf={
        'jet': ('111733','263864','486496','CADFFA','1B92BB',MINT,'FF6A35'),
        'edge': ('1D122C','451737','9E3353','D05650','8B143D','FF495C','FF204B'),
        'glass': ('16619E','308BCC','91D7FF','C6F6FF','65F6FF','E5FFFF','20D9FD')
    }[mode]
    ax=axes(yaw,lean)
    forward=rad(yaw)
    side=ax[1]
    def p(x,y,z):return point(root,ax,x,y,z)
    def box(k,q,dim,c,gl=0,r=None,kind='box',lite=True):
        s.obj(n+k,kind,q,dim,c,r if r is not None else (0,lean,yaw),gl,lite)
    def line(k,a,b,w,c,g=0,kind='box',lite=True):
        s.line(n+k,a,b,w,c,g,lite,kind)
    box('hips',root,(.64,.86,.45),dark)
    box('chest',p(0,0,.72),(.73,1.05,1.04),metal)
    box('plate',p(.06,0,.96),(.78,1.12,.49),accent)
    box('belt',p(0,0,.28),(.76,1.03,.14),trim)
    box('beltlamp',p(.395,0,.28),(.035,.36,.084),light,1)
    box('insignia',p(.465,0,.96),(.04,.26,.26),light,2,(.79,lean,yaw))
    box('muffler',p(0,0,1.31),(.84,1.04,.26),scarf)
    hyaw=yaw+.07*sin(f*.11)
    pitch=lean*.42+tilt
    headcenter=p(.035,0,1.91)
    head=axes(hyaw,pitch)
    def hat(x,y,z):return point(headcenter,head,x,y,z)
    def helm(k,a,d,c,gl=0,kind='box'):
        box(k,a,d,c,gl,(0,pitch,hyaw),kind)
    helm('helmet',headcenter,(.95,1.05,.98),plate)
    helm('crest',hat(-.08,0,.5),(.91,.33,.1),accent)
    helm('visor',hat(.205,0,.05),(.67,1.105,.45),dark)
    helm('glow',hat(.55,0,.05),(.055,1.015,.091),light,2)
    helm('chin',hat(.47,0,-.29),(.065,.42,.155),metal)
    for j,sign in enumerate((-1,1)):
        prefix=str(j)
        sy=sign*(-1 if enemy else 1)
        helm(prefix+'lens',hat(.285,sy*.56,.05),(.48,.035,.084),light,2)
        helm(prefix+'ear',hat(-.22,sy*.56,.01),(.39,.16,.49),metal)
        helm(prefix+'earlamp',hat(-.22,sy*.65,.01),(.21,.055,.26),light,1)
        hip=p(0,sy*.26,0)
        foot=feet[j]
        ankle=v(foot,Z,.24)
        knee=joint(hip,ankle,v(forward,side,.2*sy),1.36)
        line(prefix+'thigh',hip,knee,.407,dark)
        line(prefix+'shin',knee,ankle,.36,metal)
        line(prefix+'bootwrap',mix(knee,ankle,.40),mix(knee,ankle,.57),.405,accent)
        box(prefix+'knee',knee,(.39,.42,.42),trim,0,(0,0,yaw),'ball')
        sole=v(foot,forward,.09)
        box(prefix+'boot',v(sole,Z,.18),(.69,.44,.265),dark,0,(0,0,yaw))
        box(prefix+'sole',v(sole,Z,.047),(.70,.453,.094),light,1,(0,0,yaw))
        shoulder=p(0,.665*sy,1.04)
        hand=hands[j]
        pole=v(v((0,0,-.74),forward,-.86),side,.39*sy)
        elbow=joint(shoulder,hand,pole,1.36)
        line(prefix+'bicep',shoulder,elbow,.37,dark)
        box(prefix+'shoulder',shoulder,(.6,.52,.59),plate,0,kind='ball')
        line(prefix+'lower',elbow,hand,.396,accent)
        line(prefix+'cuff',mix(elbow,hand,.61),mix(elbow,hand,.77),.443,light,1)
        box(prefix+'fist',hand,(.466,.43,.437),metal)
        box(prefix+'knuckle',v(hand,forward,.21),(.12,.418,.36),plate)
    # Twin tails with phase delay. Narrow tips give direction even on Lite.
    for j in range(2):
        old=p(-.31,(j-.5)*.3,1.35)
        for k in range(1,6):
            a=k*.2
            b=p(-.32-(.85+wind*1.45)*a,(j-.5)*(.25+.49*a)+.11*a*sin(f*.21-k),
                1.33-(1.14-wind)*a+.22*a*sin(f*.30-k*.93+j*1.3))
            line('tail%d_%d'%(j,k),old,b,.224-.14*a,scarf,0,'box',j==0)
            old=b
    return headcenter

def star(s,n,p,r,c,f=0):
    for j,(d,w) in enumerate(((Z,1),(X,.79),((.7,0,.7),.4),((-.7,0,.7),.42))):
        s.line(n+str(j),v(p,d,-r*w),v(p,d,r*w),max(.016,r*.046*w),c,3,j<2)
    s.obj(n+'core','gem',p,(.22*r,.23*r,.35*r),WHITE,(0,f*.3,0),4)

def terrace(s,z,wet=False):
    for j in range(3):
        for l in range(9):
            k=9*j+l
            a=(l-4)*1.86+.19*(j%2)
            b=(j-1)*2.08
            mat=('164261','214F72','245979','184060') if wet else ('342634','443242','28243A','39304A')
            s.obj('pave%d'%k,'box',(a,b,z-.065),(1.824,2.04,.13),mat[(k*5+j)%4])
            if wet:
                t=v((a,b,z),(.28*cos(k),.62*sin(k*1.67),.006))
                s.obj('pool%d'%k,'rod',t,(1.19+.25*cos(k),.66,.011),'286789',(0,0,.4*sin(k)))
                s.obj('sky%d'%k,'box',v(t,(.055,.09,.012)),(.44+.21*sin(k),.043,.012),'65B8CF',
                      (0,0,.4*sin(k)),0,False)
    for j in (-1,1):
        s.obj('bank%d'%j,'box',(0,j*3.2,z-.015),(16.7,.15,.21),ARMOR)
        s.obj('rim%d'%j,'box',(0,j*3.19,z+.094),(16.6,.048,.022),SKY if wet else ORANGE,glow=1)

def crown(s,n,p,age):
    # Each petal starts at the rock, crests, and lands on the same surface.
    t=age/16
    for r in range(2):
        u=(age-r*4)/23
        if 0<=u<=1:
            s.ring(n+'r%d_'%r,v(p,Z,.028),.24+1.66*(1-(1-u)**2),
                   .069*(1-u)+.009,SKY if r else MINT,1,lite=not r,n=18)
    if t>=1:return
    h=4*t*(1-t)
    a=.21+.92*t
    b=.74+.59*t
    for j in range(11):
        r=tau*j/11
        d=rad(r)
        lo=v(p,d,a)
        mid=v(v(p,d,b-.125),Z,.36*h)
        tip=v(v(p,d,b+.33*t),Z,(.74+.64*(.5+.5*sin(j*9.3)))*h)
        w=.227*(1-t)+.029
        k=n+'j%d_'%j
        s.line(k+'heel',lo,mid,w,BLUE,1)
        s.line(k+'water',mid,tip,w*.81,SKY,1,True,'cone')
        s.line(k+'lace',mid,v(v(p,rad(r+tau/11),b-.125),Z,.36*h),w*.4,MINT,2,False)
        drop=v(v(tip,Z,.16+.18*h),d,.16*t)
        s.obj(k+'pearl','ball',drop,(w*.59,w*.59,w*.87),WHITE,(0,.45,r),2)
        s.obj(k+'mist','gem',v(v(drop,d,.51*t),Z,.77*h),scale(w*.55),SKY,(t,r,0),2,False)

def stepfoot(j,f):
    idxs=list(range(j,len(STEPS),2))
    if f<STEPS[j]:
        a=(( -6.72 if j else -5.79),(-.39 if not j else .39),.16)
        b=(-6.1+2.02*j+.49,a[1],a[2])
        u=ease((f-(STEPS[j]-14))/14)
        return v(mix(a,b,u),Z,.68*sin(pi*u))
    prev=max(k for k in idxs if f>=STEPS[k])
    a=(-6.1+2.02*prev+.49,(-.39 if not j else .39),.16)
    if prev==6:return a
    target=5.24 if prev==5 else a[0]+4.04
    u=sat((f-STEPS[prev]-8)/(16 if prev==5 else 20))
    return v((a[0]+(target-a[0])*ease(u),a[1],a[2]),Z,.93*sin(pi*u))

def thunder(s,f):
    terrace(s,.14,True)
    speed=ease((f-4)/14)*(1-ease((f-98)/15))
    x=-6.1+12.12*sat((f-15)/84)
    stride=(f-15)/14*pi
    lean=.09+.42*speed+.32*sin(pi*sat(f/15))
    root=(x,0,1.64-.19*speed-.19*cos(2*stride-.4)*speed-.32*sin(pi*sat(f/15)))
    feet=[stepfoot(j,f) for j in range(2)]
    hands=[]
    for j in range(2):
        thrust=(2*j-1)*cos(stride-.6)*speed
        hands.append(v(root,(.68+thrust*1.09,(2*j-1)*.755,.31+.76*max(0,thrust)+.29*abs(thrust))))
    suit(s,'R',f,root,-.13,lean,feet,hands,wind=speed,tilt=-.12*speed)
    for k,hit in enumerate(STEPS):
        if 0<=f-hit<=26:
            crown(s,'wake%d_'%(k%2),stepfoot(k%2,hit),f-hit)
    for j in range(12):
        t=(f/11+j*.1821)%1
        if speed>.1 and x>-5:
            p=v(root,(-min(.5+3.6*t,x+7.0),1.1*cos(j*2.7),.19+1.16*sin(j*2.8)))
            s.line('rush%d'%j,p,v(p,X,-min(.85*speed,.1+sin(pi*t))),.014+.031*sin(pi*t),
                   (BLUE,SKY,MINT)[j%3],1,j<5)

def katana(s,a,b,n='sword',tint=RED):
    d=unit(sub(b,a))
    guard=unit((d[2],0,-d[0]))
    hilt=v(a,d,.31)
    s.line(n+'handle',v(a,d,-.54),hilt,.135,INK,0)
    s.line(n+'tsuba',v(hilt,guard,.46),v(hilt,guard,-.46),.127,GOLD,1,True,'box')
    s.line(n+'blade',hilt,v(b,d,-.33),.185,'9CAFDB',0,True,'box')
    s.line(n+'tip',v(b,d,-.37),b,.23,tint,2,True,'cone')
    s.line(n+'ridge',v(hilt,guard,-.118),v(v(b,d,-.32),guard,-.118),.068,tint,3)
    s.line(n+'white',v(hilt,Y,-.114),v(b,Y,-.037),.038,WHITE,3)
    s.obj(n+'pommel','gem',v(a,d,-.55),(.21,.21,.29),tint,(0,0,0),2)

def dodge(s,f):
    step=ease((f-30)/14)
    land=sin(pi*step)
    crouch=ease((f-13)/16)*(1-ease((f-66)/26))
    root=(-1.03-3.86*step,-.71*step,1.47-.28*crouch+.72*land)
    lean=.14+.20*crouch-.67*land
    def stance(name,t,p,angle,mode):
        feet=[v((p[0],p[1],.04+.89*land*(mode!='glass')),d)
              for d in ((.65,-.44,0),(-.62,.49,0))]
        hands=[v(p,(.73,-.83,.38)),v(p,(1.12,.23,1.38))]
        suit(s,name,t,p,-.45,angle,feet,hands,mode,.3+land*(mode!='glass')*.67)
    stance('hero',f,root,lean,'jet')
    glass=(-1.03,0,1.19)
    if 31<=f<46:
        stance('echo',30,glass,.34,'glass')
    # Pivot chosen so the first blade contact is precisely on the upper mask.
    head=point(glass,axes(-.45,.34),.035,0,1.91)
    impact=point(head,axes(-.45+.07*sin(30*.11),.34*.42),.538,-.18,.22)
    theta=.45
    blade=3.56
    wrist=v(impact,(-cos(theta),0,sin(theta)),-blade)
    def swipe(t):
        swing=ease((t-32)/23)
        peak=ease(14/23)
        windup=ease(t/26)
        rest=ease((t-68)/39)
        ang=theta+2.29*(peak-swing)-.56*(1-windup)+1.49*rest
        palm=v(wrist,((peak-swing)*.78+1.01*rest,0,.21*(peak-swing)-.23*rest))
        return palm,v(palm,(-cos(ang),0,sin(ang)),blade)
    palm,tip=swipe(f)
    lunge=ease((f-28)/20)*(1-ease((f-68)/40))
    eroot=(4.71-.41*lunge,-.16,1.52-.32*lunge)
    suit(s,'foe',f,eroot,-pi+.39,.16+.3*lunge,[(4.10-.65*lunge,-.61,.04+.34*sin(pi*lunge)),(5.28,.26,.04)],
         [palm,v(eroot,(.40+.24*lunge,.57,.54))],'edge',.79*lunge)
    katana(s,palm,tip)
    if 33<=f<65:
        for j in range(9):
            if f-j<=32 or f-j>55:continue
            a,b=swipe(f-j)
            c,d=swipe(f-j-1)
            for k,h in enumerate((1,.9,.72,.57)):
                s.line('arc%d_%d'%(j,k),mix(a,b,h),mix(c,d,h),(.126-.012*j)*(1-.19*k),
                       (WHITE,RED,'D21A5C',RED)[k],3 if not k else 1,k<2)
    if 31<f<50:
        u=sat((f-31)/19)
        for j in range(9):
            q=(-1.7,-.46+.55*cos(j),1.86+1.32*sin(j*4))
            s.line('flick%d'%j,v(q,X,-3.3*u),v(q,X,-3.3*ease(u*.71)-.016),.021,SKY,2,False)
    age=f-DODGE
    if age<0:return
    if age<10:
        star(s,'nick',impact,1.75*(1-age/10),WHITE,age)
        s.ring('cross',impact,.12+age*.22,.11*(1-age/10),SKY,2,normal=(.45,-1,.31),n=18)
    # Inherit the silhouette before the pieces disperse away from the hit.
    for j in range(92):
        t=age/24
        if age>39+int(12*cos(j*8)):continue
        z=.21+3.38*((j*.618)%1)
        a=j*2.4
        src=(-1.06+.13*z+cos(a)*(.43+.27*(z<1.4)),.54*sin(a),z)
        vx=-1.21+2.38*cos(a)+.9*sin(j*18)
        vy=2.24*sin(a)
        vz=1.58+3.54*sin(j*6.58)
        height=z+vz*t-10*t*t
        if height<0:
            hit=(vz+sqrt(vz*vz+40*z))/20
            rest=max(0,t-hit)
            height=.07+max(0,(20*hit-vz)*.27*rest-10*rest*rest)
            t=hit+.37*rest
        q=(src[0]+vx*t,src[1]+vy*t,max(.06,height))
        w=(.083+.069*(1+cos(j*9.1)))*sat((40+int(12*cos(j*8))-age)/6)
        rot=(t*7+j,t*11-j*.4,j+t*9) if height>.16 else (pi/2,0,j)
        s.obj('splinter%d'%j,'gem' if j%3 else 'wedge',q,(w,w*.52,w*2.28),
              ('2BA1DB',SKY,MINT,'B9F8FF','87BFFF')[j%5],rot,2 if j%4==2 else 0,j%3!=1)

def seam(t):
    # Exact corner, with both faces inset by the same distance.
    if t<CORNER:return mix((-3.51,-2.44,.165),(1.43,2.37,.165),sat((t-STRIKE)/32))
    return mix((1.43,2.37,.165),(3.49,2.37,5.84),sat((t-CORNER)/28))

def molten(s,f):
    terrace(s,.13)
    for j in range(6):
        x=2.11*(j-2.5)+.99
        for k in range(3):
            s.obj('basalt%d%d'%(j,k),'box',(x,2.77,1.113+2.005*k),(2.079,.72,1.98),
                  ('393048','302638','484051','453744')[(j+k)%4])
        s.obj('cap%d'%j,'box',(x,2.65,6.17),(2.078,1.01,.163),INK)
        s.obj('caplit%d'%j,'box',(x,2.14,6.17),(1.69,.039,.061),ORANGE,glow=1)
    for r,x in enumerate((-5.42,7.38)):
        s.obj('rail%d'%r,'box',(x,2.58,3.12),(.19,1.11,6.23),INK)
        s.obj('guide%d'%r,'box',(x,2.016,3.11),(.064,.035,5.32),ORANGE,glow=1)
    blow=ease((f-9)/15)
    rec=ease((f-57)/48)
    lock=blow*(1-rec)
    root=(-6.01+.28*lock,-.81,1.54-.34*lock)
    palm=(-5.74+.87*lock,-1.54,2.89-1.04*lock)
    suit(s,'hero',f,root,-.31,.09+.42*lock,[(-5.43+.45*lock,-1.41,.14+.25*sin(pi*lock)),(-6.63,-.45,.14)],
         [palm,v(root,(-.59*lock,.71,.61))],wind=lock*.72)
    start=seam(STRIKE)
    d=sub(start,(-4.87,-1.54,1.85))
    def slash(a):
        u=ease((a-9)/15)
        ang=atan2(d[2],d[0])+2.9*(1-u)+2.16*ease((a-57)/48)
        h=(-5.74+.87*u*(1-ease((a-57)/48)),-1.54,2.89-1.04*u*(1-ease((a-57)/48)))
        return v(h,(length((d[0],0,d[2]))*cos(ang),d[1],length((d[0],0,d[2]))*sin(ang)))
    katana(s,palm,slash(f),tint=GOLD)
    if 10<=f<32:
        for j in range(7):
            if 10<=f-j<=24:
                s.line('launch%d'%j,slash(f-j-1),slash(f-j),.162-.019*j,ORANGE,3)
    if f<STRIKE:return
    # Three nested widths leave a charred border when the core cools.
    for j in range(30):
        t=STRIKE+2*j
        if f<=t:break
        a,b=seam(t),seam(min(f,t+2))
        normal=Z if t<CORNER else (0,-1,0)
        hot=sat((t+42-f)/35)
        tangent=sub(b,a)
        rot=(0,0,atan2(tangent[1],tangent[0])) if t<CORNER else (0,-atan2(tangent[2],tangent[0]),0)
        def stripe(name,offset,width,color,glow):
            size=(length(tangent)+.003,width,.016) if t<CORNER else (length(tangent)+.003,.016,width)
            s.obj(name+str(j),'box',v(mix(a,b,.5),normal,offset),size,color,rot,glow)
        stripe('char',-.019,.476,INK,0)
        stripe('fusion',0,.261,'FF3D0B',1)
        if hot>0:
            stripe('white',.019,.137*hot,'FFE153',4)
        if not j%2 and t!=CORNER:
            crack=unit((-.73,.66,0) if t<CORNER else (.95,0,-.40))
            h=1 if j%4 else -1
            drift=v(v(a,crack,h*(.67+.29*sin(j*12))),unit(sub(b,a)),.19)
            w=.021+.053*hot
            s.line('spur%d'%j,a,drift,w,ORANGE,1,False)
            s.line('tail%d'%j,drift,v(v(drift,crack,h*.27),unit(sub(b,a)),-.125),w*.76,RED,1,False)
    if f<=94:
        # Sparks are launched from the moving contact, with a fixed world
        # acceleration even when the contact switches from floor to wall.
        tip=seam(f)
        star(s,'travel',v(tip,(0,-.14,.18)),1.02*(1+.21*cos(f*2))*(1-ease((f-84)/11)),WHITE,f)
        normal=Z if f<CORNER else (0,-1,0)
        s.ring('rays',v(tip,normal,.17),.48+.175*sin(f*.51),.067,ORANGE,2,normal,n=18)
    for j in range(74):
        age=(f+j*7)%19
        birth=f-age
        if not STRIKE<=birth<=84:continue
        t=age/24
        face=birth>=CORNER
        k=j*2.75+birth*6.47
        speed=1.75+(1+sin(4.4*k))*1.03
        vel=(speed*cos(k)-.46,-2.54+1.36*sin(k) if face else speed*sin(k),1.5+2.51*cos(k*3.07)+(0 if face else 2.53))
        p=v(v(seam(birth),vel,t),Z,-8*t*t)
        if p[2]<.15 or p[1]>2.37:continue
        w=.023+.046*(1-age/19)
        end=v(p,v(vel,Z,-16*t),.034+.029*sin(k))
        if end[2]>.14 and end[1]<2.4:
            s.line('slag%d'%j,p,end,w,(ORANGE,'FFD05C',RED,WHITE)[j%4],2,j%3!=1,'cone')

POOL=.67
RADIUS=4.26
TOUCHPOINT=(POOL-RADIUS,0,.194)
def distance_to_ice(p,d,r):
    q=sub(p,(POOL,0,p[2]))
    h=dot(q,d)
    return -h+sqrt(max(0,h*h+r*r-dot(q,q)))

def frost(s,f):
    # A growing disk tangent to the left bank remains inside the water.
    center=(POOL,0,.089)
    s.obj('reservoir','rod',center,(2.038*RADIUS,2.038*RADIUS,.173),'133F68')
    s.ring('poolEdge',v(center,Z,.017),RADIUS+.09,.179,'496592',0,n=32)
    for j in range(24):
        d=rad(j*tau/24)
        p=v(center,d,RADIUS+.18)
        s.obj('bankrock%d'%j,'rock',p,(.42,1.07,.23+.31*(1+sin(j*8.43))),
              (ARMOR,'485472','34436A')[j%3],(0,0,j*tau/24),0,False)
    lower=ease((f-5)/22)
    lift=ease((f-52)/37)
    kneel=lower*(1-lift)
    root=(-5.38+.26*kneel,.61,1.46-.64*kneel)
    touch=v(TOUCHPOINT,(-.145,0,.343))
    palm=mix((-4.64,.061,2.23),touch,kneel)
    palm=v(palm,Z,.73*lift)
    suit(s,'hero',f,root,-.17,.18+.69*kneel,[(-4.68,.19,.021),(-6.02,1.05,.021)],
         [palm,v(root,(-.42*kneel,.79,.44))],wind=.28+.38*lift,tilt=.34*(1-lift))
    # Last vertex of the taper coincides with the water at frame 27.
    fingertip=v(palm,(.145,0,-.343))
    s.line('finger',palm,fingertip,.174,MINT,1,True,'cone')
    if f<TOUCH:return
    freeze=ease((f-TOUCH)/57)
    radius=RADIUS*freeze
    if radius>.001:
        s.obj('ice','rod',v(TOUCHPOINT,(radius,0,-.011)),(radius*2,radius*2,.021),'215584')
        s.ring('front',v(TOUCHPOINT,(radius,0,.013)),radius,.037,MINT,2,n=32)
    if f<43:star(s,'touch',TOUCHPOINT,.73*(1-(f-TOUCH)/16),MINT,f)
    # Geometric clipping against BOTH disks, including every child branch.
    def vein(name,a,d,span,w,c,lite=True):
        d=unit(d)
        q=sub(a,v(TOUCHPOINT,X,radius))
        q=(q[0],q[1],0)
        if dot(q,q)>radius*radius+.00001:return a
        h=dot(q,d)
        k=min(span,distance_to_ice(a,d,RADIUS-.031 if a!=TOUCHPOINT else RADIUS),
              -h+sqrt(max(0,h*h+radius*radius-dot(q,q))))
        if k<.003:return a
        tail=v(a,d,k)
        s.line(name,a,tail,w,c,2,lite)
        return tail
    for j in range(11):
        angle=(j-5)*.248
        p=TOUCHPOINT
        for k in range(5):
            bend=angle+(.103 if k%2==0 else -.121)
            span=RADIUS*2*cos(angle)*.206
            name='branch%d_%d'%(j,k)
            nxt=vein(name,p,rad(bend),span,.086-k*.012,'D8FEFF')
            if length(sub(nxt,p))<.004:break
            if k:
                side=angle+1.03*(-1 if (j+k)%2 else 1)
                fork=vein(name+'a',p,rad(side),span*.49,.043,MINT)
                if length(sub(fork,p))>.13:
                    vein(name+'b',mix(p,fork,.63),rad(side-.84),span*.25,.025,'95F0FF',False)
            if length(sub(nxt,p))<span-.01:break
            p=nxt
    if f<67:return
    # Sixfold blossom, then successively taller interior blades of ice.
    for j in range(25):
        tier=j//12
        a=j*tau/12+.29*tier
        u=ease((f-67-tier*6-(j%4)*2)/16)
        if u<=0:continue
        r=0 if j==24 else (1.42 if tier==0 else .57)
        base=(POOL+r*cos(a),r*sin(a),.181)
        h=(1.78+.46*cos(j*pi)) if not tier else (3.43+.56*cos(j*5) if j<24 else 4.7)
        spread=.75 if not tier else (.38 if j<24 else 0)
        axis=(sin(spread)*cos(a),sin(spread)*sin(a),cos(spread))
        p=v(base,axis,h*u*.46)
        w=(.68+.25*tier)*u
        s.obj('crystal%d'%j,'gem',p,(w,w,h*u),('3F9CE7','7BDAF8','1A55C8')[j%3],(0,spread,a))
        top=v(base,axis,h*u*.954)
        s.line('facet%d'%j,v(p,rad(a+1.57),w*.5),top,.049*u,MINT,2,j%2==0)
        if j%3==0:
            s.obj('halo%d'%j,'gem',top,scale(.12*u),WHITE,(0,spread,a),3)
    for j in range(31):
        t=((f-67)*.024+j*.831)%1
        a=t*2.8+j*2.317
        q=v((POOL,0,.216+t*4.07),rad(a),1.12+2.73*(j%5)/5)
        w=.133*sin(pi*t)*ease((f-67)/21)
        if w>.01:s.obj('flake%d'%j,'gem',q,(w,w*.58,w*1.89),WHITE,(0,j*.21+t*3,a),2,False)

def target(s,f,recoil):
    base=(2.49,.29,.29)
    yaw=-pi+.82
    bend=-.43*recoil
    ax=axes(yaw,bend)
    def p(x,y,z):return point(base,ax,x,y,z)
    for j in range(3):
        s.obj('stand%d'%j,'rod',(2.49,.29,.081+.118*j),(1.84-.34*j,1.84-.34*j,.136),
              (INK,'FDB24E',ARMOR)[j],glow=1 if j==1 else 0)
    s.line('post',base,p(0,0,1.84),.447,'664131',0)
    s.line('body',p(0,0,1.19),p(0,0,2.79),1.218,'B45627',0)
    for j in range(2):
        h=1.27+j*1.405
        s.line('band%d'%j,p(0,0,h-.086),p(0,0,h+.086),1.257,INK,0)
        a=1-2*j
        s.line('limb%d'%j,p(0,.49*a,2.31),p(0,1.09*a,2.31),.399,'F49236',0)
        s.line('guard%d'%j,p(0,1.05*a,2.31),p(0,1.34*a,2.31),.584,'954632',0)
    s.obj('dummy','box',p(0,0,3.22),(.89,.934,.838),'EE8940',(0,bend,yaw))
    s.obj('mask','box',p(.459,0,3.27),(.102,.813,.282),INK,(0,bend,yaw))
    for j in (-1,1):
        s.obj('eyes%d'%j,'box',p(.519,.226*j,3.27),(.036,.155,.086),GOLD,(0,bend,yaw),2)
    for j in range(4):
        x=.59+.055*j
        s.line('bull%d'%j,p(x,0,2),p(x+.066,0,2),1.12-.28*j,(RED,WHITE,RED,GOLD)[j],1 if j==3 else 0)
    return p(.821,0,2)

def echo(s,f):
    age=[f-t for t in PUNCHES]
    j=max([k for k,a in enumerate(age) if a>=0] or [0])
    hit=age[j]
    u=max(0,hit)
    recoil=sin(u*.41)*max(0,1-u/17)**2*(1+j*.23)
    point=target(s,f,recoil)
    spring=ease((f-13)/13)
    brace=sin(pi*sat(f/17))
    wind=ease((f-33)/18)
    root=(-4.34+4.28*spring-1.28*wind,-.08,1.47-.27*brace-.19*spring+.16*wind)
    contact=(1.68,-.31,2.29)
    pull=(-4.21-.42*brace,-.79,2.21-.22*brace)
    arm=mix(mix(pull,contact,spring),v(root,(.971,-.71,1.02)),ease((f-26)/12))
    ft=[mix((-3.79,-.43,.031),(.58,-.53,.031),ease((f-12.6)/13)),
        mix((-4.91,.16,.031),(-.83,.47,.031),ease((f-13.4)/13))]
    ft=[v(p,(-1.22*wind,0,.49*sin(pi*wind)+.39*sin(pi*spring))) for p in ft]
    suit(s,'hero',f,root,-.086,.13+.48*spring-.49*wind,ft,[arm,v(root,(-.63*spring+.71*wind,.74,.75))],
         wind=.18+.79*spring-.67*wind,tilt=-.12)
    colors=(GOLD,MINT,'FF4CD2',ORANGE)
    # The three charges visibly release one at a time after the first contact.
    for k in (1,2,3):
        t=age[k]
        if f<26 or t>=0:continue
        charge=ease((f-26)/9)
        src=v(root,(-1.18-.71*sin(k*pi/4),-.26,2.05-(k-1)*1.14+.17*sin(f*.24+k)))
        u=sat((t+13)/13)
        p=v(mix(src,point,u*u),Z,1.32*sin(pi*u))
        w=.05+.33*charge+.27*u
        s.obj('charge%d'%k,'gem',p,(w,w,1.66*w),colors[k],(0,u*pi/2,f*.14),2)
        s.ring('seal%d_'%k,p,w,.036,colors[k],2,(.21,-1,.34),n=12)
        if u>.01:
            prev=p
            for h in range(1,7):
                b=max(0,u-h/21)
                q=v(mix(src,point,b*b),Z,1.32*sin(pi*b))
                if length(sub(prev,q))>.002:s.line('fly%d_%d'%(k,h),prev,q,.14-.018*h,colors[k],2)
                prev=q
    if hit<0 or hit>=18:return
    color=colors[j]
    t=hit/18
    amp=.88+j*.12
    origin=(1.93,-.311,2.29)
    if hit<8:
        star(s,'strobe',point,(1-hit/8)*1.56*amp,WHITE,f)
    for m in range(2):
        u=(hit-3*m)/18
        if u<0:continue
        q=v(origin,(4.47*u,-.42*u,.32*u))
        r=(.25+2.01*amp*(1-(1-u)**2))*(1-.21*m)
        s.ring('blast%d_%d_'%(j,m),q,r,.018+.145*(1-t),WHITE if m else color,3,
               normal=(1,-.42,.14),lite=not m,n=22)
    for k in range(30):
        a=k*2.399
        d=(1.42+.42*cos(k*4.1),cos(a),.76*sin(a))
        l=(1+1.32*t)*amp*(.74+.44*sin(k*.81))
        q=v(origin,d,.25+l*t)
        b=v(q,d,.019+l*.55*(1-t))
        if min(q[2],b[2])>.05:
            s.line('spl%d_%d'%(j,k),q,b,.015+.087*(1-t),color,2,k%2==0,'cone')

def draw(s,i,f):
    (thunder,dodge,molten,frost,echo)[i-1](s,f)
