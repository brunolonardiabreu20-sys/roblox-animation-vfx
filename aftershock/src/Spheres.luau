-- Four spells in the Aftershock basin. All poses are functions of the cast clock.
local F = require(script.Parent:WaitForChild("Forge"))
local C,V,A,rgb = CFrame.new,Vector3.new,CFrame.Angles,Color3.fromRGB
local O,X,Y = Vector3.zero,Vector3.xAxis,Vector3.yAxis
local tau,cos,sin = F.tau,math.cos,math.sin
local ice,white,sky,blue = rgb(104,230,255),rgb(245,251,255),rgb(18,150,255),rgb(28,56,241)
local indigo,violet,pink,blush = rgb(46,13,121),rgb(147,37,255),rgb(255,16,123),rgb(255,149,211)
local night = rgb(4,2,17)

local function polar(a,r,z)
    return V(cos(a)*r,sin(a)*r,z or 0)
end

-- Build an irregular discharge once. Rigid rotations and staggered pulses move the
-- branches without regenerating attachment positions on each rendered frame.
local function discharge(l,p,q,w,c,rng,n)
    local axis = (q-p).Unit
    local side = axis:Cross(math.abs(axis.Y)<.88 and Y or X).Unit
    local cross = axis:Cross(side)
    local a = p
    for j=1,n do
        local f = j/n
        local b = p:Lerp(q,f)
        if j<n then
            b += (side*rng:NextNumber(-.61,.61) + cross*rng:NextNumber(-.41,.41))*(.63+sin(f*math.pi)*.68)
        end
        local size = w*(1-.46*f)
        l:stroke(a,b,size*2.8,size*2.5,c,1.5,.73)
        l:stroke(a,b,size,size*.83,white,2.05)
        if j%4==2 and not l.lite then
            l:stroke(b,b+axis*.76+side*.74-cross*.13,size*.93,0,c,2.26)
        end
        a = b
    end
end

-- 03 · A suspended conductor feeds a translucent half-dome at ground level.
local function aegis(fx)
    local rng = fx.rng
    local base = C(0,.18,0)
    local function spread(t)
        return (.03+.97*F.ease((t-.43)/.93))*(1-.99*F.smooth((t-3.39)/.77))
    end
    local function chamber(t)
        return base,spread(t)
    end
    local field = fx:layer("Rose glass",chamber,.39,4.18,.22,.54)
    field:ball(17,rgb(41,23,138),.32)
    field:ring(F.flat,8.47,.16,violet,1.53)
    field:ring(F.flat,7.92,.049,pink,2.05)
    field:arc(C(),8.52,0,math.pi,.17,.11,violet,1.68)
    field:arc(C(),8.62,.38,2.3,.05,.13,sky,1.44)
    for j=1,6 do
        local meridian = F.rot(j*math.pi/6)
        field:arc(meridian,8.49,.06,math.pi-.12,.11,.04,blue,1.03,.55)
    end
    for i=1,3 do
        local ribbons = fx:layer("Glass reflections",function(t)
            return base*F.rot(.45*t+i*2.09),spread(t)
        end,.52,4.19,.37,.61)
        for j=1,4 do
            local a = j*.261+.15
            ribbons:arc(C(0,sin(a)*8.51,0)*F.flat,cos(a)*8.51,j*.11,.6-j*.074,
                .16-j*.019,0,j==3 and pink or sky,1.55,.76)
        end
    end

    local foot = fx:layer("Splash crown",function(t)
        return base*F.rot(t*.39),spread(t),.9+.1*sin(7*t)
    end,.44,4.21,.17,.53)
    for j=1,(fx.lite and 19 or 34) do
        local a = j*2.39996
        local p = F.rad(a,5.16,.01)
        local q = F.rad(a+.18,rng:NextNumber(7.31,9.4),rng:NextNumber(.59,2.27))
        local u,v = F.rad(a,1.4,.06),Y*q.Y*.69
        foot:stroke(p,q,1.19,0,j%3==0 and violet or pink,1.12,.87,u,v)
        foot:stroke(p+Y*.12,q+Y*.06,.23,0,blush,1.62,.81,u,v)
        if j%3==0 then foot:stroke(q+Y*.24,q+Y*.75,.13,0,ice,1.99) end
    end
    local function corePose(t)
        return C(0,3.28+.24*sin(t*5.5),0),(.08+.92*F.ease(t/.69))*(1-.96*F.smooth((t-3.54)/.71))
    end
    local core = fx:layer("Fuchsia conductor",corePose,0,4.27,.21,.44)
    core:ball(2.96,white)
    core:light(pink,4.7,21)
    core:halo(O,9,pink,.82)
    core:star(C(),2.4,blush,2.82,.84)
    local loop = fx:layer("Petals",function(t)
        local cf,k = corePose(t)
        return cf*F.roll(1.8*t),k
    end,.16,4.2,.14,.44)
    loop:ring(C(),1.68,.19,pink,1.92)
    for j=1,7 do
        local cf = F.roll(j*tau/7)
        loop:arc(cf,1.62,0,.71,.37,0,pink,1.85,1,0,.86)
        loop:arc(cf,2.45,.71,.26,.13,0,blush,2,1,0,-.73)
    end
    for i=1,(fx.lite and 8 or 14) do
        local a = i*2.39996
        local elevation = .09+.97*((i*7)%13)/13
        local tip = F.rad(a,8.48*cos(elevation),8.48*sin(elevation))
        local strand = fx:layer("Radial charge",function(t)
            local k = .45+.55*F.smooth(.5+.53*sin(t*8+i*3.47))
            return base*F.rot(t*(i%2==0 and .56 or -.34)+.07*sin(i+t*7)),spread(t),k
        end,.49+(i%5)*.063,4.01,.17,.34)
        discharge(strand,Y*3.1,tip,.092,i%3==0 and ice or pink,rng,8)
        if i%2==0 then strand:star(C(tip),.41,ice,2.01) end
    end
    F.wave(fx,.24*Y,10.75,pink,.46,1.19)
    F.wave(fx,.24*Y,11.6,violet,3.39,1.04)
