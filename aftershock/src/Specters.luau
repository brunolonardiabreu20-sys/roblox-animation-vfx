-- The three asymmetric travelling effects on the bottom of the reference sheet.
local F=require(script.Parent:WaitForChild("Forge"))
local C,V,A,rgb=CFrame.new,Vector3.new,CFrame.Angles,Color3.fromRGB
local X,Y,Z,O=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis,Vector3.zero
local lime,jade,black=rgb(130,255,28),rgb(7,135,40),rgb(5,4,15)
local cyan,blue,plum,white=rgb(21,221,255),rgb(33,58,255),rgb(181,39,255),rgb(217,252,255)
local sun,coral=rgb(255,172,21),rgb(255,65,29)

local function current(fx)
    local rng=fx.rng
    local function path(x)
        return V(-9+18*x,3+5.55*math.sin(math.pi*x)+.8*math.sin(2*math.pi*x),-1.74*math.sin(x*5+.8))
    end
    -- Advancing, braided taper. Each band is a cubic in 3D with a hand-set tangent.
    local n=fx.lite and 12 or 19
    local function bend(x,t,k)
        local a=x*10+3.1*t+k
        local r=(1-.82*x)
        return path(x)+V(0,math.sin(a)*r,math.cos(a)*r)
    end
    for j=1,n do
        local x0=(j-1)/n
        local x1=j/n
        local start=.04+1.13*x0
        local band=fx:layer("Braided current",function(t,u)
            local advance=F.ease(u/.14)
            local p=path(x0)
            local around=(t-1.8)*.27
            return F.rot(around)*C(p)*A(t*1.36-2.44,0,0)*C(-p),1,.79+.16*advance
        end,start,2.69+1.31*x1,.1,.56)
        for k=0,(fx.lite and 3 or 6) do
            local angle=k*2.4
            local a,b=bend(x0,1.8,angle),bend(x1,1.8,angle)
            local da=(bend(x0+.005,1.8,angle)-bend(x0-.005,1.8,angle))/(.03*n)
            local db=(bend(x1+.005,1.8,angle)-bend(x1-.005,1.8,angle))/(.03*n)
            local w=k==0 and 1.23 or k<3 and .72 or .22
            local col=k==0 and blue or k%2==0 and cyan or blue
            band:stroke(a,b,w*(1.01-x0),w*(1.01-x1),col,k==0 and 1.4 or 1.09,.85,da,db,6)
            band:stroke(a,b,.077*(1-x0),.077*(1-x1),k%2==0 and white or cyan,1.99,.95,da,db,6)
        end
    end
    for j=1,6 do
        local l=fx:layer("Surface discharge",function(t)
            return F.rot((t-1.8)*.27)*C(0,.16*math.sin(t*11+j),0)
        end,.64+.285*j,1.48+.285*j,.084,.28)
        local last
        for i=0,34 do
            local x=i/34
            local v=path(x)+V(0,math.sin(x*17+j)*1.22+rng:NextNumber(-.37,.37),math.cos(x*17+j)*1.9)
            if last then
                l:stroke(last,v,.19,.11,plum,1.6)
                l:stroke(last,v,.059,.043,white,2.3)
                if i%7==3 then l:stroke(v,v+V(.35,1.01,-.15),.064,0,white,1.95) end
            end
            last=v
        end
    end
    for i=0,1 do
        local pos=path(i)
        local t0=.08+1.13*i
        local coil=fx:layer("Induction",function(t,u)
            return F.rot((t-1.8)*.27)*C(pos)*A(-.34,.93,0)*F.roll(t*4),F.ease(u/.37)*(1-.19*i)
        end,t0,3.19+i*.87,.14,.66)
        coil:star(C(),1.31,white,2.55)
        coil:light(cyan,3.1,11)
        for k=1,5 do
            coil:arc(A(k*.22,.1*k,0),2,k*1.26,2.12,.26,0,k%2==1 and cyan or blue,1.92,.98,.32,-1.1)
        end
    end
    F.spark(fx,path(1),cyan,2.78,1.32,4.64,4.91,13)
end

local function flight(t)
    local s=t-1.93
    return V(-3.52-4*s-1.7*s^3,5.4-1.21*s+.43*math.sin(t*3),.71*math.sin(t*2))
end
local function tail(fx,venom)
    local rng=fx.rng
    local width=venom and 1.81 or 2.12
    local a,b,c=venom and jade or coral,venom and lime or sun,venom and rgb(4,50,32) or plum
    for k=1,4 do
        local l=fx:layer("Wind sheath",function(t,u)
            return C(flight(t))*F.roll(.46+.043*math.sin(t*3))*A(.28*t*(k%2==0 and 1 or -1),0,0),F.ease(u/.68)
        end,k*.032,3.73+.084*k,.18,.54)
        for i=1,(fx.lite and 6 or 13) do
            local r=rng:NextNumber(.61,width)
            local p=A(i*1.36+k,0,0)*Y*r
            local size=rng:NextNumber(6.38,17.4)
            local q=X*size+V(0,math.cos(i)*1.56,math.sin(i)*1.44)
            local da=X*(size*.38)+p
            local db=X*2.13-p*1.84
            local col=i%3==0 and b or k%2==1 and a or c
            l:stroke(p,q,rng:NextNumber(.18,.69),0,col,venom and .54 or .68,.72,da,db)
            l:stroke(p,q,.071,.009,col,1.89,.93,da,db)
            if i%2==0 then
                local tip=p+X*rng:NextNumber(3.3,12.17)
                l:stroke(tip,tip+X*rng:NextNumber(.47,1.64),.115,0,b,1.82)
            end
        end
    end
    for j=1,4 do
        local sparkle=fx:layer("Slipstream",function(t,u)
            return C(flight(t))*F.roll(.46)*C(u*1.79,0,0),F.ease(u/.53)
        end,j*.41,3.31+j*.22,.24,.79)
        for i=1,5 do
            local v=V(rng:NextNumber(-1.31,11.46),rng:NextNumber(-3.54,3.51),rng:NextNumber(-1.51,1.51))
            sparkle:star(C(v),rng:NextNumber(.089,.31),i==3 and white or b,2.26)
        end
    end
