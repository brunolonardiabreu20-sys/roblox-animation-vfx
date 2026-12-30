group('03   /   VFX   •   Solar arc')
amber=mat('Arc • blood orange','FF4308',1.38)
orange=mat('Arc • honeysuckle','FF940D',1.87)
hot=mat('Arc • daylight','FFF6BC',5.2)
mint=mat('Arc • mana','6DFFF3',3.6)
lapis=mat('Arc • ion','03CDC4',1.23)
coal=ink('Cinders • iron','513349')
origin=V((3.391,-1.451,.047))
def star(n,p,m,r=.44):
    pts=[]
    for j in range(8):
        a=j*pi/4
        w=r*(.198 if j%2 else 1)
        pts.append((.74*w*cos(a),w*sin(a)))
    return shape(n,pts,0,.025,m,p,.003)
def spark(n,m,p):
    vs=[(.5,0,0),(0,.5,0),(-.5,0,0),(0,-.5,0),(0,0,-.63),(0,0,.37)]
    fs=[(j,(j+1)%4,5) for j in range(4)]+[((j+1)%4,j,4) for j in range(4)]
    return mesh(n,vs,fs,m,p)
def vanish(o,a,b):
    for f in [a-1,b+1]:apply(o,scale=.00001,f=f)
def trail(n,m,t0,t1,duration,x1,x2,depth,band=0):
    # Animated, tapering strips following the physical hammer track.
    k=30
    def coords(f):
        verts=[]
        a=max(t0,f-duration);end=min(f,t1)
        for j in range(k+1):
            u=j/k
            time=a+(end-a)*u
            _,_,_,_,p,q,_,_=pose(time)
            width=(x2-x1)*u**.74*clamp((end-a)/3.)
            loc=p+q@V((x1,depth,band))
            edge=loc+q@V((width,0,0))
            verts.extend([loc,edge])
        return verts
    end=t1+duration-1
    o=mesh(n,coords(t0+1),[(2*i,2*i+1,2*i+3,2*i+2) for i in range(k)],m,root)
    o.shape_key_add(name='Initial')
    for f in range(t0+1,end+1):
        sk=o.shape_key_add(name='Path %03d'%f,from_mix=False)
        for v,co in zip(sk.data,coords(f)):v.co=co
        for t,w in ((f-1,0),(f,1),(f+1,0)):
            sk.value=w;sk.keyframe_insert(data_path='value',frame=t)
    vanish(o,t0+1,end)
    for f in (t0+1,end):apply(o,scale=1,f=f)
for j,(m,x,y,d,t,off) in enumerate([(amber,2.87,1.64,.05,9,0),(orange,2.85,1.94,-.015,8,0),(flash,2.805,2.255,-.063,7,.015),
        (hot,2.75,2.58,-.115,7,.02),(flash,3.019,2.975,-.063,8,0),(orange,3.131,3.072,-.061,6,0),
        (flash,1.742,1.698,-.105,5,0),(hot,2.201,2.14,-.123,5,0)]):
    trail('Solar sweep %02d'%j,m,59,72,t,x,y,d,off)
for j,(m,x,y,d,t) in enumerate([(lapis,2.63,2.328,.12,5),(mint,2.688,2.619,-.03,5),(mint,2.254,2.213,-.14,4)]):
    trail('Echo %02d'%j,m,104,118,t,x,y,d)
rng=random.Random(73487)
for i in range(26):
    st=spark('Aether • charge',mint if i%4 else white,root)
    t0=rng.randint(26,53);life=rng.randint(8,17)
    vanish(st,t0,t0+life)
    a=rng.random()*pi*2
    P=V((cos(a),-.18,sin(a)))
    for f in range(t0,t0+life+1):
        u=(f-t0)/life
        _,_,_,_,loc,q,_,_=pose(f)
        ctr=loc+q@V((2.144,-.842,0))
        pos=ctr+P*(1.94*(1-u)**1.38)
        w=.069*sin(u*pi)+.0001
        apply(st,pos,along(-P),(w,w,4.34*w),f)
for t0,t1,m,r in ((47,60,mint,.704),(54,64,hot,.552),(93,103,mint,.375)):
    st=star('Sunbreaker • glint',root,m,r)
    vanish(st,t0,t1)
    for f in range(t0,t1+1):
        _,_,_,_,loc,q,_,_=pose(f);u=(f-t0)/(t1-t0)
        apply(st,loc+q@V((2.144,-.89,0)),rxyz(81*u-34,0,-73),.001+sin(pi*u)**3,f)
for i,(delay,life,h,w,stop,m) in enumerate(((0,15,.035,.089,4.94,orange),(0,19,.046,.027,5.55,heat),(3,11,.054,.075,3.68,flash),(4,21,.026,.044,4.41,amber))):
    o=ring('Impact • shockwave',1,w,.074,m,p=root,k=80)
    start=72+delay
    vanish(o,start,start+life)
    for f in range(start,start+life+1):
        u=(f-start)/life
        s=.097+stop*(1-(1-u)**2.25)
        apply(o,origin+V((0,0,h-.082*u**2)),None,(s,s,.001+1.64*(1-u)**1.5),f)
