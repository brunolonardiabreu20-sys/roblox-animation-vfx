"""Five physical VFX studies. XYZ coordinates, 24 fps, deterministic frame seeking."""
from math import pi, tau, sin, cos, atan2, asin, sqrt, exp
from random import Random

PEAK = {11: 56, 12: 87, 13: 59, 14: 57, 15: 70}
Z = (0, 0, 1)
O = (0, 0, 0)


def add(a,b):
    return a[0]+b[0],a[1]+b[1],a[2]+b[2]


def sub(a,b):
    return a[0]-b[0],a[1]-b[1],a[2]-b[2]


def mul(v,x):
    return v[0]*x,v[1]*x,v[2]*x


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]


def cross(a,b):
    return a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]


def norm(a):
    return sqrt(dot(a,a))


def unit(a):
    return mul(a,1/max(1e-9,norm(a)))


def mix(a,b,t):
    return add(a,mul(sub(b,a),t))


def radial(a,r,z=0):
    return cos(a)*r,sin(a)*r,z


def clamp(x):
    return min(1,max(0,x))


def ease(x):
    x=clamp(x)
    return x*x*(3-2*x)


def ang(x,y,z):
    """Blender XYZ Euler orientation from orthonormal column vectors."""
    if abs(x[2])>.9999999:
        return atan2(-z[1],y[1]),-pi/2 if x[2]>0 else pi/2,0
    return atan2(y[2],z[2]),-asin(x[2]),atan2(x[1],x[0])


def axis(v):
    z=unit(v)
    x=unit(cross(Z if abs(z[2])<.999 else (1,0,0),z))
    return ang(x,cross(z,x),z)


def facet(s,k,a,b,c,color,g=0,lite=True,width=.026):
    """Two edge-matched right triangles build one arbitrarily oriented face."""
    u,v,w=sub(b,a),sub(c,b),sub(a,c)
    d=(dot(u,u),dot(v,v),dot(w,w))
    m=d.index(max(d))
    a,b,c=((a,b,c),(b,c,a),(c,a,b))[m]
    base=unit(sub(b,a))
    foot=add(a,mul(base,dot(sub(c,a),base)))
    z=unit(sub(c,foot))
    h=norm(sub(c,foot))
    if h<.003:
        return
    for j,p in enumerate((a,b)):
        y=base if j==0 else mul(base,-1)
        l=norm(sub(p,foot))
        if l>.003:
            s.obj(k+str(j),'wedge',mix(p,c,.5),(width,l,h),color,
                  ang(cross(y,z),y,z),g,lite)


