-- Four projectiles. Every stroke, spark and smoke knot has an absolute-time pose.
local F=require(script.Parent:WaitForChild("Forge"))
local C,A,V,rgb=CFrame.new,CFrame.Angles,Vector3.new,Color3.fromRGB
local X,Y,Z,O=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis,Vector3.zero
local hot,gold,flame,scarlet=F.hot,rgb(255,177,18),rgb(255,71,4),rgb(255,9,38)
local plum,violet,blue,ice=rgb(92,18,155),rgb(128,34,255),rgb(23,67,255),rgb(50,201,255)
local function radial(a,r)
    return V(0,r*math.cos(a),r*math.sin(a))
end

-- 02. The projectile moves on, but soot expands where the hot tip used to be.
local function cinder(fx)
    local hit=3.19
    local function flight(t)
        local d=hit-t
        return V(-12.1+6.87*d,.86+2.92*d,-.71*d)
    end
    local function axis(t)
        return C(flight(t))*F.roll(.402)*F.rot(.094)
    end
    local nose=fx:layer("White coal",axis,.03,hit+.08,.23,.11)
    nose:ball(1.44,hot)
    nose:halo(O,6.35,flame,.7)
    nose:light(flame,4.35,15)
    nose:stroke(-X*.92,X*4.1,.04,2.14,gold,1.42)
    nose:stroke(-X*1.12,X*2.41,.03,1.15,hot,2.45)
    for j=1,3 do
        local layer=fx:layer("Turbulent sparks",function(t)
            return axis(t)*A(t*(1.51+j*.43)+j,0,0)
        end,.07*j,hit+.08*j,.32,.25)
        for i=1,fx.lite and 6 or 13 do
            local a=i*2.4
            local p=radial(a,.45)+X*.29
            local q=radial(a+.54,.55+(i%4)*.51)+X*(2.1+(i%5)*1.09+j)
            layer:stroke(p,q,.21+(i%4)*.14,0,i%3==0 and gold or flame,1.13,.81,
                X*1.44+radial(a,1.12),X*1.84-radial(a,.5))
            if i%2==1 then layer:stroke(q,q+.54*X,.091,0,hot,2.13) end
        end
    end
    for i=0,39 do
        local birth=.02+i*.08
        local center=flight(birth)
        local a=2.4*i
        local dir=radial(a,1.18)
        local cool=rgb(48+i%3*11,26,38)
        for j=1,fx.lite and 1 or 2 do
            local drift=j==1 and dir or -dir
            local puff=fx:layer("Rolling soot",function(_,u)
                local f=F.ease(u/1.45)
                local p=center+drift*(.26+f*1.21)+Y*(u*.87)+X*(.39*math.sin(a+u*3.05))
                return C(p)*F.roll(a+u*1.84),.23+f
            end,birth,math.min(birth+1.76,4.49),.095,.66)
            puff:ball(j==1 and 2.62 or 1.94,cool,.94,Enum.Material.SmoothPlastic)
            puff:arc(C(0,0,.71),.75,.2,2.5,.17,0,rgb(196,40,4),.62,.81)
            local coal=fx:layer("Spent ember",function(_,u)
                return C(center+drift*(.53+u*1.54)+Y*u*.89+Z*.75),.54+F.ease(u/.47)*.76
            end,birth,birth+.82,.059,.52)
            coal:ball(j==1 and 1.47 or .88,i%3==0 and gold or flame,.94)
            if i%4==0 and j==1 then
                puff:burst("smoke_main",cool,6,4.17,3.85,1.51,0,.72,72,1)
            end
        end
    end
    local strike=flight(hit)
    local l=fx:layer("Coal shower",F.at(C(strike)),hit,4.47,.012,.87)
    l:light(flame,6,21)
    l:star(C(),2.5,gold,2.66,1.64)
    l:burst("fire_main",flame,19,3.54,11,.96,.64,.76,78,-9)
    F.spark(fx,strike,gold,hit,1.25,6.32,6.9,19)
end

