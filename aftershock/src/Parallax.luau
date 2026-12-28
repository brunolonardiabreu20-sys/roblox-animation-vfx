-- 075 · A single trajectory changes direction on contact with an energy blade.
local F=require(script.Parent.Forge)
local C,V,A,rgb=CFrame.new,Vector3.new,CFrame.Angles,Color3.fromRGB
local X,Y,Z,O=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis,Vector3.zero
local cyan,sky,red,hot,gold=rgb(12,197,255),rgb(31,69,253),rgb(255,14,57),F.hot,rgb(255,150,30)
local hit=1.61
local point=V(1,5.27,0)
local function track(t)
    local s=t-hit
    if s<0 then return point+V(10*s+1.1*s*s,-math.sin(4.3*s)*1.21,1.4*math.sin(s*3)) end
    local u=math.max(0,s-.104)
    return point+V(-9.53*u-4.26*u*u,3.8*u+1.56*u*u,2.46*u)
end
local function parry(fx)
    local rng=fx.rng
    local blade=fx:layer("Prism saber",function(t)
        local wind=F.smooth(t/1.08)
        local swing=F.smooth((t-hit+.32)/.64)
        return C(point)*F.roll(-.25-.98*wind+1.83*swing-.42*F.smooth((t-2.35)/1.23))*F.rot(-.17),
            .12+.88*F.ease(t/.81)
    end,.02,3.92,.19,.76)
    -- Guard and tang.
    blade:stroke(-Y*5,-Y*2.21,.39,.41,F.ink,0)
    for i=1,8 do
        local p=-Y*(4.61-i*.26)
        blade:stroke(p-X*.19,p+X*.19+Y*.16,.052,.082,gold,2)
    end
    blade:star(C(0,-4.96,0),.64,gold,2.19)
    blade:ring(C(0,-2.16,0),.52,.145,gold,2.37)
    blade:star(C(0,-2.16,.05),.49,cyan,2.3)
    for _,s in {-1,1} do
        blade:stroke(-Y*2.42,V(s*2.14,-1.16,0),.54,0,gold,1.8,.9,X*s*1.63,Y*1.19)
        blade:stroke(-Y*2.28,V(s*1.89,-1.18,0),.12,0,hot,2.32,1,X*s*1.23,Y*.93)
        local a,b,c=V(s*.14,-1.74,0),V(s*.55,1.18,0),V(0,6.17,0)
        blade:stroke(a,b,.21,.59,sky,1.34)
        blade:stroke(b,c,.59,0,cyan,1.54)
        blade:stroke(a,b,.105,.16,hot,2.48)
        blade:stroke(b,c,.16,0,hot,2.48)
        blade:stroke(V(s*.74,-.84,0),V(s*1.04,1.24,0),.25,0,gold,2.32)
    end
    local target=fx:layer("Guard petals",function(t)
        return C(point)*A(0,1.09,0)*F.roll(t*.72),.2+.8*F.smooth(t/.76)+1.24*F.ease((t-hit)/.46)
    end,.18,2.41,.25,.62)
    for i=1,8 do
        local cf=F.roll(i*math.pi/4)
        target:arc(cf,3.69,.04,.71,.081,.012,gold,2)
        for _,s in {-1,1} do
            target:stroke(cf*V(3.64,0,0),cf*V(2.91,.45*s,0),.092,.016,gold,2.21)
        end
    end
    -- The red halo ends exactly when the blue one starts. The white center persists.
    local core=fx:layer("Ball",function(t)
        return C(track(t))*F.roll(t*2.65),.79+.21*math.sin(t*4)^2
    end,.01,3.23,.13,.28)
    core:ball(1.14,hot)
    core:star(C(),1.23,hot,2.7)
    for i,color in {red,cyan} do
        local entering=i==1
        local start,finish=entering and .01 or hit,entering and hit or 3.23
        local orb=fx:layer("Corona",function(t)
            return C(track(t))*F.roll(4.8*t)
        end,start,finish,entering and .11 or 0,entering and 0 or .26)
        orb:halo(O,5.94,color,.81)
        orb:light(color,4.8,13.7)
        orb:ring(C(),.92,.26,color,1.92)
        for n=1,3 do
            orb:arc(F.roll(n*2.09)*A(.91,0,0),1.25,.13,3.64,.22,0,color,2.17)
        end
        -- Each interval looks back to an earlier position. Clamp at the contact plane.
        local step=.052
        for n=1,11 do
            local width=1-(n-1)/11
            local delay=step*(n-1)
            local wake=fx:layer("Wake",function(t)
                local a=track(math.clamp(t-delay,start,finish))
                local b=track(math.clamp(t-delay-step,start,finish))
                if (b-a).Magnitude<.001 then return C(a),.001,0 end
                return CFrame.lookAt(a,b),(b-a).Magnitude
            end,start+delay,entering and math.min(hit+.104,finish+delay+step) or finish+delay+step,.013,.058)
            wake:stroke(O,-Z*1.05,width*1.04,width*.97,color,1.76,.86)
            wake:stroke(O,-Z*1.05,width*.19,width*.17,hot,2)
            for _,s in {-1,1} do
                local function drift(j) return V(math.cos(j*.49),math.sin(j*.49),0)*s*(.94+j*.069) end
                wake:stroke(drift(n),drift(n+1)-Z,.14*width,.11*width,color,1.97,.87)
            end
        end
    end
    local stop=fx:layer("Contact",F.at(C(point)),hit,hit+.14,0,.064)
    stop:star(F.roll(-.13),5.6,hot,3.12,1.79)
    stop:light(hot,6.4,21)
    local cut=fx:layer("Crescent",function(_,u)
        return C(point)*F.roll(.54-.79*F.ease(u/.82))*A(-.43,-.25,0),.32+.7*F.ease(u/.45)
    end,hit,2.84,.04,.89)
    for j=1,2 do
        local cf=j==1 and C() or A(1.08,.13,.24)
        local r=j==1 and 7.63 or 6.24
        cut:arc(cf,r,-1.43,2.79,0,1.02,j==1 and sky or red,1.61,.85,0,-1.54)
        cut:arc(cf,r-1.54,1.36,2.13,1.02,0,j==1 and cyan or gold,1.73,.89,0,-.82)
        cut:arc(cf,r+.31,-1.23,4.91,.031,.16,hot,2.31,1,0,-2.52)
        for i=1,15 do
            local a=rng:NextNumber(-1.03,2.77)
            local d,span,w=rng:NextNumber(-1.25,1.12),rng:NextNumber(.37,1.45),rng:NextNumber(.063,.31)
            if fx.lite and i>7 then continue end
            cut:arc(cf,r+d,a,span,w,0,i%3==0 and hot or cyan,2.01,.78,0,-.86)
        end
    end
    local fracture=fx:layer("Broken seal",function(_,u)
        return C(point)*F.roll(.88*u),.11+.96*F.ease(u/.57)
    end,hit,2.91,.026,.78)
    for i=1,7 do
        local a=i*F.tau/7
        local p=F.rad(a,2.43,math.cos(a)*1.8)
        F.fork(fracture,p,V(math.cos(a)*9.21,math.sin(a)*5.49,p.Z),i%2==1 and cyan or gold,rng,.064)
    end
    fracture:star(F.roll(.29),1.8,hot,2.9,2.07)
    fracture:light(cyan,3.7,16)
    F.spark(fx,point,gold,hit,1.8,10.8,6.86,29)
    F.wave(fx,Y*.2,10.81,cyan,hit,.93)
end
return {title="Parallax",accent=red,build=parry,peak=2.136,focus=5.26,height=22.58,tilt=.23,bloom=.26,track=track,hit=hit}
