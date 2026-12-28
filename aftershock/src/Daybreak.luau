-- 100 · An eclipse opens two fans of moving blades. No external mesh or texture IDs.
local F=require(script.Parent.Forge)
local V,C,A,rgb=Vector3.new,CFrame.new,CFrame.Angles,Color3.fromRGB
local X,Y,Z,O=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis,Vector3.zero
local lavender,indigo,rose,ivory,gold=rgb(135,94,255),rgb(42,22,102),rgb(255,84,172),rgb(255,247,220),rgb(255,159,46)
local function height(t)
    return 2.2+6.05*F.smooth(t/1.16)+.33*math.sin(t*3)-4*F.smooth((t-3.63)/.83)
end
local function axis(t)
    return C(0,height(t),0),(.08+.92*F.ease(t/1.27))*(1-.96*F.smooth((t-3.64)/.67))
end
local function daybreak(fx)
    local rng=fx.rng
    local moon=fx:layer("Umbra",axis,0,4.31,.17,.31)
    moon:ball(4.56,rgb(10,5,23),1,Enum.Material.Neon)
    local halo=fx:layer("Limb",function(t)
        local cf,k=axis(t)
        return cf*F.roll(1.27*t),k
    end,0,4.34,.21,.5)
    halo:ring(C(),2.43,.24,lavender,2.46)
    halo:ring(C(),2.62,.064,ivory,2.78)
    for i=1,5 do
        local a=i*F.tau/5
        halo:arc(C(),2.53,a,.91,.32,0,i%2==0 and gold or rose,2.36)
        halo:arc(C(),2.74,a+.22,.73,.14,0,ivory,2.86)
    end
    local seal=fx:layer("Day star",axis,.82,4.19,.21,.44)
    seal:star(C(0,0,2.42),1.38,ivory,2.98,.49)
    seal:ring(C(0,0,2.42),.58,.056,gold,2.41)
    for _,s in {-1,1} do
        seal:stroke(Y*s*2.88,Y*s*6.42,.34,0,gold,2.73)
        seal:star(C(0,s*5.24,0),.69,ivory,2.45)
        for _,k in {-1,1} do
            seal:stroke(V(.89*k,3.47*s,0),Y*s*5.31,.098,.015,gold,2.32)
        end
    end
    local clock=fx:layer("Orrery",function(t,u)
        return C(0,height(t),-.83)*F.roll(.47*u),.21+.79*F.ease(u/1.18)
    end,.28,4.25,.19,.53)
    clock:ring(C(),3.53,.051,gold,2.63)
    clock:ring(C(),4.07,.087,lavender,1.67)
    for j=1,32 do
        local cf=F.roll(j*F.tau/32)
        clock:stroke(cf*X*3.21,cf*X*(j%4==0 and 4.72 or 3.57),.093,0,ivory,2.56)
        if j%4==0 then
            clock:star(cf*C(4.07,0,0),.38,gold,2.43,1.96)
            clock:arc(cf,4.42,.04,.63,.082,.017,ivory,2.19)
        end
    end
    local n=fx.lite and 7 or 11
    for _,side in {-1,1} do
        for row=0,1 do
            for j=0,n-1 do
                local f=j/(n-1)
                local start=.53+.46*f+.23*row
                local len=(11.7+2.4*math.sin(f*3.71)-4.5*f)*(1-.34*row)
                local width=(1.46-.64*f)*(1-.16*row)
                local wing=fx:layer("Pinion",function(t,u)
                    local k=F.smooth(u/.91)
                    local release=F.smooth((t-3.21-f*.27)/.68)
                    local angle=(1.44*(1-k)+(.79-1.49*f-.12*row)*k)
                        +.081*math.sin(t*4-f*2.92)+.52*release
                    local base=V(side*(2.41+1.16*k),height(t)-.75-f*.72,-1.31+row*1.47)
                    local cf=C(base)*F.rot(side*(.56-.67*f+.16*math.cos(t*2.8+f)))*F.roll(side*angle)
                    return cf,(.11+.89*k)*(1-.79*release)
                end,start,4.14+.19*f,.22,.53)
                local root=V(side*.11,0,0)
                local p=V(side*len*.58,.28,.58)
                local q=V(side*len,1.67+.76*(1-f),.18)
                local tangent=V(side*len*.24,.07,.04)
                local endT=V(side*len*.17,1.43,0)
                local hue=row==0 and lavender or gold
                -- Two overlapping planes with a dark gap and a gold leading edge.
                wing:stroke(root,p,.04,width,indigo,0,.98,tangent,tangent)
                wing:stroke(p,q,width,0,indigo,0,.98,tangent,endT)
                wing:stroke(p+Z*.05,q,width*.69,0,hue,1.23,.89,tangent,endT)
                wing:stroke(root,p+Y*width*.44,.055,.21,hue,1.93,.87,tangent,tangent)
                wing:stroke(p+Y*width*.44,q,.21,0,ivory,2.47,1,tangent,endT)
                wing:stroke(root,q,.11,.011,ivory,1.94,.91,tangent,endT)
                wing:stroke(p-Y*width*.45,q-Y*.57,.081,0,rose,1.91,.96,tangent,endT)
                if j%2==0 and row==0 then
                    wing:star(C(q),.53,ivory,2.53)
                    wing:stroke(q-Y*.49,q-Y*(1.9+f),.063,0,gold,2.75)
                end
                if not fx.lite then
                    local glint=fx:layer("Tip flare",function(t)
                        local cf,scale=wing.pose(t,t-start)
                        return cf*C(q*scale)*F.roll(t*3)
                    end,start+.83,start+1.51,.177,.44)
                    glint:star(C(),.98,ivory,2.48,.52)
                end
            end
        end
    end
    for j=1,2 do
        local l=fx:layer("Meridian",function(t,u)
            local a=j==1 and 1 or -1
            return C(0,height(t),0)*F.roll(a*.39)*A(1.31,0,0)*F.roll(a*u*1.6),F.ease(u/.83)
        end,.66,4.18,.29,.63)
        l:ring(C(),6.46,.046,j==1 and rose or gold,1.71)
        for i=1,3 do
            local cf=F.roll(i*F.tau/3)
            l:arc(cf,6.46,.13,.82,.16,0,ivory,2.24)
            l:star(cf*C(6.46,0,0),.37,gold,2.34)
        end
    end
    local floor=fx:layer("Shadow dial",function(t)
        return C(0,.14,0)*F.flat*F.roll(-.83*t),.12+.88*F.ease(t/1.47)
    end,.01,4.53,.23,.83)
    floor:ring(C(),6.92,.11,lavender,2.26)
    floor:ring(C(),6.45,.049,ivory,2.56)
    floor:light(lavender,6.61,24)
    floor:star(C(),4.36,rose,2.7)
    for i=1,12 do
        local cf=F.roll(i*math.pi/6)
        floor:arc(cf,7.32,0,.39,.24,0,gold,2.08)
        floor:arc(cf,6.24,0,.72,.29,0,lavender,2.47,.87,0,-1.62)
        floor:star(cf*C(6.92,0,0),.29,ivory,2.51,2.6)
    end
    F.wave(fx,Y*.37,12.5,lavender,1.49,1.51)
    F.wave(fx,V(0,8,-2),7.1,gold,1.53,1.13,C())
    for j=1,fx.lite and 23 or 67 do
        local x=rng:NextNumber(3.8,15.7)*(j%2==1 and -1 or 1)
        local p=V(x,rng:NextNumber(6.3,15.9),rng:NextNumber(-3.1,3.7))
        local start=rng:NextNumber(1.13,2.84)
        local size=rng:NextNumber(.074,.34)
        local l=fx:layer("Ember",function(_,u)
            return C(p+V(math.sin(4*u+j)*.49,-3.21*u-2.02*u*u,0))*F.roll(.36*math.sin(3*u+j))
        end,start,math.min(start+1.62,4.46),.15,.47)
        l:stroke(-Y*size,Y*size*1.38,size*.51,0,j%3==1 and gold or rose,2.7)
        if j%4==0 then l:star(C(),size*1.8,ivory,2.39) end
    end
end
return {title="Daybreak",accent=lavender,build=daybreak,peak=2.18,focus=7.35,height=24.7,tilt=.13,bloom=.34}