def frozen(s,f):
    # The entire event has one clock. Even the ballistic debris is frozen
    # exactly from frame 34 through frame 78 while the camera orbits it.
    t=min(f,34) + max(0,f-78)
    age=t-17
    rng=Random(111030)
    center=(0,0,2.53)
    ice='6BFCFF'
    brass='F4A025'
    spark='FFF6CE'
    # Floor dial, with long marks every sixth of a turn.
    dial=1.8+2.83*(1-exp(-max(0,age)/9))
    for j in range(36):
        a=tau*j/36
        r=dial+(.35 if j%3==0 else .125)
        s.line('index%d'%j,radial(a,dial,.064),radial(a,r,.064),
               .085 if j%3==0 else .038,ice,1.35,j%3==0,'box')
    for j in range(3):
        s.ring('clock%d'%j,(0,0,.061),dial-.095,.034,'3685AB',1,
               start=t*.027+tau*j/3,sweep=1.86,n=14)
    for j in range(2):
        a=pi/2-t*(.012,.098)[j]
        s.line('hand%d'%j,(0,0,.074),radial(a,dial*(.55,.92)[j],.074),
               .068,'ACF8FF',1.5,True,'box')
    # A black spindle lined with heated metal breaks into angled plates.
    for j in range(19):
        a=j*2.4
        h=1-2*(j+.5)/19
        direction=radial(a,sqrt(1-h*h),h)
        v=(.096+rng.random()*.10)*max(0,age)
        shift=.66+.073*sin(.42*t) if age<0 else .54+v
        p=add(center,mul(direction,shift))
        p=(p[0],p[1],max(.12,p[2]-.0012*max(0,age)**2))
        spin=max(0,age)*.094
        rot=(.3*j+spin,a+spin,1.2*j-.68*spin)
        size=1-ease((age-27)/16)
        if size<=.001:
            continue
        s.obj('husk%d'%j,'rock',p,mul((.68,.53,.86),size),'24253D',rot)
        s.obj('gold%d'%j,'gem',p,mul((.40,.32,1.22),size),brass,rot,2.2)
    if age<0:
        for j in range(3):
            a=t*.13+j*2*pi/3
            r=1.19+.18*j-.38*ease(t/17)
            s.ring('spring%d'%j,center,r,.036,brass,1.8,
                   normal=radial(a,1,.67),n=32)
        for j in range(24):
            p=add(center,radial(2.4*j+t*.051,1+((j*.35-t*.19)%3),sin(j*3+t*.3)))
            s.obj('wind%d'%j,'gem',p,(.04,.04,.12),ice,(t*.06,0,j),1.7,False)
        return
    k=clamp(1-age/38)
    if k>0:
        r=.25+1.12*k+.72*exp(-age/3)
        s.obj('core','rock',center,(r,r,r),spark,glow=5)
        # Three sheared orbital ellipses outline the central burst.
        for j in range(3):
            a=t*.09+j*tau/3
            s.ring('event%d'%j,center,r*(.88+.24*j),.088*k,
                   (brass,ice,'FF5D1C')[j],2.1,normal=radial(a,1,.46),n=23,
                   start=age*.07+j,sweep=4.5)
    # A layered, pointed star. Distinct warm and cool planes survive the orbit.
    for j in range(28):
        h=rng.uniform(-.67,.9)
        v=radial(2.4*j,sqrt(1-h*h),h)
        l=(2.7+rng.random()*4.3)*(.14+.86*ease(age/10))*clamp(1-age/40)
        if l>.02:
            s.obj('needle%d'%j,'cone',add(center,mul(v,l*.5)),(.094*l,.094*l,l),
                  (ice,brass,spark,'FF5E16')[j%4],axis(v),2.6,j%2==0)
    for j in range(108):
        h=rng.uniform(-.53,.8)
        a=j*2.4
        d=radial(a,sqrt(1-h*h),h)
        v=rng.uniform(.091,.325)
        grav=rng.uniform(.0019,.0035)
        lag=rng.uniform(.3,3.4)
        head=age*v+.56
        p=add(center,mul(d,head))
        z=p[2]-grav*age**2
        if head>6.43 or z<.39:
            continue
        p=(p[0],p[1],z)
        w=.034+.043*max(0,sin(4*j))
        q=sub(p,mul(add(mul(d,v),(0,0,-2*grav*age)),lag))
        s.line('ember%d'%j,q,p,w,(brass,spark,'FF5916',ice)[j%4],2.7,j%3==1,'gem')
    if age<37:
        for j in range(3):
            s.ring('wave%d'%j,(0,0,.114+.04*j),.3+age*(.21+.036*j),
                   .021+.072*clamp(1-age/37),('FFAF37','FB5B24',ice)[j],1.96,
                   normal=(.18*sin(j*2),.13*cos(j*2),1) if j==1 else Z,
                   start=j*2,sweep=4.23,n=24,lite=j!=1)