# Fissures are jagged solid strips with declining brightness
for j in range(12):
    ang=2*pi*j/12+rng.uniform(-.102,.102)
    points=[V((0,0,0))]
    for i in range(1,6):
        t=ang+rng.uniform(-.53,.53)
        points.append(points[-1]+V((cos(t),sin(t),0))*rng.uniform(.245,.716))
    for i,(p,q) in enumerate(zip(points,points[1:])):
        d=q-p
        o=box('Impact • molten crack',(0,0,0),(d.length+.02,.062-.007*i,.013),flash if i<2 else orange,angle=math.atan2(d.y,d.x),p=root)
        a=72+i//2;b=100-2*i+rng.randint(-3,3)
        o.location=origin+(p+q)*.5+V((0,0,.0015*j))
        vanish(o,a,b)
        for f,s in ((a,.42),(a+1,1.21),(80,1),(b,.006)):apply(o,scale=(1,s,1),f=f)
# A graphic impact star, with long foreshortened wedges
for i in range(21):
    ang=2*pi*i/21+rng.uniform(-.101,.101)
    axis=V((cos(ang),sin(ang),rng.uniform(.175,1.05) if i%3 else rng.uniform(1.57,3))).normalized()
    length=rng.uniform(1.52,3.39)
    o=spark('Impact • sunray',[orange,hot,flash][i%3],root)
    a=72+rng.randint(0,1);life=rng.randint(4,9)
    vanish(o,a,a+life)
    for j in range(life+1):
        u=j/life
        w=(.168+.26*(i%2))*(1-u)**1.78+.001
        l=length*(1-u)**.71+.001
        apply(o,origin+axis*(.63*l+length*(1-(1-u)**2.6)),along(axis),(w,w,l),a+j)
for i in range(3):
    o=star('Impact • flare',root,[flash,hot,white][i],1)
    vanish(o,72,77)
    for f,s in [(72,1.41),(73,1.98),(74,1.19),(76,.2),(77,.003)]:
        apply(o,origin+V((0,-.669-.031*i,.137)),rxyz(36*i,0,-67),(.04,.75*s,s),f)
for i in range(85):
    rock=i%5==0
    if rock:
        o=box('Impact • basalt',(0,0,0),(.79,.891,1.01),coal,bevel=.097,p=root)
    else:
        o=spark('Impact • spark',rng.choice([heat,orange,flash,hot]),root)
    a=rng.randint(72,76);life=rng.randint(12,27) if rock else rng.randint(9,28)
    ang=2*pi*i/85
    vector=V((cos(ang),sin(ang),0))*rng.uniform(1.41,4.917)
    size=rng.uniform(.121,.356) if rock else rng.uniform(.029,.119)
    height=rng.uniform(.45,2.58) if rock else rng.uniform(.608,3.926)
    vanish(o,a,a+life)
    for j in range(life+1):
        u=j/life
        pos=origin+vector*(.086+.913*u)+V((0,0,4*height*u*(1-u)))
        direction=vector+V((0,0,4*height*(1-2*u)))
        s=size*(.001+1-u**2)
        if rock:apply(o,pos+V((0,0,s*.55)),rxyz(i*70+u*455,i*8+u*148,i*31),s,a+j)
        else:apply(o,pos,along(direction),(s,s,s*(1.92+direction.length*.382)),a+j)
# Ambient fireflies with independent looping phases
for i in range(46):
    o=spark('Valley • firefly',rng.choice([orange,flash,amber]),root)
    x,y,z=rng.uniform(-9.24,7.74),rng.uniform(1.39,6.4),rng.uniform(0,1.9)
    period=rng.choice((48,72,144));delay=rng.randrange(period)
    size=rng.uniform(.022,.074)
    for f in range(1,146,2):
        u=((f-1+delay)%period)/period
        s=.0001+size*(sin(u*pi)**2)
        apply(o,(x+.697*sin(u*2*pi+i)+.95*u,y,z+5.6*u),rxyz(-3,16+17*sin(u*4*pi),41),(s,s,2.171*s),f)
# Render glow kept soft so eyes, facial markings and motion stay readable.
tree=bpy.data.node_groups.new('Sunlight • glow','CompositorNodeTree')
sc.compositing_node_group=tree
tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
rl=tree.nodes.new('CompositorNodeRLayers');rl.location=(-380,50)
glare=tree.nodes.new('CompositorNodeGlare');glare.location=(-60,50)
glare.inputs['Type'].default_value='Fog Glow'
for name,value in [('Threshold',1.12),('Strength',.97),('Size',.69)]:
    if glare.inputs.get(name):glare.inputs[name].default_value=value
output=tree.nodes.new('NodeGroupOutput');output.location=(240,50)
tree.links.new(rl.outputs['Image'],glare.inputs['Image'])
tree.links.new(glare.outputs['Image'],output.inputs[0])
