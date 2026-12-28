-- 050 · A sea serpent rides a rolling front. Its body follows the path of the head.
local F=require(script.Parent.Forge)
local C,V,A,rgb=CFrame.new,Vector3.new,CFrame.Angles,Color3.fromRGB
local X,Y,Z,O=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis,Vector3.zero
local deep,sea,foam,ice,amber=rgb(8,61,113),rgb(0,167,193),rgb(181,255,255),rgb(13,220,255),rgb(255,129,13)
local function path(t)
    -- A low arc behind the surface, a crest, then a dive across the viewer.
    local a=(t-.68)*1.37
    return V(-6.83*math.cos(a)+1.08*math.sin(a*2.1),11.9*math.sin(a)-.61,2.86*math.sin((a-1.48)*2))
end
local function spine(t)
    local p=path(t)
    return CFrame.lookAt(p,path(t+.023))*F.roll(.18*math.sin(4*t))
end
local function serpent(fx)
    local rng=fx.rng
    F.wave(fx,.1*Y,10,ice,.04,1.33)
    F.wave(fx,V(-5,.3,0),8,foam,.7,1.3)
    F.wave(fx,V(6,.16,0),9,ice,2.74,1.49)
    local pool=fx:layer("Whirlpool",function(t)
        return C(0,.095,0)*F.flat*F.roll(1.67*t),.11+.89*F.ease(t/1.31)
    end,.04,4.36,.19,.81)
    for i=1,35 do
        local r=1+i*.318
        pool:arc(C(),r,2.4*i,2.16,.084+r*.052,0,i%3==0 and sea or deep,1.1,.67,0,-1.74)
        pool:arc(C(),r+.13,2.4*i,.84,.073,0,ice,1.61,.84,0,-.47)
    end
    -- Broken vertical sheets. Their low front edge exposes the jaw and chest.
    for j=1,21 do
        local a=j*F.tau/21
        local h=(math.sin(a)>.22 and 2.6 or 6.6)*rng:NextNumber(.52,1.34)
        local easeTime=rng:NextNumber(.59,1.15)
        local start=.26+.24*(1+math.cos(a))
        local l=fx:layer("Crest",function(_,u)
            local f=F.ease(u/easeTime)
            local fall=F.smooth((u-1.98)/1.18)
            return F.rot(-a+.49-.48*f-.26*u)*C(5.8+f*2.48+u*.61,-.72*fall,0),
                (.12+.88*f)*(1-.85*fall)
        end,start,4.06,.19,.87)
        for k=0,3 do
            local a0=V(-3,-.45,k*.58-1)
            local q=V(rng:NextNumber(1.25,2.26),h*(1-.113*k),k+rng:NextNumber(1.1,2.28))
            local lip=rng:NextNumber(.06,.28)
            local dx,dy,dz=rng:NextNumber(-1,1),rng:NextNumber(.29,1.67),rng:NextNumber(-.86,1.19)
            local dy2=rng:NextNumber(.07,.54)
            if fx.lite and k>1 then continue end
            local dir=V(2,h*.38,0)
            local curl=V(-2.3,h*.06,1.63)
            l:stroke(a0,q,1.78,.14,k==0 and deep or sea,k==0 and 0 or .44,.78,dir,curl)
            l:stroke(a0+Y*.04,q+Y*.14,.26,.014,ice,1.3,.84,dir,curl)
            l:stroke(q-V(.54,.16,-.42),q+V(1.35,-.37,-1.04),.02,lip,foam,1.68,.89,-curl*.24,-curl*.39)
            l:stroke(q,q+V(-1.22,.65,1.45),.11,0,foam,1.78,.79)
            local drop=q+V(dx,dy,dz)
            l:stroke(drop,drop+V(.12,-dy2,0),.113,0,foam,2.3)
            if k==1 and j%3==0 then l:star(C(drop),.43,foam,2.1) end
        end
        if j%3==0 then l:burst("smoke_main",foam,9,3.7,6.2,1.44,.46,.47,53,1.6) end
    end
    local count=fx.lite and 14 or 20
    for i=count,1,-1 do
        local f=i/count
        local d=.99*f
        local radius=1.42-.78*f
        local l=fx:layer("Vertebra",function(t)
            return spine(t-d),1+.064*math.sin(t*6-i*.33)
        end,.57+d,3.13+d,.13,.21)
        l:ball(2*radius,rgb(9,118+21*(i%2),162+16*(i%3)),1,Enum.Material.SmoothPlastic)
        local ring=C(0,0,radius*.1)
        l:arc(ring,radius,.1,2.95,.23,.07,ice,1.28)
        l:arc(ring,radius,-.12,-2.79,.12,.035,sea,1.24)
        local h=radius*(i%2==0 and 2.43 or 1.9)
        l:stroke(Y*radius*.72,V(0,h,radius*1.4),radius*.97,0,sea,1.47,1,Y*radius,V(0,0,radius))
        l:stroke(Y*radius,V(0,h,radius*1.4),.19,0,foam,1.74,1,Y*radius,V(0,0,radius))
        for _,s in {-1,1} do
            l:stroke(X*radius*s,V(s*radius*1.38,.2,radius*1.69),.24,0,ice,1.56)
        end
    end
    local head=fx:layer("Crown",spine,.49,3.19,.2,.25)
    head:ball(3.59,rgb(13,121,173),1,Enum.Material.SmoothPlastic)
    head:light(ice,2.7,9.5)
    head:star(C(0,1.32,-1.29)*F.roll(.14),.74,foam,2.6)
    for _,s in {-1,1} do
        local v=V(1.02*s,1.03,0)
        local endHorn=V(2.33*s,3.6,3.07)
        head:stroke(v,endHorn,.71,0,sea,1.21,1,Y*2.1,Z*1.3)
        head:stroke(v+Y*.19,endHorn,.19,0,foam,2,1,Y*2.16,Z*1.3)
        head:stroke(V(s*1.69,2.79,1.1),V(3.26*s,4,1.67),.28,0,foam,1.6)
        -- Dark sockets, gold eyes, and long whiskers swept towards the tail.
        head:stroke(V(s*.66,.13,-1.66),V(s*1.85,.66,-.42),.51,.22,F.ink,0)
        head:stroke(V(s*.78,.17,-1.69),V(s*1.78,.58,-.75),.26,.089,amber,2.77)
        head:stroke(V(s*.65,.39,-1.59),V(s*2.49,1.49,.58),.38,0,ice,1.6)
        head:stroke(V(s*.84,-.18,-2.42),V(s*4.33,1,4.7),.11,0,foam,1.86,.9,V(3*s,-2,0),V(-2*s,2,3))
        for j=0,3 do
            head:stroke(V(s*1.22,.63-j*.36,-.7),V(s*(2.7-j*.26),1.62-j*.84,2.48),.61,0,ice,1.28)
        end
    end
    local muzzle=F.solid(fx,"Snout",function(t)
        return spine(t)*C(0,-.21,-1.67)
    end,.54,3.09,V(1.96,.92,2.42),rgb(24,173,193))
    for _,s in {-1,1} do
        muzzle:stroke(V(.86*s,-.42,-.73),V(.81*s,-1.3,-.86),.26,0,foam,1.7)
        muzzle:stroke(V(.56*s,.47,-.91),V(.46*s,.47,-.53),.22,.08,F.ink,0)
    end
    local jaw=F.solid(fx,"Jaw",function(t)
        return spine(t)*C(0,-.81,-.42)*A(-.41-.22*math.sin(t*5.2),0,0)*C(0,0,-1.12)
    end,.55,3.11,V(1.87,.42,2.4),sea,Enum.Material.Neon)
    for j=1,8 do
        local p=V(rng:NextNumber(-.86,.86),-.2,rng:NextNumber(-1.08,.87))
        jaw:stroke(p,p+V(.24,-rng:NextNumber(.91,2.86),1.4),.085,0,foam,1.66,.88)
    end
    for _,side in {-1,1} do
        local pos=V(6*side,.35,0)
        local start=side==-1 and .68 or 2.77
        F.spark(fx,pos,ice,start,1.72,7.6,9.32,21)
        local mist=fx:layer("Impact mist",F.at(C(pos)),start,start+1.54,.02,.63)
        mist:burst("smoke_main",foam,23,4.3,14,1.28,.32,.68,55,2)
        mist:light(ice,4.14,16)
    end
end
return {title="Undertow",accent=ice,build=serpent,peak=1.93,focus=5.98,height=25.7,tilt=.19,bloom=.24}
