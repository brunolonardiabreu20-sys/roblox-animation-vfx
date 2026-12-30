-- Four impact studies. The strike, pressure front and buoyant cloud use different clocks.
local F=require(script.Parent:WaitForChild("Forge"))
local V,C,rgb=Vector3.new,CFrame.new,Color3.fromRGB
local Y,O=Vector3.yAxis,Vector3.zero
local pi,tau=math.pi,F.tau
local cyan,blue,cold=rgb(18,204,255),rgb(33,75,249),rgb(175,249,255)
local purple,rose,scarlet=rgb(105,35,249),rgb(244,34,127),rgb(247,13,22)
local tangerine,amber,white=rgb(254,68,6),rgb(255,163,12),F.hot

-- Build the discharge in local space. Keep both endpoints still as the channel flickers.
local function channel(l,a,b,rng,hue,width,jitter,segments,split)
    local p=a
    for n=1,segments do
        local q=a:Lerp(b,n/segments)
        if n<segments then
            q+=F.rad(rng:NextNumber(0,tau),rng:NextNumber(.28,1),rng:NextNumber(-.23,.23))*jitter
        end
        local w=width*(1-.41*n/segments)
        l:stroke(p,q,2.3*w,2.13*w,hue,1.5,.79)
        l:stroke(p,q,w,.91*w,white,2.32)
        if split and n%4==2 then
            local v=F.rad(n*2.12+n*.2,1.3*jitter,.24)
            local r=q+v+(q-p)*.48
            l:stroke(q,r,.71*w,.34*w,hue,2.18)
            l:stroke(r,r+v*.5+(q-p)*1.05,.34*w,0,hue,2.18)
        end
        p=q
    end
end

-- A broken lip at ground level. The front edge stays low even at full extension.
local function spray(fx,hue,edge,radius,height,start,life)
    local l=fx:layer("Splash crown",function(_,u)
        local f=F.ease(u/.48)
        return C(0,.15,0)*F.rot(u*.35),.04+.88*f+.15*u/life
    end,start,start+life,.044,life*.58)
    for i=1,fx.lite and 15 or 32 do
        local a=i*2.4
        local h=height*(.28+.73*fx.rng:NextNumber())*(math.sin(a)>.24 and .5 or 1)
        local p=F.rad(a,radius*.37)
        local q=F.rad(a+.14,radius*(.79+.32*fx.rng:NextNumber()),h)
        local t0=F.rad(a,radius*.22,.12)
        local t1=F.rad(a,radius*.09,h*.52)
        l:stroke(p,q,radius*.17,0,hue,1.1,.75,t0,t1)
        l:stroke(p+Y*.17,q,.15,0,edge,1.79,.96,t0,t1)
    end
    l:ring(F.flat,radius*.74,.087,edge,2)
    l:light(hue,3.4,radius*2.4)
end

local function bolt(fx)
    local strike=1.18
    local top=V(-.81,15.75,0)
    local source=fx:layer("Storm eye",function(t)
        return C(top)*F.roll(.64*t),.09+.83*F.smooth(t/.94)+.09*math.sin(t*25)
    end,.04,2.88,.21,.61)
    source:star(C(),1.8,cold,2.06,1.32)
    source:star(F.roll(.76),1.24,blue,2.1)
    source:halo(O,7.8,cyan,.78)
    source:light(cyan,3,12)
    local target=fx:layer("Gather",function(t)
        return C(0,.12,0)*F.flat*F.roll(-t*2.27),1-.71*F.smooth(t/strike)
    end,0,1.51,.23,.28)
    for i=1,7 do
        target:arc(C(),5,tau*i/7,.74,0,.14,cyan,1.83,.99,0,-.18)
        target:star(F.roll(tau*i/7)*C(5,0,0),.33,cold,1.88)
    end
    -- Successive channels occupy the same strike path for a sharp double return.
    for i=1,4 do
        local t=({.9,1.17,1.48,2.08})[i]
        local l=fx:layer("Leader",function(_,u)
            return C(0,0,0),1,.87+.13*math.cos(u*41)
        end,t,({1.23,1.57,2.22,2.66})[i],.029,i==4 and .39 or .13)
        channel(l,top,Y*.8,fx.rng,cyan,i==1 and .052 or .245,1.08,16,true)
        if i==3 or i==2 then
            l:stroke(top,Y,.19,.37,blue,1.7,.86)
            if not fx.lite then
                for _,s in {-1,1} do
                    channel(l,top*.63,F.rad(s*.8,4*s,1.7),fx.rng,blue,.071,.89,9,true)
                end
            end
        end
    end
    local coil=fx:layer("Ion spiral",function(t)
        return F.rot(t*3.82)*F.flat
    end,1,2.89,.19,.64)
    for i=0,2 do
        local r=1.3+i*.43
        local cf=C(-.65+i*.22,0,13.55-i*3.8)
        coil:arc(cf,r,.4,5.73,0,.15,cyan,1.54,.93,-3.17,.11)
        coil:arc(cf,r+.18,2.15,2.49,.14,0,cold,1.84,.82,-1.53,.08)
    end
    local flash=fx:layer("Arc root",function(t,u)
        return C(0,.96,0),.66+.31*F.ease(u/.19)+.06*math.sin(t*18)
    end,strike,2.94,.02,.68)
    flash:star(C(),2.64,cold,2.6,1.6)
    flash:halo(O,10.24,cyan,.77)
    flash:burst("smoke_main",cold,21,4.7,10,1.42,.25,.56,69,1.5)
    spray(fx,blue,cold,8.66,4.67,strike,1.77)
    F.spark(fx,Y,cyan,strike,1.62,8.73,5.45,16)
    F.wave(fx,Y*.19,11.5,blue,strike,1.54)
    F.wave(fx,Y*.12,8.54,cyan,1.98,2.21)
    for j=1,fx.lite and 7 or 16 do
        local a=j*2.4
        local l=fx:layer("Steam",function(_,u)
            local v=u/2.44
            return C(F.rad(a,2.1+4.6*F.ease(v),.42+v*1.95)),.11+F.ease(v*3.8),.65-.49*v
        end,1.29+.05*(j%5),3.92,.23,.87)
        l:ball(fx.rng:NextNumber(1.24,2.94),rgb(116,165,196),.63,Enum.Material.SmoothPlastic)
    end