class Paper:
    """Every paper facet has its own path from the summoning spiral."""
    def __init__(self,s,f):
        self.s=s
        self.f=f
        self.j=0

    def obj(self,name,kind,pos,size,color,rot=O,glow=0,lite=True):
        j=self.j
        self.j+=1
        f=self.f
        # The leading edge rolls from head to tail. Small pieces start later.
        delay=3+12*(1-pos[0]/7)+((j*59)%19)*.77
        u=ease((f-delay)/27)
        if u<1:
            a=2.39996*j+.056*f
            radius=1.67+((j*47)%41)*.104
            p=radial(a,radius,.73+((j*37)%53)*.069+.2*sin(f*.15+a))
            pos=add(mix(p,pos,u),mul(radial(a+1.24,1,.7),sin(pi*u)))
            seed=(.032,.135,.287) if kind=='wedge' else (.052,.069,.158)
            size=mix(seed,size,u)
            rot=add(rot,mul((sin(a)*2.1,cos(a)*2.4,2.2),1-u))
        self.s.obj(name,kind,pos,size,color,rot,glow,lite)

    def line(self,name,a,b,w,color,glow=1,lite=True,kind='rod'):
        v=sub(b,a)
        self.obj(name,kind,mix(a,b,.5),(w,w,norm(v)),color,axis(v),glow,lite)