end

-- 04 · A tiny constellation draws a thread out of the sky and into its orbit.
local function northstar(fx)
    local function rise(t)
        return .17+.83*F.ease(t/1.23)
    end
    local function globe(t)
        local z = rise(t)
        return C(0,2.04+3.37*z+.38*sin(3.28*t)+6.8*F.smooth((t-3.3)/.99),0),
            z*(1-.92*F.smooth((t-3.24)/.96))
    end
    local shell = fx:layer("Midnight",globe,.02,4.37,.23,.63)
    shell:ball(9.14,rgb(5,8,57),.84)
    shell:ring(C(),4.68,.077,blue,1.68)
    shell:arc(C(),4.56,1.69,1.24,.02,.13,sky,1.62)
    shell:light(blue,3.7,16)
    for k=1,3 do
        local l = fx:layer("Star chart",function(t)
            local cf,z = globe(t)
            return cf*F.rot(.42*sin(1.8*t+k*.68))*F.roll(.33*cos(t+k)),z
        end,.09,4.21,.25,.67)
        local a = ({.48,2.71,4.74})[k]
        local p = polar(a,k==1 and 1.43 or 2.37,4.36)
        local q = polar(a+1.32,2.19,4.53)
        l:stroke(p,q,.042,.009,ice,1.98,.7)
        l:arc(C(),4.29,a,1.24,.14,.011,blue,1.72)
        l:halo(p,3.4,blue,.83)
        l:star(C(p)*F.roll(.1*k),k==1 and 1.69 or .73,white,2.54,.54)
        l:star(C(q),.32,sky,2.34)
        l:stroke(p-X*.8-Y*1.48,p+X*.8+Y*1.48,.025,.082,sky,2.02)
        for j=1,(fx.lite and 5 or 12) do
            local b = j*2.3999+a
            local r = 1.82+(j%7)*.32
            local dot = polar(b,r,math.sqrt(22-r*r))
            l:stroke(dot,dot+Y*.102,.076,.024,j%3==0 and white or sky,1.97)
        end
    end
    -- Offset the bends of the strands so their tips pass each other while drifting.
    for j=1,(fx.lite and 4 or 9) do
        local ribbon = fx:layer("Silk",function(t)
            local cf,k = globe(t)
            return cf*F.rot(.22*sin(t*2.8+j*.61)+.12)*F.roll(.091*sin(2*t+j*.32)),k,
                .71+.28*sin(t*3.5+j*.68)
        end,.11+j*.039,4.41,.47,.81)
        local dx=(j-4)*.17
        local mid=V(3.1+dx,3.68,3.08)
        local kink=V(4.17+dx,8.55,-1.21)
        local top=V(3.65+dx*1.69,13.48,-1.54)
        local color=j%4==0 and ice or j%3==0 and sky or blue
        local w=j%4==0 and .082 or .24
        ribbon:stroke(V(-1,-2.14,4.18),mid,.021,w,color,1.36,.87,V(.43,3.96,.53),V(.27,2.85,-.62))
        ribbon:stroke(mid,kink,w,w*.88,color,1.36,.86,V(.19,2.36,-.6),V(3.06,1.56,-.39))
        ribbon:stroke(kink,top,w*.88,0,color,1.25,.82,V(2.58,1.61,-.49),V(3.45,2.31,0))
    end
    for j=1,3 do
        local l = fx:layer("Swept halo",function(t)
            local cf,z=globe(t)
            return cf*F.roll(j*2.095+.45*t)*A(.86,0,0)*F.roll(2.4*t),z
        end,.14*j,4.18,.24,.61)
        l:arc(C(),5.21,.5,2.62,.18,0,blue,1.47)
        l:arc(C(),5.34,.55,1.48,.061,0,ice,1.57)
        l:star(C(polar(.5,5.21)),.42,ice,2.13)
    end
    F.wave(fx,.13*Y,5.6,blue,.22,1.52)