end

local function ignition(fx,t)
    local l=fx:layer("Falling fuse",function(_,u)
        local f=F.smooth(u/t)
        return C(0,.8+5.7*(1-f),0)*F.roll(u*4),.11+.62*math.sin(f*pi)+.27*f
    end,0,t+.11,.1,.07)
    l:ball(1.51,amber)
    l:star(C(),2.84,tangerine,2.33)
    l:ring(C(),2.12,.057,rose,2.28)
    l:light(scarlet,3,12)
    local core=fx:layer("Flash",function(_,u)
        return C(0,1.29,0),.38+.73*F.ease(u/.28)
    end,t,t+1.86,.03,.86)
    core:ball(2.87,white)
    core:light(amber,5,15.7)
    core:halo(O,7.41,tangerine,.75)
    core:star(C(0,0,1.41),2.13,white,2.29,1.72)
    core:burst("fire_main",tangerine,18,5.01,9,1.53,.62,.64,47,1.7)
end

local function dome(fx)
    local t0=.88
    ignition(fx,t0)
    local function expand(_,u)
        return C(0,.24,0)*F.rot(u*.71),.08+.9*F.ease(u/.97)+.023*u
    end
    local shield=fx:layer("Containment",expand,.81,3.94,.13,.81)
    shield:ball(17.4,rgb(65,8,188),.22)
    shield:ring(F.flat,8.72,.14,purple,1.82)
    -- Two side arcs plus a moving overhead seam leave the central fire visible.
    local rim=fx:layer("Violet limb",function(t,u)
        local _,s=expand(t,u)
        return C(0,.24,0)*F.rot(.14*math.cos(t*3.18)),s
    end,.81,3.94,.1,.82)
    rim:arc(C(),8.73,0,pi,.18,.14,purple,1.68)
    rim:arc(C(),8.94,.27,1.67,.024,.09,rose,1.48,.77)
    for i=1,4 do
        shield:arc(F.rot(i*pi/4),8.7,.035,3.06,.04,.024,purple,.97,.51)
    end
    for i=1,fx.lite and 4 or 7 do
        local a=tau*i/7
        local l=fx:layer("Shell arc",function(t,u)
            local _,s=expand(t,u+.16)
            return C(0,.24,0)*F.rot(-a+.11*math.sin(u*3)),s,.73+.26*math.sin(t*17+i)
        end,.97,3.39,.15,.91)
        channel(l,V(1.39,2,0),V(6.42,5.68,0),fx.rng,i%2==1 and cyan or rose,.069,.74,10,false)
    end
    for j=1,fx.lite and 12 or 23 do
        local a=j*2.4
        local h=fx.rng:NextNumber(3.26,6.3)
        local d=fx.rng:NextNumber(1.57,3.74)
        local start=t0+fx.rng:NextNumber(0,.32)
        local l=fx:layer("Boiling petal",function(_,u)
            local f=F.ease(u/.8)
            return C(F.rad(a+u*.63,d*f,.36+f*(h-1.08)+u*.22)),
                (.13+.97*f)*(1-.47*F.smooth((u-1.01)/.85))
        end,start,3.36+.07*(j%5),.1,.83)
        l:ball(fx.rng:NextNumber(2.05,3.89),j%3==0 and rgb(172,13,19) or rgb(238,47,5),.97)
        l:arc(C(0,0,1.07),1.29,a,2.89,.45,0,amber,1.34,.92,.3,.36)
    end
    local plume=fx:layer("Fire column",function(_,u)
        return F.rot(u*1.47),.12+.88*F.ease(u/.64)
    end,t0,3.28,.08,.75)
    for i=1,fx.lite and 8 or 16 do
        local a=i*2.4
        local p=F.rad(a,1.45,1.55)
        local q=F.rad(a+.92,fx.rng:NextNumber(2.24,5.28),fx.rng:NextNumber(4.35,7.51))
        plume:stroke(p,q,1.76,0,scarlet,1.13,.84,F.rad(a,4,1),F.rad(a+.5,2.4,1.83))
        plume:stroke(p,q,.26,0,amber,1.79,.94,F.rad(a,4.3,1),F.rad(a+.5,2.4,1.83))
    end
    spray(fx,rose,amber,8.39,3.23,t0,2.54)
    F.wave(fx,Y*.18,11.73,purple,t0,1.89)
    F.spark(fx,Y,amber,t0,1.94,7.28,7.22,16)