-- 05. The rings are stationary in world space. Each opens as the lance reaches it.
local function needle(fx)
    local y=5.48
    local function x(t) return -12.6+10.85*math.max(0,t-.36) end
    local function path(t) return C(x(t),y,0) end
    local tip=fx:layer("Garnet spear",function(t)
        return path(t),.09+.91*F.ease(t/1.29)
    end,.01,3.47,.12,.43)
    tip:light(scarlet,5.7,16)
    tip:halo(-X*1.02,5.26,scarlet,.58)
    tip:stroke(O,-X*14,.12,.63,scarlet,1.92)
    tip:stroke(O,-X*14,.23,.032,hot,2.44)
    tip:star(C(-.94,0,0),.68,hot,2.58,2.46)
    for i=1,4 do
        local r=radial(i*math.pi*.5,1)
        local edge=-X*3.16+r*1.34
        tip:stroke(edge,O,.26,.02,scarlet,1.96)
        tip:stroke(edge,-X*2.01,.23,.07,scarlet,1.99)
        tip:stroke(-X*2.53+r*.67,O,.11,0,hot,2.47)
    end
    for j=1,fx.lite and 3 or 5 do
        local a=j*2.4
        local l=fx:layer("Crimson discharge",function(t)
            return path(t)*A(a+t*(j%2==1 and 3.61 or -4.63),0,0),F.ease(t/1.33)
        end,.15+j*.04,3.71,.3,.58)
        local p=-X*1.75
        for i=1,16 do
            local r=math.sin(i*2.65+j)*.44+1.03
            local q=-X*(1.83+i*.89)+radial(i*.62,r)
            l:stroke(p,q,.084,.037,scarlet,2.02,.86)
            if i%3==0 then
                l:stroke(p,q+radial(i*.58,.69),.071,0,scarlet,1.81)
                l:stroke(q,q-X*2.13,.054,0,hot,1.82,.87)
            end
            p=q
        end
    end
    for j=0,5 do
        local gate=-10+j*4.13
        local onset=.36+(gate+12.6)/10.85
        local r=2.05+(j%3)*.49
        local l=fx:layer("Breach hoop",function(t)
            local u=t-onset
            return C(gate,y,0)*F.rot(1.27-.23*math.sin(t*3.5+j))*F.roll(t*2.62),
                .14+.79*F.smooth((u+.42)/.4)+.39*F.ease(u/.41)
        end,onset-.43,onset+1.49,.29,.82)
        l:ring(C(),r,.127,plum,1.24)
        for i=1,4 do
            local a=i*math.pi*.5
            l:arc(C(),r,a,1.1,.173,0,violet,1.5,.93)
            l:arc(C(),r*.79,a+.32,.75,.082,.013,scarlet,1.71)
            l:stroke(F.roll(a)*X*r,F.roll(a)*X*(r+.57),.14,0,scarlet,1.96)
        end
        local shock=fx:layer("Pierced seal",function(_,u)
            return C(gate,y,0)*F.rot(1.27),F.ease(u/.47)
        end,onset,onset+.77,.035,.49)
        for i=1,fx.lite and 8 or 16 do
            local d=F.roll(i*2.4)*X
            shock:stroke(d*r,d*(r+1.14+i%4*.39)-Z*(i%3),.118,0,i%3==0 and hot or scarlet,2.17)
        end
    end
end

-- 08. Each taper has a separate curling tip and rolls around the line of travel.
local function pyre(fx)
    local hit=3.09
    local function path(t)
        local d=hit-t
        return C(-8.81+4.86*d,1.38+3.31*d,.42-.62*d)*F.roll(.598)*F.rot(.103)
    end
    local head=fx:layer("Sun drop",function(t)
        return path(t),(.94+.059*math.cos(t*12))*F.ease(t/.73)
    end,.01,hit+.14,.25,.17)
    head:ball(3.43,hot)
    head:halo(O,8.6,flame,.75)
    head:light(gold,5.26,18)
    for row=1,3 do
        local hue=({flame,gold,hot})[row]
        for j=1,fx.lite and 6 or 11 do
            local a=j*2.4+row
            local n=10.5-row*1.41+math.cos(a*3.6)*1.86
            local r=2.68-row*.41
            local l=fx:layer("Twisting flame",function(t)
                local roll=a+(.7+.23*row)*t+.33*math.sin(t*5.3+j)
                local flicker=.91+.113*math.sin(t*6.71+a)
                return path(t)*A(roll,0,0),flicker*F.ease(t/.92)
            end,.037*row,hit+.27,.17,.41)
            local p=V(-1.34,.43,0)
            local q=V(1.14,r,.19)
            local m=V(n*.68,r-.56,.13)
            local tip=V(n,r+.34*math.cos(a),.74)
            l:stroke(p,q,.28,1.13,hue,1.19,.93,Y*1.52,X*1.67)
            l:stroke(q,m,1.14,.49,hue,1.08,.92,V(1.42,-.24,.57),V(1.16,.74,.52))
            l:stroke(m,tip,.52,0,hue,1.26,.92,V(.84,.96,0),V(1.08,-.86,.48))
            l:stroke(m+Y*.44,tip+X*.93,.126,0,hue,1.6,.88,X*1.07,V(.85,-.55,.44))
            if row==1 then
                l:stroke(q+Y*.51,tip+X*.43,.076,0,flame,1.82,.93,V(3,1.65,.42),V(2.61,2,0))
                l:stroke(tip+X*.34,tip+X*1.16,.16,0,gold,2.21)
            end
        end
    end
    local impact=path(hit).Position
    F.wave(fx,V(impact.X,.14,impact.Z),7.17,flame,hit,1.29)
    F.spark(fx,impact,flame,hit,1.42,5.77,7.65,20)
    local flare=fx:layer("Flameout",F.at(C(impact)),hit,4.44,.02,1.06)
    flare:star(C(),3.67,hot,2.84,1.48)
    flare:light(flame,7.94,18)
    flare:burst("fire_main",gold,26,4.4,12,1.12,.57,.67,45,4)