end
local function wraith(fx)
    tail(fx,true)
    local function skull(t)
        return C(flight(t))*F.rot(-.41+.13*math.cos(t*4))*F.roll(-.17+.094*math.sin(t*5)),.98+.052*math.cos(t*3.5)
    end
    local function bone(name,offset,size,col,shape)
        return F.solid(fx,name,function(t)
            local cf,s=skull(t)
            return cf*C(offset.Position*s)*offset.Rotation,s
        end,.08,3.84,size,col,Enum.Material.Neon,shape,.22,.41)
    end
    local dark=rgb(9,28,16)
    local skullcap=bone("Cranium",C(0,.5,0),V(3.69,3.69,3.69),dark,Enum.PartType.Ball)
    skullcap:arc(C(0,0,.27),1.86,-.49,3.8,.14,.058,lime,1.59)
    skullcap:light(jade,2.2,9)
    bone("Palate",C(0,-.61,.86),V(2.31,.92,1.21),dark)
    bone("Mandible",C(0,-1.85,1.02)*A(.3,0,0),V(2.21,.42,1.26),dark)
    for _,s in {-1,1} do
        local eye=bone("Socket",C(.77*s,.38,1.53),V(1.39,1.39,1.39),black,Enum.PartType.Ball)
        eye:arc(A(0,.37*s,0),.69,.12,2.87,.072,.026,jade,1.3)
        local iris=bone("Venom",C(.76*s,.36,2.15)*F.roll(.27*s),V(.59,.37,.25),lime)
        iris:star(C(0,0,.16),.41,white,1.97,1.23)
        bone("Brow",C(.85*s,.97,1.88)*F.roll(.36*s),V(1.72,.22,.43),dark)
        eye:stroke(V(-s*.46,.16,.46),V(s*.51,.33,.52),.054,0,jade,1.2)
        local cheek=bone("Cheek",C(1.28*s,-.55,1.21)*F.roll(.38*s),V(.65,.49,.85),dark)
        cheek:stroke(s*X*.29,s*X*.04-Y*.86,.13,0,lime,1.5)
        skullcap:stroke(V(.19*s,-.81,1.46),V(.22*s,-1.19,1.52),.07,.29,black,0)
        for i=1,3 do
            local x=s*(i-.5)*.33
            bone("Fang",C(x,-1.14,1.52),V(.194,i==3 and .61 or .26,.21),rgb(48,104,28))
            bone("Fang",C(x,-1.57,1.57),V(.19,.18,.21),rgb(28,85,12))
        end
        for i=1,4 do
            local p=V(1.42*s,1-i*.51,-.42)
            local q=V(3.37*s,2.44-i*.54,-4.2)
            skullcap:stroke(p,q,.44,0,jade,1.13,.92,X*s*1.97,-Z*2)
            skullcap:stroke(p,q,.088,0,lime,2,.95,X*s*1.97,-Z*2)
        end
    end
end
local function eclipse(fx)
    tail(fx,false)
    local function comet(t)
        return C(flight(t))*F.roll(.49)*A(.12,.18,0)
    end
    for i=0,5 do
        local r=({2.08,.93,.62,.4,.28,.18})[i+1]
        local l=fx:layer("Dark satellite",function(t,u)
            local p=i==0 and O or V(1.1+1.48*i,math.sin(t*3+i*2.71)*1.12,2.11+.27*math.cos(i+t))
            return comet(t)*C(p)*F.roll(t*(2+i*.31)),F.ease(u/.45)
        end,.047*i,3.81+.082*i,.18,.44)
        l:ball(2*r,black)
        l:ring(C(0,0,.16),r*1.04,r*.056+.022,plum,2.18)
        l:arc(C(0,0,.28),r*1.08,-1.26,3.64,.14,0,sun,1.97)
        if i==0 then l:light(coral,3.2,11) end
    end
    for i=1,4 do
        local rail=fx:layer("Singularity rails",function(t,u)
            return comet(t)*A(.46*math.sin(t*3+i),0,0),F.ease(u/.73)
        end,.09*i,4.1,.18,.48)
        local col=i%2==0 and plum or sun
        for _,s in {-1,1} do
            local p=V(0,s*(2.27+.14*i),.17)
            local q=V(16.3,s*1.74,0)
            rail:stroke(p,q,.094,0,col,2.3,.94,X*7,X*5-Y*s)
            rail:stroke(q,V(17.47,0,0),.073,.02,col,1.6,.87,X*1,-Y*s*1.4)
        end
        rail:star(C(.71*i,i%2==0 and 2.86 or -2.65,.46),.41,white,2.12)
    end
end
return {
    [10]={title="Live Wire",build=current,peak=1.84,accent=cyan,focus=5.38,height=15.67,tilt=.12,bloom=.28},
    [11]={title="Venom Skull",build=wraith,peak=1.93,accent=lime,focus=7.71,height=17.54,tilt=.08,bloom=.23},
    [15]={title="Black Sun",build=eclipse,peak=1.98,accent=sun,focus=7.78,height=18.51,tilt=.1,bloom=.23}
}