end

local function pulse(fx)
    local start=.69
    ignition(fx,start)
    -- Five red-hot rolls expand from the bottom up, then separate and drift.
    for j=0,4 do
        local t0=start+j*.13
        local hue=({amber,tangerine,scarlet,rgb(181,11,42),rgb(99,3,37)})[j+1]
        local radius=1.44+.39*j
        local function roll(_,u)
            local f=F.ease(u/.51)
            return C(0,1.15+(1.48*j+.5)*f+u*.61,0)*F.rot(u*(j%2==0 and .6 or -.83)),
                (.075+.94*f)*(1-.44*F.smooth((u-1.12)/1.3))
        end
        local l=fx:layer("Pulse tier",roll,t0,2.84+j*.29,.078,.72)
        l:ball(radius*1.76,hue,.97)
        for k=1,fx.lite and 5 or 8 do
            local a=k*tau/(fx.lite and 5 or 8)
            local cf=C(0,.55,0)*F.flat
            l:arc(cf,radius*.93,a,1.34,.94,0,hue,1.09,.91,-.39,.28)
            l:arc(cf,radius*.97,a+.14,1.25,.15,0,j<2 and white or tangerine,1.68,.91,.18,.31)
            if k%2==0 then
                local p=F.rad(a,radius,.15)
                l:stroke(p,p+F.rad(a+.66,.8,1.5),.65,0,hue,1.12,.98,Y*.93,F.rad(a,1,.14))
            end
        end
    end
    local shell=fx:layer("Heat mirage",function(t,u)
        return C(0,4.63,.09)*F.roll(.16*math.sin(t*3.06)),.03+.97*F.ease(u/.73)
    end,.92,3.68,.22,.81)
    shell:ball(10.6,rgb(209,4,60),.13)
    shell:ring(C(),5.24,.063,scarlet,1.93)
    for _,s in {-1,1} do
        shell:arc(C(),5.46,s*.42,s*1.13,.13,0,amber,1.68)
        channel(shell,V(s*2.8,-2.71,2.3),V(s*1.87,3.5,2.03),fx.rng,rose,.048,.56,13,false)
    end
    local marks=fx:layer("Blast fractures",function(_,u)
        return C(0,.081,0),.077+.923*F.ease(u/.41)
    end,start,4.11,.048,1.11)
    for i=1,fx.lite and 7 or 13 do
        local a=i*2.4
        local p=F.rad(a,2)
        for j=1,4 do
            local q=F.rad(a+.1*math.sin(i*j),j*2.05+1)
            marks:stroke(p,q,.92-j*.13,.44-j*.08,F.ink,0)
            marks:stroke(p+Y*.04,q+Y*.04,.28-j*.049,.071,scarlet,1.95)
            p=q
        end
    end
    spray(fx,scarlet,rose,9.84,3.16,start,2.57)
    F.wave(fx,Y*.28,12.4,scarlet,start,1.47)
    F.wave(fx,Y*.15,8.42,amber,1.43,1.78)
    F.spark(fx,Y,amber,start+.17,2.19,8.84,6.71,12)
end