def dragon(s,f):
    paper=Paper(s,f)
    t=(f-87)*tau/58
    bob=.31*sin(t)
    offset=(.45*sin(.44*t),0,bob)
    gold='FFB42C'
    ivory='FFF2C2'
    ink='400E3E'
    red='EC214F'
    ruby='A20F47'
    blaze='FF7137'
    # Neck and tail flex like one spine. Opposing folds pick up the light.
    def spine(u):
        return add(offset,(-6.37+10.22*u,
                    .48*sin(u*2.1*tau-t*.48)-.64*u**4,
                    2.38+.57*sin(1.84*tau*u-.37*t)+1.85*u**5+.38*(1-u)**7))

    def radius(u):
        return .062+.592*(sin(u*2.12)**1.55)

    segments=20
    for j in range(segments):
        u=j/segments
        a=spine(u)
        b=spine(u+1/segments)
        axis_a=unit(sub(b,a))
        axis_b=unit(cross(Z,axis_a))
        axis_c=cross(axis_a,axis_b)
        r=radius(u)
        for k in range(6):
            theta=k*tau/6+pi/6
            d=add(mul(axis_b,cos(theta)),mul(axis_c,sin(theta)))
            rim=add(mul(axis_b,-sin(theta)),mul(axis_c,cos(theta)))
            p=add(mix(a,b,.41),mul(d,r*.84))
            c=(red,blaze,red,ruby,ivory,ruby)[k]
            if j%3==0 and k!=4:
                c=(ruby,red,ruby,ink,gold,ink)[k]
            # Narrow end faces back towards the tail.
            paper.obj('scale%d_%d'%(j,k),'wedge',p,(1.16*r,norm(sub(b,a))+.18,.49*r),c,
                      ang(rim,axis_a,d),.36 if k==4 else 0,k!=0)
        q=add(b,mul(axis_c,.68*r))
        tip=add(q,add(mul(axis_a,-.49),mul(axis_c,.24+r*.81)))
        paper.line('ridge%d'%j,q,tip,.17+r*.2,gold if j%3 else ivory,.78,True,'cone')
        if j>3:
            paper.line('stitch%d'%j,add(a,mul(axis_b,-.92*r)),add(b,mul(axis_b,-1.1*r)),
                       .036,gold,1.71,False,'gem')
    # Separate far and near fans, with a folding ridge on every long feather.
    for side in (1,-1):
        root=add(spine(.70),(.02,side*.31,.45))
        flap=.29*sin(t-.5)-.52*max(0,sin(t))**2
        apex=add(root,((1.12 if side>0 else -2.08),
                      side*(1.96-.77*sin(t)),(2.61 if side>0 else 3.58)+flap))
        elbow=mix(root,apex,.54)
        elbow=add(elbow,(.53,.11*side,.45))
        base=add(root,(-.71,side*.28,.1))
        facet(paper,'sailA%d'%side,root,elbow,base,ruby)
        facet(paper,'sailB%d'%side,apex,elbow,base,red)
        for n,(a,b) in enumerate(((root,elbow),(elbow,apex))):
            paper.line('arm%d_%d'%(side,n),a,b,.225,ink,0,True,'box')
            paper.line('gilt%d_%d'%(side,n),add(a,(.045,-.08,.075)),add(b,(.045,-.08,.075)),.093,gold,1.22)
        for j in range(12):
            u=j/11
            k='fan%d_%d_'%(side,j)
            heel=mix(apex,base,u*.84)
            edge=add(mix(apex,base,min(1,u*.84+.136)),(-.29,0,-.12))
            point=add(heel,(-1.29-1.48*sin(u*pi*.91)-.36*(j%2),
                            side*(.2+.59*sin(pi*u)),
                            .38-1.19*u+.27*sin(t+.37*j)))
            ridge=add(mix(heel,edge,.5),(-.034,-.21,.11))
            facet(paper,k+'c',heel,ridge,point,(ivory,blaze,red)[j%3],.25)
            facet(paper,k+'d',edge,ridge,point,(gold,ruby,ink)[j%3],0)
            paper.line(k+'glint',ridge,point,.039,ivory,1.21,j%2==0,'gem')
        # A shorter layer of shoulder armor overlaps the primary feathers.
        for j in range(5):
            a=mix(root,elbow,j*.185)
            b=mix(root,elbow,(j+1)*.185)
            tip=add(a,(-1-.21*j,side*.38,-.31+.17*j))
            facet(paper,'mantle%d_%d'%(side,j),a,b,tip,ivory if j%2==0 else gold,.37)
        paper.line('spur%d'%side,apex,add(apex,(.23,side*.36,.51)),.216,ivory,.83,True,'cone')
    # A fox-like dragon mask built from open jaws, horns, cheek fins and brows.
    head=spine(1)
    yaw=-.48+.081*sin(t)
    def P(x,y,z):
        return add(head,(x*cos(yaw)-y*sin(yaw),x*sin(yaw)+y*cos(yaw),z))
    paper.obj('skull','rock',P(.23,0,.04),(1.88,1.66,1.59),red,(.08,-.2,yaw))
    paper.obj('mask','box',P(.87,0,-.11),(1.46,.93,.56),blaze,(0,.13,yaw))
    paper.obj('chin','box',P(.96,0,-.85),(1.75,.79,.22),ruby,(0,.19,yaw))
    paper.obj('lip','box',P(.96,0,-.734),(1.74,.80,.052),blaze,(0,.19,yaw))
    paper.obj('throat','wedge',P(.32,0,-.53),(.81,.83,.62),ink,(0,0,yaw+pi/2))
    paper.obj('nose','gem',P(1.59,0,-.13),(.68,1.04,.62),ink,(0,.15,yaw))
    for side in (-1,1):
        k='side%d_'%side
        paper.obj(k+'orbit','gem',P(.63,.632*side,.12),(.93,.34,.51),ink,(0,.23,yaw))
        paper.obj(k+'iris','gem',P(.74,.779*side,.10),(.48,.16,.23),'66FFFF',(0,.26,yaw),3.5)
        paper.line(k+'brow',P(.98,.69*side,.25),P(-.21,.81*side,.65),.174,gold,1.18,True,'cone')
        paper.obj(k+'nostril','gem',P(1.58,.417*side,-.009),(.23,.16,.17),gold,(0,0,yaw),1.72)
        for j in range(4):
            a=P(.72+j*.245,.365*side,-.32-.037*j)
            paper.line(k+'fang%d'%j,a,add(a,(.063,0,-.23-.17*(j%3==0))),.126,ivory,.89,True,'cone')
        paper.line(k+'tusk',P(1.7,.32*side,-.86),P(1.76,.40*side,-.57),.143,ivory,.81,True,'cone')
        for j in range(4):
            a=P(.29,.45*side,.55-.3*j)
            b=P(.09,.86*side,.11-.27*j)
            tip=P(-1.63+.19*j,side*(1.11-.1*j),1.35-.63*j)
            facet(paper,k+'crest%d'%j,a,b,tip,(gold,red,ivory,blaze)[j],.32)
        a,b,c=P(.04,.397*side,.52),P(-.43,.59*side,1.22),P(-1.4,.86*side,1.97)
        paper.line(k+'hornA',a,b,.32,gold,.56,True,'box')
        paper.line(k+'hornB',b,c,.37,ivory,.62,True,'cone')
        paper.line(k+'fork',b,P(-.31,.83*side,1.83),.19,gold,.93,True,'cone')
        # Flexible gold whiskers trailing behind the jaw.
        a=P(1.27,.46*side,-.28)
        for j in range(10):
            u=(j+1)/10
            b=P(1.27-2.8*u,.46*side+side*1.12*sin(u*2.7),-.28-.75*sin(5*u+.23*t))
            paper.line(k+'whisk%d'%j,a,b,.059-.031*u,gold,1.43,j<7)
            a=b
    # Tail fan and four articulated claws.
    for j in range(5):
        a=spine(0)
        facet(paper,'tail%d'%j,a,spine(.054),add(a,(-1.12,.23*(j-2),.56*(j-2)+.26*cos(t))),
              (red,gold,ivory,gold,red)[j],.31)
    for j in range(4):
        side=(1 if j%2 else -1)
        a=spine(.32+.42*(j//2)+.053*side)
        b=add(a,(-.59,.72*side,-.64+.16*cos(t+j)))
        c=add(b,(.39,.28*side,-.67))
        paper.line('upper%d'%j,a,b,.47,ruby,0,True,'box')
        paper.line('lower%d'%j,b,c,.34,red,.12,True,'box')
        for p in range(3):
            paper.line('claw%d_%d'%(j,p),c,add(c,(.52,.26*(p-1),-.26)),.149,ivory,.55,True,'cone')
    # The seal stays behind on the ground, framed by a few unbound slips.
    for j in range(3):
        s.ring('seal%d'%j,(0,0,.06),3.19+j*.19,.037,(red,ivory,gold)[j],1,
               n=22,start=f*.038+tau*j/3,sweep=1.86,lite=j!=0)
    for j in range(27):
        a=j*2.4+f*.027
        p=radial(a,4.01+(j%9)*.25,.61+((j*.81+f*.024)%3.93))
        s.obj('charm%d'%j,'wedge',p,(.022,.153,.294),ivory if j%3 else red,
              (a*.96,a,.072*f),1.08,False)


def glassstorm(s,f):
    """Counter-rotating funnels vitrify only at their common boundary."""
    rng=Random(8970)
    sand=('AD6836','F9BE56','FFEAA1','D69142')
    fire=('F62620','FF6C0A','FFDD66','ED2331')
    ice=('94FFFF','54D4FF','CDF9FF','3FFAD8')
    approach=ease((f-6)/37)
    decay=1-ease((f-74)/28)
    power=(.28+.72*ease(f/14))*decay
    for side,palette in ((-1,fire),(1,sand)):
        x=side*(4.98-3.72*approach)
        def swirl(u,theta,extra=0):
            radius=.51+.65*u+.96*u*u+extra+.135*sin(u*17+f*.23)
            return (x+side*.45*u+.22*sin(7*u-f*.08)+power*radius*cos(theta),
                    power*radius*sin(theta)+.19*cos(8*u+f*.11),
                    .13+6.24*u*power)
        if power<=.009:
            continue
        # Three crossed strands and a darker, tightly spun inner funnel.
        for j in range(4):
            phase=j*1.75+side*f*.213
            steps=33 if j<3 else 22
            prev=None
            for k in range(steps+1):
                u=k/steps
                theta=phase+side*(11*u+5*u**.62)
                p=swirl(u,theta,-.34 if j==3 else 0)
                if k:
                    w=(.123,.246,.083,.47)[j]*(.95+.41*u)*power
                    s.line('curl%d_%d_%d'%(side,j,k),prev,p,w,palette[j],
                           (1.45 if side<0 else .29) if j!=2 else 2.11,
                           j!=0,'box' if j==3 else 'rod')
                prev=p
        for j in range(52):
            # Fronts on the same helical field pull flecks upward.
            u=(j*.618+f*.021)%1
            a=2.4*j+side*(f*.17+u*9.15)
            p=swirl(u,a,.09+.55*sin(j*3.19)**2)
            v=(-side*sin(a),side*cos(a),.44+.39*cos(j))
            size=(.048+.106*sin(j*2.45)**2)*power
            length=size*((3.93+2.5*sin(j)**2) if side<0 else 1.83)
            s.obj('fleck%d_%d'%(side,j),'gem' if side<0 else 'rock',
                  p,(size,size,length),palette[j%4],axis(v),
                  1.84 if side<0 else .51,j%3==0)
        for j in range(2):
            s.ring('funnel%d_%d'%(side,j),(x,0,.056+j*.04),(.9+.48*j)*power,
                   .054*power,palette[2-j],1.36,n=17,sweep=4.6,
                   start=side*(.18*f+pi*j),lite=j==0)
    if 36<=f<=85:
        # Broken seam, in contrast to the smooth wind around it.
        v=ease((f-35)/9)*(1-ease((f-77)/9))
        a=(0,-.34,.29)
        for j in range(16):
            b=(.18*sin(j*2.74+f*1.25),-.41+.21*cos(j+f*.84),.49+.36*j)
            s.line('seam%d'%j,a,b,.145*v,'E4FFFF',3.75)
            a=b
        for j in range(7):
            p=(0,-.54,.81+j*.797)
            w=v*(.143+.21*cos(f*.6+j)**2)
            s.obj('molten%d'%j,'rock',p,(w*1.74,w,w*2.09),ice[j%4],glow=3.11)
    # The initial trajectory and flight time are solved against the floor.
    for j in range(53):
        born=38+(j*27)%43
        age=f-born
        z=rng.uniform(2.13,5.74)
        vx=(-1 if j%2 else 1)*rng.uniform(.042,.247)
        vy=rng.uniform(-.158,.126)
        vz=rng.uniform(-.02,.179)
        g=.0149
        spin=rng.uniform(.086,.32)
        w=rng.uniform(.097,.227)
        end=(vz+sqrt(vz*vz+4*g*(z-.092)))/(2*g)
        if age<0:
            continue
        k='glass%d_'%j
        if age<end:
            p=(vx*age,vy*age,z+vz*age-g*age*age)
            d=unit((sin(age*spin+j),cos(j+age*.13),cos(age*spin+j)*1.41))
            ld=w*(3.36+sin(j))
            s.obj(k+'chip','gem',p,(w,w*.61,ld),ice[j%4],axis(d),1.42)
            s.line(k+'bevel',sub(p,mul(d,ld*.51)),add(p,mul(d,ld*.51)),
                   .032,'FFFFFF',2.59,False)
            if age>1:
                q=(vx*(age-1.6),vy*(age-1.6),z+vz*(age-1.6)-g*(age-1.6)**2)
                s.line(k+'wake',q,p,.035,ice[j%4],1.54,False,'gem')
        else:
            u=age-end
            if u>23:
                continue
            center=(vx*end,vy*end,.074)
            for m in range(3):
                a=j*2.4+m*tau/3
                l=(.34+.206*sin(j+m))*ease((1+u)/4)
                b=add(center,radial(a,l))
                s.line(k+'crack%d'%m,center,b,.046*(1-u/24),ice[j%4],1.91,True,'gem')
                if u<7:
                    p=add(b,radial(a,.046*u,.032+.042*u*(7-u)))
                    s.obj(k+'bit%d'%m,'gem',p,(.052,.041,.14),ice[m],
                          (j+u,0,a),2.23,False)
            if j%2==0:
                b=add(center,radial(j*2.4,.35))
                s.line(k+'branch',b,add(b,radial(j*2.4+.83,.33)),.019,ice[2],1.92)


def rewind(s,f):
    """The reflected sample is identical, including dust, fractures and runes."""
    t=min(f,120-f)
    jade='38F4D4'
    gold='FFBE52'
    violet='9D65FF'
    for ix in range(-4,5):
        for iy in range(-2,3):
            j=(ix+4)*5+iy+2
            k='slab%d_'%j
            d=sqrt(ix**2+iy**2)
            rng=Random(j*15+1121)
            a=atan2(iy,ix)+rng.uniform(-.21,.21)
            rand=rng.random()
            u=ease((t-5-4*d)/29)
            drift=u*(.23+.14*d+.32*rand)
            # A staggered front opens the joints, then each slab gains altitude.
            h=(1.24+.44*iy+2.97*rand+.65*cos(d*1.7)) * u
            if ix==iy==0:
                h=u*4.47
            pos=add((ix*1.435,iy*1.435,.398+h),radial(a,drift))
            rx=u*(.32*sin(2*a)+.21*sin(j))
            ry=u*(.47*cos(j*.63)-.18*cos(a))
            rz=u*.37*sin(j+1)
            x=(cos(ry)*cos(rz),cos(ry)*sin(rz),-sin(ry))
            y=(sin(rx)*sin(ry)*cos(rz)-cos(rx)*sin(rz),
               sin(rx)*sin(ry)*sin(rz)+cos(rx)*cos(rz),sin(rx)*cos(ry))
            z=cross(x,y)
            def P(a,b,c):
                return add(pos,add(mul(x,a),add(mul(y,b),mul(z,c))))
            s.obj(k+'stone','box',pos,(1.404,1.404,.48),
                  ('2D4C68','394E73','253650')[j%3],(rx,ry,rz))
            s.obj(k+'band','box',P(0,0,-.173),(1.409,1.409,.058),jade,(rx,ry,rz),1.55)
            s.obj(k+'tile','box',P(0,0,.236),(1.337,1.337,.049),
                  ('647DA8','496999','435A88')[j%3],(rx,ry,rz))
            # Seams make alignment obvious at frame 120.
            s.line(k+'glyphA',P(-.68,0,.267),P(.68,0,.267),.024,'A0E9FF',.89,False,'box')
            s.line(k+'glyphB',P(0,-.68,.267),P(0,.68,.267),.024,'A0E9FF',.89,False,'box')
            s.obj(k+'rune','box',P(0,0,.272),(.268,.268,.03),gold if j%2 else jade,
                  ang(unit(add(x,y)),unit(sub(y,x)),z),1.36)
            if u>.001:
                v=.87*u*(1+rand*.83)
                s.obj(k+'root','rock',P(0,0,-.21-.24*v),(1.37,1.29,v),
                      '272239',(rx,ry,rz))
                s.obj(k+'crystal','gem',P(.27,-.25,-.21-.45*v),(.48,.47,1.27*v),
                      violet,(rx,ry,rz),1.26)
                if j%2==0:
                    p=P(.55,.59,-1.44*v)
                    if p[2]>.1:
                        s.obj(k+'grit','rock',p,(.217,.193,.34),'A5B0E0',(ry,t*.13,j),.49,False)
    if t<6:
        return
    p=ease((t-5)/19)
    r=.51+5.52*ease((t-4)/41)
    for j in range(3):
        s.ring('flux%d'%j,(0,0,.13),r+.36*j,.069*p,(jade,violet,gold)[j],
               2.11,n=27,start=t*.061+j*2.1,sweep=4.93,lite=j!=1)
    # Double chevrons flank the ruptured platform.
    for j in range(2):
        for side in (-1,1):
            q=(side*6.63+j*.55,-2.95,2.08+.58*p)
            for v in (-1,1):
                s.line('chev%d_%d_%d'%(j,side,v),q,add(q,(.43,0,v*.48)),.118*p,
                       jade,2.58,True,'box')
    for j in range(57):
        a=j*2.4+.018*t
        q=radial(a,.41+(j%9)*.609,.57+((j*.55+.095*t)%4.36)*p)
        s.obj('speck%d'%j,'gem',q,(.068*p,.068*p,.33*p),gold if j%3 else jade,
              (.19*cos(a),.19*sin(a),0),1.88,False)


def heaven(s,f):
    """Ten rows of ten. Two columns in each row are reserved for safe passage."""
    teal='42FFDA'
    scarlet='FF204D'
    gild='FFBB56'
    pitch=1.142
    offsets=(4,4,4,5,6,7,7,6,5,5)
    # The path turns at most one cell per row. Offset corners touch but never
    # cross a marked ground tile. It remains intact even at low detail.
    for row in range(10):
        y=(row-4.5)*.73
        gap=offsets[row]
        mid=(gap-5)*pitch
        for side in (-1,1):
            x=mid+side*(pitch-.048)
            s.obj('border%d_%d'%(row,side),'box',(x,y,.064),(.062,.729,.056),teal,glow=1.64)
            if row>0 and offsets[row-1]!=gap:
                a=(offsets[row-1]-gap)*pitch
                s.obj('join%d_%d'%(row,side),'box',(x+a*.5,y-.365,.064),
                      (pitch,.062,.056),teal,glow=1.64)
            a=(mid,y+.145,.088)
            b=(mid+.328*side,y-.149,.088)
            s.line('walk%d_%d'%(row,side),a,b,.092,teal,1.39,True,'box')
        fall=44+(9-row)*5
        # A sweeping line warns which wave will land next.
        if fall-10<=f<=fall+10:
            for side in (-1,1):
                a=(side*6.84,y-.319,.097)
                b=(mid+side*pitch,y-.319,.097)
                s.line('alarm%d_%d'%(row,side),a,b,.065,gild,2.18,True,'box')
        for j in range(10):
            index=row*10+j
            k='blade%d_'%index
            col=j+(2 if j>=gap else 0)
            x=(col-5.5)*pitch
            delay=fall+(j%2)*2
            u=clamp((f-delay)/9)
            q=clamp((f-delay-9)/11)
            # Leave the ground unobstructed for ten frames before materializing
            # the swords from back to front. Every blade is full size by f=23.
            summon=ease((f-9-.55*(9-row))/9)
            fade=summon*(1-ease((f-delay-21)/12))
            z=4.10+.067*row+.18*sin(index*2.4+f*.132)
            z=z*(1-u*u)+.08*u*u+(1-summon)*1.16
            if f<delay+10:
                w=.323+.054*sin(.19*f+row)
                for v in (-1,1):
                    s.obj(k+'mark%d'%v,'box',(x,y,.062),(w*2,.079,.047),scarlet,
                          (0,0,v*pi/4),1.71)
            if fade<.005:
                continue
            # All hundred silhouettes have a tip, full blade, crossguard and grip.
            # Secondary geometry is sacrificed before the visual warning system.
            s.obj(k+'edge','gem',(x,y,z+.66*fade),(.243*fade,.129*fade,1.32*fade),
                  'FFF3D5',glow=2.04)
            s.obj(k+'guard','box',(x,y,z+1.223*fade),(.735*fade,.142*fade,.108*fade),
                  gild,glow=1.05)
            s.obj(k+'hilt','rod',(x,y,z+1.461*fade),(.117*fade,.117*fade,.443*fade),
                  '622340',glow=.36)
            s.obj(k+'pommel','gem',(x,y,z+1.695*fade),(.14*fade,.14*fade,.217*fade),
                  scarlet,glow=1.7,lite=False)
            s.obj(k+'inlay','gem',(x,y-.071*fade,z+.919*fade),(.081*fade,.059*fade,.847*fade),
                  scarlet,glow=1.03,lite=False)
            if 0<u<1:
                length=.38+1.85*u
                s.obj(k+'trail','gem',(x,y,z+1.41+.5*length),(.186,.13,length),scarlet,glow=2.05)
            if 0<q<1:
                for side in (-1,1):
                    a=(x+side*.12,y,.15)
                    b=(x+side*.49,y+.17*cos(index),.35+.83*sin(q*pi))
                    s.line(k+'spark%d'%side,mix(a,b,q),b,.084*(1-q),gild,2.28,False,'gem')


def draw(s,i,f):
    (frozen,dragon,glassstorm,rewind,heaven)[i-11](s,f)
