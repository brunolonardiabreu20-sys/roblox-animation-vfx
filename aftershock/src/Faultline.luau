-- 025 · A meteor hits a marked quarry. Lift, release and settle are separate.
local F=require(script.Parent.Forge)
local V,C,A=Vector3.new,CFrame.new,CFrame.Angles
local X,Y,Z,O=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis,Vector3.zero
local rgb=Color3.fromRGB
local orange,fire,ice,white=rgb(255,95,8),rgb(255,36,9),rgb(20,200,255),F.hot
local t0=1.14
local function impact(fx)
    local rng=fx.rng
    local mark=fx:layer("Warning",function(t)
        return C(0,.07,0)*F.rot(1.1*t)*F.flat,.27+.73*F.ease(t/.6)
    end,0,3.97,.17,.58)
    mark:ring(C(),4.1,.046,ice,2.16)
    for j=1,8 do
        local m=F.roll(j*math.pi/4)
        mark:arc(m,4.37,0,.57,.12,0,ice,1.9)
        for _,s in {-1,1} do mark:stroke(m*V(3.35,0,0),m*V(4.21,s*.41,0),.123,.016,ice,2) end
    end
    local function fall(t)
        local f=math.clamp((t-.36)/.78,0,1)^3
        return C(-4.7*(1-f),10.31-9.03*f,0)*F.rot(t*2.7)
    end
    local meteor=fx:layer("Meteor",fall,.04,t0+.18,.27,.087)
    meteor:ball(2.52,rgb(216,62,5))
    meteor:light(orange,4,16)
    for j=1,10 do
        local a=F.rot(F.tau*j/10)*A(0,0,.24)
        meteor:arc(a,1.43,0,4.7,.26,0,j%2==0 and white or orange,2.4)
    end
    local tail=fx:layer("Wake",function(t)
        return C(fall(t).Position)*F.roll(.48),.27+.73*F.smooth((t-.4)/.65)
    end,.21,t0+.22,.28,.18)
    for i=1,24 do
        local p=F.rad(i*2.4,rng:NextNumber(.65,1.34))
        tail:stroke(p,p*.72+Y*rng:NextNumber(3.6,13.5),rng:NextNumber(.062,.48),0,i%3==0 and white or orange,2.1)
    end
    local flash=fx:layer("Contact",F.at(C(0,1.2,0)),t0,t0+.13,0,.062)
    flash:star(C(),5,white,3.2,2.2)
    flash:light(white,9,22)
    local core=fx:layer("Heat",function(_,u)
        return C(0,.89,0),.32+.68*F.ease(u/.18)
    end,t0,3.65,.016,1.23)
    core:star(C(),2.67,white,2.83,1.93)
    core:star(F.roll(.66),1.86,orange,2.9)
    core:light(orange,4.81,23)
    core:halo(O,9.2,orange,.58)
    core:burst("fire_main",orange,14,4.6,12,1.32,.89,.53,68,3)
    F.wave(fx,Y*.26,12.9,orange,t0,.94)
    F.wave(fx,Y*1.64,10.63,orange,t0+.13,1.04,A(-1.41,.1,.09))
    F.spark(fx,Y,orange,t0,2.08,13,11,33)
    local rupture=fx:layer("Faults",function(t,u) return C(0,.115,0),F.ease(u/.43),.79+.18*math.cos(8*t) end,t0,4.14,.047,.95)
    for i=1,15 do
        local a=F.tau*i/15+rng:NextNumber(-.13,.13)
        local prev=O
        for j=1,6 do
            local nextPoint=F.rad(a+rng:NextNumber(-.073,.073),j*rng:NextNumber(1.8,2.37))
            local w=.43*(1-j/7)
            rupture:stroke(prev,nextPoint,w*2,w,F.ink,0,.94)
            rupture:stroke(prev+Y*.04,nextPoint+Y*.04,w,w*.53,orange,2.7).ZOffset=.088
            if j%2==0 then rupture:stroke(prev,F.rad(a+.22,j*2.07),.081,0,fire,2) end
            prev=nextPoint
        end
    end
    local jets=fx:layer("Fracture jets",function(t,u) return C(),.04+.96*F.ease(u/.41) end,t0+.02,2.68,.042,.86)
    for i=1,19 do
        local a=i*F.tau/19
        local r=rng:NextNumber(3.6,7.8)
        local h=rng:NextNumber(2.76,11.91)*(math.sin(a)>.23 and .44 or 1)
        local p=F.rad(a,1.2,.15)
        local q=F.rad(a,r,h)
        jets:stroke(p,q,.66,0,fire,1.14,.91)
        jets:stroke(p+Y*.13,q,.18,0,white,2.2)
        if i%3==0 then F.fork(jets,p,q,orange,rng,.09) end
    end
    for i=1,19 do
        local a=F.tau*i/19
        local r=rng:NextNumber(4.62,6.56)
        local width=rng:NextNumber(1.8,3.03)
        local depth=rng:NextNumber(2.1,4.66)
        local h=math.sin(a)>.38 and .99 or rng:NextNumber(1.53,4.36)
        local delay=t0+.06+r*.022
        local slope=rng:NextNumber(.51,1.21)
        local function lift(_,u)
            local rise=F.ease(u/.42)
            local f=rise*(1-.53*F.smooth((u-.42)/.87))
            local drop=F.smooth((u-2.02)/.75)
            return C(F.rad(a,r+1.19*rise,-.92+h*f-2.36*drop))*F.rot(-a)*F.roll(slope*f)*A(.14*math.sin(a*6),0,0)
        end
        local tone=rng:NextInteger(91,131)
        local piece=F.solid(fx,"Rim slab",lift,delay,4.29,V(depth,1.52,width),rgb(tone+6,tone,tone+8),Enum.Material.Slate)
        local lip=V(-depth*.5,.785,-width*.5)
        piece:stroke(lip,lip+Z*width,.19,.04,orange,2.5)
        piece:stroke(lip,lip+X*depth,.094,0,orange,1.9)
        if i%2==1 then piece:burst("smoke_main",rgb(136,106,85),6,4.23,7,1.8,.17,.6,80,1.25) end
    end
    for i=1,fx.lite and 20 or 58 do
        local a=i*2.4
        local m=rng:NextNumber(.13,.74)
        local speed=rng:NextNumber(5.6,16.82)
        local v=rng:NextNumber(11,26)
        local start=t0+rng:NextNumber(0,.19)
        local function toss(t,u)
            return C(F.rad(a,1.73+speed*u,.15+u*v-17.5*u*u))*A(i+u*3.7,u*4.01,i*.43)
        end
        local l=F.solid(fx,"Ejecta",toss,start,start+v/17.5,V(1.31,.92,1.19)*m,rgb(79,64,66),Enum.Material.Slate,nil,.044,.24)
        if i%3==0 then l:stroke(X*m*.7,-Y*m,.14,0,orange,2.19) end
    end
end
return {title="Faultline",accent=orange,build=impact,peak=1.69,focus=2.94,height=24.4,tilt=.51,bloom=.32}