end

-- 09 · Ragged counter-rotating blades shear into a black, opaque pupil.
local function abyss(fx)
    local rng=fx.rng
    local function eye(t)
        local k=.04+.96*F.ease(t/.88)
        return C(0,8.39+.22*sin(t*4),0)*A(-.16,.11,0),
            k*(1-.99*F.smooth((t-3.07)/.91))
    end
    local pit=fx:layer("Event horizon",eye,0,4.07,.19,.28)
    pit:ball(3.84,night)
    pit:ring(C(),1.99,.16,ice,2.07)
    pit:ring(C(),2.19,.071,blue,1.69)
    pit:light(violet,3.25,24)
    for j=1,3 do
        local speed=({.92,-1.43,2.09})[j]
        local ring=fx:layer("Undertow bands",function(t)
            local cf,k=eye(t)
            return cf*F.roll(speed*t*(1+.56*F.smooth((t-2.28)/.98))),k
        end,.034*j,4.04,.23,.41)
        local radius=9.26-j*1.77
        for m=1,7 do
            local angle=m*tau/7+.1
            ring:arc(C(),radius,angle,1.38,1.24,0,night,0,.94,-.31,-1.23)
            ring:arc(C(),radius+.24,angle,1.42,.43,0,j==3 and blue or indigo,1.37,.9,-.31,-1.23)
            ring:arc(C(),radius+.4,angle,1.31,.093,0,j==2 and pink or violet,1.85,.83,-.31,-1.23)
            if j==1 then
                local h=polar(angle+.46,radius+1.23,.53)
                ring:stroke(polar(angle,radius-.83),h,.75,0,indigo,1.26,.84,
                    polar(angle+.91,2.04),polar(angle-.69,1.8))
            end
        end
        -- Irregular corona. Keep every point outside the pupil.
        local n=fx.lite and 27 or 45
        local first=polar(0,radius-.68,.46)
        local prev=first
        for i=1,n do
            local a=i*tau/n
            local p=i==n and first or polar(a,radius+rng:NextNumber(-1.02,.61),rng:NextNumber(.03,1.02))
            local color=j==1 and violet or j==2 and blue or ice
            ring:stroke(prev,p,.18,.085,j==3 and violet or indigo,1.73)
            ring:stroke(prev,p,.074,.051,color,1.97)
            if not fx.lite and i%4==0 then
                ring:stroke(p,p+polar(a-.66,1.28),.089,0,color,1.96)
            end
            prev=p
        end
    end
    for i=1,(fx.lite and 5 or 10) do
        local drift=fx:layer("Falling stars",function(t)
            local cf,k=eye(t)
            local phase=(t*.78+i*.439)%1
            local r=8.4-6.36*phase
            return cf*F.roll(i*2.4+phase*phase*3.31)*C(r*k,0,.74*k),k*math.sin(math.pi*phase)
        end,.04*i,3.85,.17,.39)
        drift:star(C(),.42,i%2==0 and ice or pink,2.21)
        drift:stroke(O,V(.81,-1.81,-.26),.098,0,violet,1.8,.97,-Y*.78,V(.57,-.28,-.15))
    end
    local flash=fx:layer("Pinch",function(_,u)
        return C(0,8.39,0),.13+.87*F.ease(u/.16)
    end,3.76,4.32,.07,.4)
    flash:star(C(),2.81,ice,2.71,2.38)
    F.wave(fx,Vector3.new(0,8.39,0),7.69,violet,3.78,.72,C())