local function ash(fx)
    local start=.75
    ignition(fx,start)
    -- The low bursts fan out in a different plane from the ascending soot.
    for i=1,fx.lite and 5 or 9 do
        local a=i*2.4
        local t0=start+.087*i
        local d=fx.rng:NextNumber(1.81,4.66)
        local fire=fx:layer("Secondary",function(t,u)
            local f=F.ease(u/.41)
            return C(F.rad(a,d*f,.44+.77*f+u*.3))*F.roll(t+i),.17+f*.85
        end,t0,t0+1.86,.04,.91)
        fire:ball(2.71,tangerine)
        fire:arc(C(0,0,.78),1.18,1.12,4.21,.65,0,amber,1.9)
        fire:star(C(0,0,1.4),1.61,white,2.36,1.74)
        fire:halo(O,4.74,amber,.67)
        if i%3==0 then fire:burst("fire_main",amber,6,3.21,7,1,.63,.64,71,2) end
    end
    for i=0,6 do
        local l=fx:layer("Convective column",function(_,u)
            local f=F.ease(u/.75)
            return C(.51*math.sin(i+u),1.09+f*i*1.41+u*.85,-.34)*F.rot(-1.24*u),
                .13+.89*f
        end,start+.067*i,3.71+.11*i,.17,1.02)
        l:ball(4.14+.45*math.sin(i),rgb(74,34,31),.98,Enum.Material.SmoothPlastic)
        if i==3 then l:light(scarlet,2,12) end
        for k=1,3 do
            l:arc(F.flat,2.11,k*tau/3,1.84,.25,0,scarlet,1.59,.86,.61,.64)
        end
        if i%2==0 then l:burst("smoke_main",rgb(39,28,35),8,5.63,9.21,1.84,.09,.81,48,2.89) end
    end
    -- Three rings of billows, brightest below and darkest at the center of the cap.
    for row=0,2 do
        local n=fx.lite and 6 or 10
        for i=1,n do
            local a=tau*i/n+row*1.82
            local h=fx.rng:NextNumber(-.63,.66)+row*1.63
            local d=({3.16,4.12,2.67})[row+1]*fx.rng:NextNumber(.93,1.19)
            local r=fx.rng:NextNumber(1.78,2.72)
            local t0=.94+row*.132+fx.rng:NextNumber(0,.14)
            local l=fx:layer("Ash bank",function(_,u)
                local f=F.ease(u/1.03)
                local rise=F.ease(u/.84)
                return C(F.rad(a+.29*u,d*f+.42*u,1.65+rise*(6.47+h)+u*1.27))
                    *F.roll(.23*math.sin(a+u)),.06+.73*f+.16*u
            end,t0,4.25+row*.14,.17,1.12)
            local tone=fx.rng:NextInteger(29,62)
            l:ball(r*2,rgb(tone+13,tone-3,tone+1),.97,Enum.Material.SmoothPlastic)
            l:arc(C(0,0,.57*r),r*.87,-2.47,1.63,.18,0,scarlet,1.29,.87)
            l:arc(C(0,0,.44*r),r*.89,.54,1.67,.22,0,rgb(133,76,74),.51,.76)
        end
    end
    for j=1,3 do
        local t0=1.33+(j-1)*.52
        local l=fx:layer("Dry lightning",function(t,u)
            return C(0,7.72+(t-1.4)*1.61,0)*F.rot(.16*math.sin(3*t)),
                .89+.11*F.ease(u/.36),.79+.2*math.cos(u*29)
        end,t0,t0+.89,.043,.37)
        for _,s in {-1,1} do
            local a=V(s*1.48,-2.54,3.21)
            local b=V(s*6.24,1.05,3.77)
            local c=V(s*1.63,5.15,4.69)
            channel(l,a,b,fx.rng,scarlet,.106,.82,9,true)
            channel(l,b,c,fx.rng,scarlet,.094,.86,9,false)
        end
    end
    spray(fx,tangerine,white,8.86,5.1,start,2.38)
    F.spark(fx,Y,tangerine,start+.47,2.27,8.21,8.39,14)
    F.wave(fx,Y*.21,11.63,tangerine,start,1.81)
end

return {
    [1]={title="Skybreaker",accent=cyan,build=bolt,peak=1.79,focus=7.39,height=22,tilt=.19,bloom=.29},
    [6]={title="Violet Caldera",accent=purple,build=dome,peak=1.83,focus=3.87,height=19.94,tilt=.22,bloom=.24},
    [7]={title="Ember Pulse",accent=scarlet,build=pulse,peak=1.94,focus=4.73,height=17.78,tilt=.21,bloom=.25},
    [13]={title="Ashfall",accent=tangerine,build=ash,peak=2.26,focus=7.16,height=23.72,tilt=.23,bloom=.25},
}
