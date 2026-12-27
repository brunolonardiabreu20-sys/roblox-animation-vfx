-- A random-access effects pass. Scrub backward or skip frames without leaving a trail.
local Motion=require(script.Parent.Choreography)
local Ronin=require(script.Parent.Ronin)
local V,C,A=Vector3.new,CFrame.new,CFrame.Angles
local pi,tau,cos,sin=math.pi,math.pi*2,math.cos,math.sin
local X,Y,Z=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis
local hex=Color3.fromHex
local white=hex("fffbea")
local colors={
    {hex("031134"),hex("1344ff"),hex("1cddff")},
    {hex("210525"),hex("c30b57"),hex("ff2444")},
    {hex("22051f"),hex("ff3f0c"),hex("ffaf14")},
}
local function rig(parent)
    local root=Instance.new("Part")
    root.Name="Edge"
    root.Anchored,root.Transparency=true,1
    root.CanCollide,root.CanTouch,root.CanQuery=false,false,false
    root.CFrame=C()
    root.Parent=parent
    local lamp=Instance.new("Attachment",root)
    local light=Instance.new("PointLight",lamp)
    light.Range=13
    local pool={}
    local used=0
    local function line(p,q,w,h,color,alpha,emission,tangent,finish)
        if alpha<=.015 then return end
        used+=1
        if not pool[used] then
            local a,b=Instance.new("Attachment",root),Instance.new("Attachment",root)
            local beam=Instance.new("Beam")
            beam.Attachment0,beam.Attachment1=a,b
            beam.FaceCamera,beam.Segments,beam.LightInfluence=true,1,0
            beam.Parent=root
            pool[used]={beam,a,b}
        end
        local beam,a,b=table.unpack(pool[used])
        if tangent then
            local l=(q-p).Magnitude/3
            a.CFrame=CFrame.fromMatrix(p,tangent,tangent:Cross(Z).Unit)
            b.CFrame=CFrame.fromMatrix(q,finish,finish:Cross(Z).Unit)
            beam.Segments,beam.CurveSize0,beam.CurveSize1=3,l,l
        else
            a.Position,b.Position=p,q
            beam.Segments,beam.CurveSize0,beam.CurveSize1=1,0,0
        end
        beam.Width0,beam.Width1=w,h
        beam.Color=ColorSequence.new(color)
        beam.Transparency=NumberSequence.new(1-math.clamp(alpha,0,1))
        beam.LightEmission=emission or .87
        beam.Brightness=emission==0 and 1 or 2.2
        beam.Enabled=true
    end
    local function star(p,r,hot,angle)
        for j=0,7 do
            local a=angle+pi*j/4
            local v=V(cos(a),sin(a),0)*r*(j%2==0 and 1 or .36)
            line(p,p+v,.24*r,0,hot,.76)
            line(p,p+v*.85,.10*r,0,white,.98)
        end
    end
    local function streak(f,n,width,col,alpha,lum)
        local prev=f(0)
        for i=1,n do
            local u=i/n
            local q=f(u)
            line(prev,q,width*math.sin(pi*(i-1)/n),width*math.max(0,math.sin(pi*u)),col,alpha,lum)
            prev=q
        end
    end
    local hits={}
    for j,t in Motion.hits do
        local pose=Ronin.solve(t)
        hits[j]=pose.RHand*V(3.68,0,0)
    end
    local random=Random.new(262)
    local shards={}
    for i=1,36 do
        local az=random:NextNumber(0,tau)
        local v=V(cos(az),sin(az),random:NextNumber(-.8,.8)).Unit
        shards[i]={v,random:NextNumber(1.6,4.6),random:NextNumber(.55,1.2),random:NextNumber(.026,.09)}
    end
    local function pulse(j,t,p)
        local ink,body,hot=table.unpack(colors[j])
        local d=t-Motion.hits[j]
        local spot=hits[j]
        local hand=p.RHand
        local charge=math.clamp((d+8)/7,0,1)^2
        if d<0 then
            star(hand*V(.5,0,0),charge*.84,hot,t*.21)
            for i=1,10 do
                local a=i*2.4+d*.15
                local vec=V(cos(a),sin(a),cos(a-.8))*(.5-d*.21)
                line(hand.Position+vec,hand.Position+vec*.66,0,.057,hot,charge)
            end
        end
        local fade=(1-math.clamp((d-1)/6,0,1))*math.clamp((d+2.25)/1.7,0,1)
        if d>=-2.25 and fade>0 then
            -- A widening blade sweep uses the previous wrist trajectory, sampled in 3D.
            local n=17
            local path={}
            for i=0,n do path[i]=Ronin.solve(math.min(t,Motion.hits[j]+1.5)-i*3.5/n).RHand end
            local function ribbon(r,w,color,alpha,emission,stop)
                for i=1,stop do
                    local function pos(k)
                        local x=k/stop
                        return path[k]*V(r-.46*x*x,0,.018*r)
                    end
                    local function thick(k) return w*fade*(1-k/stop)^.91 end
                    local ta=(pos(i)-pos(math.max(0,i-2))).Unit
                    local tb=(pos(math.min(stop,i+1))-pos(i-1)).Unit
                    line(pos(i-1),pos(i),thick(i-1),thick(i),color,alpha*fade,emission,ta,tb)
                end
            end
            ribbon(3.22,2.17,ink,.82,0,17)
            ribbon(3.43,1.67,body,.87,.3,17)
            ribbon(3.82,.83,hot,.88,.73,17)
            ribbon(4.19,.22,white,.98,1,17)
            ribbon(4.49,.038,hot,.95,1,14)
            ribbon(2.33,.065,hot,.89,1,12)
            -- Thin broken sparks follow a different line than the main cutting edge.
            for i=1,16 do
                local r=4.74+sin(14*i+math.floor(t*1.25))*.13
                local a=path[i-1]*V(r,0,.16)
                local b=path[i]*V(r+sin(i*7.71)*.16,0,.16)
                local mid=(a+b)*.5+V(.13*cos(i*1.8),.19*sin(i*47),.08)
                if i%5~=0 then
                    line(a,mid,.018,.057,hot,fade*.94)
                    line(mid,b,.057,0,white,fade)
                end
                if i%2==0 then
                    line(path[i-1]*V(3.78,0,.27),path[i+1]*V(3.35,0,.22),.16,0,hot,fade*.76)
                end
            end
        end
        if d<0 then return end
        local u=d/14
        lamp.Position=spot
        light.Brightness=.78*math.max(0,1-u*1.65)^2
        light.Color=hot
        if d<5 then
            star(spot,(j==3 and 2.5 or 1.82)*(1-d/5)^1.5,hot,.19+d*.11)
            for sign=-1,1,2 do
                local v=V(sign*3,sign*(j==2 and .7 or -.5),.02)
                if j==2 then
                    local other=V(sign*2.6,-sign*1.27,.31)
                    line(spot,spot+other,.47*fade,0,body,.91,.6)
                    line(spot,spot+other,.23*fade,0,white,fade)
                end
                line(spot,spot+v,.28*fade,0,hot,.72*fade)
                line(spot,spot+v,.09*fade,0,white,fade)
            end
        end
        for i,a in shards do
            local f=u/a[3]
            if f<1 then
                local v=a[1]
                local endPt=spot+v*a[2]*(1-(1-f)^3)-Y*(f*f*1.44)
                local tail=v*(.1+.86*(1-f)^2)-Y*.085
                if endPt.Y>.12 then
                    line(endPt,endPt-tail,a[4]*(1-f),0,i%4==0 and white or hot,1-f)
                end
            end
        end
        if j==3 and d>=1.7 then
            local base=V(6.45,.09,1.36)
            local k=math.clamp((d-1.7)/15,0,1)
            local r=(1-(1-k)^3)*4.2
            for i=1,7 do
                local angle=i*2.4+k*.5
                local function curl(x)
                    local a=angle+x*(1.3+i*.12)
                    return base+V(cos(a),.015*i,sin(a))*r*(.45+i*.085)
                end
                streak(curl,10,.15*(1-k),i%3==0 and white or hot,1-k,.88)
            end
            for i=1,15 do
                local v=shards[i][1]
                local dir=V(v.X,.2+math.abs(v.Y),v.Z)
                local top=base+dir*r*(1-.64*k)-Y*(k*k*4.6)
                if top.Y>.24 then
                    line(top,top-dir*(top.Y*.37),.075,0,hot,1-k)
                end
            end
        end
    end
    local previous=0
    return function(t,p,on)
        used=0
        light.Brightness=0
        if on then
            for j,f in Motion.hits do
                if t>=f-8 and t<f+17 then pulse(j,t,p) end
            end
        end
        for i=used+1,previous do pool[i][1].Enabled=false end
        previous=used
    end
end
return rig