end

-- 14 · Latitude ripples and charged knots cling to a translucent planetary shell.
local function storm(fx)
    local rng = fx.rng
    local function center(t)
        local k=.06+.94*F.ease(t/.92)
        return C(0,2.4+5.56*k+.26*sin(3*t),0),k*(1-.99*F.smooth((t-3.6)/.7))
    end
    local core=fx:layer("Arc reactor",function(t)
        local cf,k=center(t)
        return cf,k*(.94+.061*sin(14*t))
    end,0,4.34,.21,.39)
    core:ball(2.87,white)
    core:light(sky,4.84,22)
    core:halo(O,10.8,sky,.81)
    core:star(C(),2.62,white,2.52)
    local sphere=fx:layer("Blue atmosphere",function(t)
        local cf,k=center(t)
        return cf,k*(.14+.86*F.ease((t-.33)/.94))
    end,.29,4.29,.19,.54)
    sphere:ball(13.34,rgb(6,33,115),.33)
    sphere:ring(C(),6.71,.135,ice,2.14)
    sphere:ring(C(),6.86,.073,blue,1.77)
    sphere:arc(C(),6.8,.73,1.42,.36,0,ice,1.91)
    for j=1,(fx.lite and 4 or 7) do
        local r=fx:layer("Plasma wreath",function(t)
            local cf,k=center(t)
            return cf*F.roll(j*1.29+t*1.52)*A(j*.41,.47,0)*F.roll(-2*t),k
        end,.06*j,4.18,.31,.71)
        r:arc(C(),2.14,.24,3.93,.61,0,sky,1.52,.92,.7,.82)
        r:arc(C(),2.39,.26,3.04,.16,0,ice,2.09,.93,.7,.82)
        r:arc(C(),3.02,.13,3.92,.35,0,blue,1.6,.79,-.54,.73)
    end

    for j=1,(fx.lite and 5 or 8) do
        local drift=F.rot(j*tau/8)*F.roll(.66*sin(j*1.72))
        local stream=fx:layer("Ionosphere",function(t)
            local cf,k=center(t)
            return cf*F.rot(.62*t)*drift*F.roll(t*(j%2==0 and .7 or -.49)),
                k*(.14+.86*F.ease((t-.33)/.94)),.75+.23*sin(6*t+2*j)
        end,.39+.034*j,4.19,.19,.71)
        local function shellPoint(a,r)
            local latitude=.17*sin(a*5+j*2.36)+.089*sin(a*11+j*.77)
            return polar(a,r*cos(latitude),r*sin(latitude))
        end
        local n=fx.lite and 9 or 15
        local start=j*.96
        local step=2.32/n
        local p=shellPoint(start,6.76)
        for i=1,n do
            local a=start+step*i
            local q=shellPoint(a,6.76)
            local w=.045+.11*sin(math.pi*i/n)
            stream:stroke(p,q,2.51*w,2.12*w,blue,1.36,.79)
            stream:stroke(p,q,w,w*.63,i%4==0 and white or ice,1.79,.91)
            if i%4==1 then
                local b=shellPoint(a+.14,6.91)
                stream:stroke(q,b,w*.69,0,ice,1.93,.83,q.Unit*.77,-b.Unit*.57)
            end
            p=q
        end
        local knot=shellPoint(start,6.76)
        stream:star(C(knot),.53,ice,2.37)
        if j%2==1 then discharge(stream,knot.Unit*2.17,knot,.06,sky,rng,6) end
    end
    F.wave(fx,Y*.19,8.71,sky,.18,1.31)
    F.wave(fx,Y*.19,10.51,ice,3.37,1.1)
end

return {
    [3]={title="Rose Aegis",build=aegis,accent=pink,peak=1.74,focus=4.01,height=18.6,tilt=.24,bloom=.29},
    [4]={title="Northstar",build=northstar,accent=sky,peak=2.11,focus=8.82,height=22.53,tilt=.12,bloom=.33},
    [9]={title="Abyssal Eye",build=abyss,accent=violet,peak=1.88,focus=8.29,height=22.22,tilt=.18,bloom=.35},
    [14]={title="Stormglass",build=storm,accent=ice,peak=2.21,focus=7.59,height=19.78,tilt=.16,bloom=.31},
}