end

-- 12. A steady four-point core glides ahead of rotating violet ribbons.
local function wish(fx)
    local function flight(t)
        local u=1.87-t
        return C(-2.89+5.36*u,5.29+3.77*u+1.74*math.max(0,-u-1)^2,-.61*u)
    end
    local star=fx:layer("Compass star",function(t)
        return flight(t)*F.roll(.12+.13*math.sin(3.5*t)),.91+.09*math.cos(t*7.61)
    end,.07,3.39,.24,.45)
    star:halo(O,6.28,gold,.64)
    star:light(gold,4.47,13.71)
    star:star(C(),2.94,gold,1.94,.84)
    star:star(C(),2.26,hot,2.83,.82)
    star:ball(.98,hot)
    for j=0,3 do
        local cf=F.roll(j*math.pi*.5)
        for _,s in {-1,1} do
            star:stroke(cf*V(.12,s*.82,0),cf*X*2.67,.31,0,gold,1.56,.92,cf.RightVector*.37,cf.RightVector*1.91)
        end
    end
    for j=1,fx.lite and 4 or 7 do
        local hue=({blue,plum,violet,blue,ice,violet,scarlet})[j]
        local l=fx:layer("Stardust braid",function(t)
            return flight(t)*F.roll(.613)*F.rot(.094)*A(t*(1.65+j*.12)+j*2.4,0,0),F.ease(t/1.58)
        end,.11+.034*j,3.75,.33,.81)
        local p=O
        for i=1,8 do
            local q=X*(i*1.76)+radial(i*.98+j,.69+.37*math.cos(i*2.82+j))
            local w=(1.06-i/9)*(j==5 and .15 or .46)
            l:stroke(p,q,w,w*.88,hue,1.01,.82,X*.83+Y*.58,X*.71-Y*.47)
            l:stroke(q+Y*.38,q+Y*.56+X*.81,.085,0,hue,1.83,.8)
            p=q
        end
    end
    -- Freed specks drift from the position of the star when they were released.
    for i=1,fx.lite and 38 or 82 do
        local start=.09+((i*37)%83)*.037
        local a=i*2.41
        local origin=flight(start).Position
        local r=.082+.26*(.5+.5*math.sin(i*3.67))^3
        local velocity=V(math.cos(a)*.96,math.sin(a)*2.11,math.cos(a*2)*1.48)
        local hue=({ice,gold,violet,scarlet,blue})[i%5+1]
        local l=fx:layer("Loose stardust",function(_,u)
            return C(origin+velocity*u-Y*(u*u*.62))*F.roll(a+u*1.63),.84+.16*math.cos(u*9+a)
        end,start,math.min(4.52,start+1.83),.16,.96)
        if i%5==0 then l:star(C(),r*1.67,hue,2.47)
        else l:stroke(-X*r,X*r,r*.63,.015,hue,2.4) end
    end
end

return {
    [2]={title="Cinderfall",build=cinder,accent=flame,peak=1.86,focus=6.16,height=17.5,tilt=.14,bloom=.26},
    [5]={title="Garnet Lance",build=needle,accent=scarlet,peak=2.09,focus=5.46,height=15.7,tilt=.097,bloom=.27},
    [8]={title="Pyre",build=pyre,accent=gold,peak=1.94,focus=6.42,height=17.92,tilt=.13,bloom=.18},
    [12]={title="Wishing Star",build=wish,accent=violet,peak=1.87,focus=6.8,height=18.37,tilt=.12,bloom=.29},
}
