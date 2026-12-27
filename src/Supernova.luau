local Ink=require(script.Parent.Ink)
local V,C,A=Vector3.new,CFrame.new,CFrame.Angles
local X,Y,Z=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis
local O, I=Vector3.zero,CFrame.identity
local pi,tau,sin,cos=math.pi,2*math.pi,math.sin,math.cos
local floor=A(-pi/2,0,0)
local rgb=Color3.fromRGB
local white,lemon,gold,amber=rgb(255,250,230),rgb(255,218,102),rgb(255,148,18),rgb(255,62,4)
local pink,violet,iris=rgb(255,128,246),rgb(172,49,255),rgb(77,15,199)
local ice,cyan,blue=rgb(180,247,255),rgb(22,166,255),rgb(32,44,255)
local rose,red,black=rgb(255,110,125),rgb(255,9,27),rgb(4,1,9)
local smooth=Ink.smooth
local function polar(a) return V(cos(a),sin(a),0) end
local function ease(u) return 1-(1-math.clamp(u,0,1))^3 end
local function still(cf) return function() return cf end end
local function roll(a) return A(0,0,a) end
local function spin(a) return A(0,a,0) end

-- Broken arcs and one expanding contact wave in the local ground plane.
local function wake(fx,r,col,hot,start)
    local rng=fx.rng
    for j=1,(fx.lite and 1 or 2) do
        local l=fx:layer("Slipstream",function(t,u)
            return C(0,.09+.065*j,0)*spin((j==1 and 1 or -1)*t*(1.1+.46*j)),.12+.88*ease(u/.57)
        end,start+j*.06,3.51,.1,.68)
        for i=1,(fx.lite and 5 or 10) do
            local a=rng:NextNumber(0,tau)
            local rad=r*rng:NextNumber(.66,1.07)
            local width=rng:NextNumber(.024,.15)
            l:arc(floor,rad,a,rng:NextNumber(.24,2.35),0,width,i%3==0 and hot or col,1.8,.9,0,-.18)
        end
    end
    local wave=fx:layer("Wavefront",function(_,u)
        return C(0,.11,0),.06+ease(u/.88)*1.38
    end,start,start+.88,.04,.66)
    wave:ring(floor,r,.065,hot,2.1)
    wave:ring(floor,r*.975,.18,col,1.45,.46)
end

-- Seeded streaks use a short, fast opening, then coast in little clusters.
local function spray(fx,origin,col,hot,r,h,count,start,flat)
    local rng=fx.rng
    for i=1,4 do
        local l=fx:layer("Cinders",function(t,u)
            local f=(u*.69)%1
            return C(origin)*spin(.19*t),.14+.54*ease(f*3)+f*.43,smooth(f*9)*smooth((1-f)*4)
        end,start+(i-1)*.17,3.74,.03,.46)
        for j=1,(fx.lite and math.ceil(count*.34) or count) do
            local a=rng:NextNumber(0,tau)
            local rad=r*rng:NextNumber(.18,1.15)
            local v=V(cos(a)*rad,rng:NextNumber(flat and -.04 or -.33,h),sin(a)*rad)
            local length=rng:NextNumber(.09,.82)
            local width=rng:NextNumber(.025,.092)
            local d=(v.Unit+Y*(flat and .1 or .65)).Unit*length
            l:stroke(v-d,v,0,width,j%3==0 and hot or col,2.8)
            l:stroke(v,v+d*.27,width,0,hot,2.9)
        end
    end
end

local function sun(fx)
    local R=4.35
    local function mount(t,u)
        return C(0,5.15+.23*sin(t*3.1),0)*roll(.26),.035+.965*ease(u/.79)
    end
    local ball=fx:layer("Photosphere",mount,.13,3.28,.08,.36)
    ball:ball(2*R,rgb(194,71,11))
    ball:light(gold,5,23)
    ball:halo(O,18,amber,.4)
    local rng=fx.rng
    for j=1,6,(fx.lite and 2 or 1) do
        local shell=fx:layer("Plasma",function(t,u)
            local cf,s=mount(t,u)
            return cf*spin(-t*(.74+j*.43))*roll(.075*sin(j)),s
        end,.13,3.35,.17,.42)
        for i=1,(fx.lite and 14 or 33) do
            local lat=math.asin(rng:NextNumber(-.99,.99))
            local radius=R+.08+j*.045
            local r,y=cos(lat)*radius,sin(lat)*radius
            local cf=C(0,y,0)*floor
            local a=rng:NextNumber(0,tau)
            local len=rng:NextNumber(.25,1.66)
            local tint=({gold,amber,lemon,gold,white,lemon})[j]
            local w=rng:NextNumber(.048,.315)*(j<5 and 1.19 or .34)
            shell:arc(cf,r,a,len,0,w,tint,j<5 and 1.12 or 2.1,1,.1)
            local tip=a+len
            local v=cf*(polar(tip)*r+Z*.1)
            local kink=math.min(w/r,.079)
            local v2=cf*(polar(tip-kink)*(r+.036)+Z*(.1-w*.76))
            shell:stroke(v,v2,.54*w,.13*w,tint,1.45)
            shell:arc(cf*C(0,0,.1-w*.76),r+.036,tip-kink,len*.43,.56*w,0,tint,1.42,.96,.075)
        end
    end
    local limb=fx:layer("Broken limb",function(t,u)
        local cf,s=mount(t,u)
        return cf*roll(t*.82),s
    end,.13,3.43,.32,.6)
    for j=1,23 do
        local a=tau*j/23
        limb:arc(I,R+.49,a,.23,.038,0,white,2.9,1,.15,.12)
        if j%5==0 then limb:star(C(polar(a)*(R+.5))*roll(a),.42,white,3) end
    end
    wake(fx,8.3,gold,lemon,.22)
    spray(fx,V(0,.6,0),gold,lemon,7,6,9,.3,true)
end

local function seal(l,r,base,hot,ornate)
    l:ring(I,r,.055,hot,2.25)
    l:ring(I,r*.967,.028,base,2)
    l:ring(I,r*.77,.038,hot,2)
    l:ring(I,r*.735,.023,base,2)
    l:ring(I,r*.44,.044,base,1.8)
    local n=l.lite and 6 or (ornate and 12 or 8)
    for j=1,n do
        local f=roll(tau*j/n)
        local function pt(a,d) return f*(polar(a)*r*d) end
        l:stroke(pt(0,.95),pt(.135,.79),.03,.04,base,2.4)
        l:stroke(pt(0,.95),pt(-.135,.79),.03,.04,base,2.4)
        l:stroke(pt(0,.81),pt(0,.915),.105,.01,hot,2)
        l:stroke(pt(0,.734),pt(tau*(ornate and 4 or 3)/n,.734),.036,.036,base,1.95)
        l:arc(I,r*.88,tau*(j+.31)/n,tau*.38/n,.046,.046,hot,2)
        if ornate and not l.lite then
            l:stroke(pt(.24,.835),pt(.24,.933),.043,.043,hot,2.5)
            l:stroke(pt(.29,.835),pt(.29,.933),.035,.035,hot,2.5)
            l:stroke(pt(.24,.862),pt(.29,.887),.027,.027,hot,2.5)
            l:arc(I,r*1.09,tau*j/n,.45,0,.071,base,1.6)
        end
        if not l.lite and j%2==0 then l:star(C(pt(0,.73))*f,r*.078,hot,2.7) end
    end
end

-- Each link is two cubic sides. The alternating planes give the chain thickness.
local function chain(fx,from,to,base,hot,start)
    local distance=(to-from).Magnitude
    local n=math.max(2,math.round(distance/.61))
    local step=distance/n
    local axis=(to-from).Unit
    local sideways=axis:Cross(Z).Unit
    local cf=CFrame.fromMatrix(from,axis,sideways)
    local l=fx:layer("Tether",function(t,u)
        return cf*A(t*.76,0,0),.01+.99*ease(u/.32)
    end,start,3.15,.04,.32)
    for j=1,n do
        local a=X*(step*(j-.5)-step*.685)
        local b=a+X*step*1.37
        local lateral=A(j%2*pi/2+.23,0,0).UpVector*.345
        for _,sign in {-1,1} do
            local dir=lateral*sign
            if not fx.lite then l:stroke(a,b,.225,.225,black,0,.48,dir,-dir).ZOffset=-.22 end
            l:stroke(a,b,.119,.119,base,2.4,1,dir,-dir).ZOffset=.06
            if not fx.lite then l:stroke(a,b,.045,.045,hot,3.1,.94,dir,-dir).ZOffset=.09 end
        end
    end
    l:halo(O,3.2,base,.76)
end

local function gates(fx)
    local center=V(0,3.45,0)
    local stardust=fx:layer("Distant flares",function(t) return C(0,4,0)*spin(.17*t) end,.43,3.38,.22,.56)
    for j=1,(fx.lite and 4 or 15) do
        local a=j*2.39
        local p=V(cos(a)*8.4,2.4*sin(a*6.5),sin(a)*4)
        stardust:star(C(p)*roll(.27*j),.14+.28*(j%3),j%3==0 and white or pink,2.1)
    end
    local core=fx:layer("Prism",function(t,u)
        return C(center)*spin(t*1.8),.08+.92*ease(u/.42)
    end,.4,3.39,.14,.4)
    for i=1,6 do
        local cf=spin(i*tau/6)
        local p=cf*X*1.06
        for _,sign in {-1,1} do
            core:stroke(p,Y*(sign*1.84),1.25,0,black,0)
            core:stroke(p*1.09,Y*(sign*2),.13,.025,i%2==0 and pink or violet,2.4)
        end
    end
    core:halo(O,7,violet,.72)
    core:light(violet,3.4,18)
    local belt=fx:layer("Equator",function(t) return C(center)*roll(.24)*A(.22,0,0)*spin(t*2.6) end,.56,3.38,.17,.37)
    belt:ring(floor,1.51,.078,white,2.9)
    belt:arc(floor,1.88,0,4.76,.3,0,pink,2.3,.91,.3)
    belt:star(C(0,0,1.5),.64,white,3.1)
    local ground=fx:layer("Vault",function(t,u)
        return C(0,.1,0)*spin(.51*t)*floor,ease(u/.61)
    end)
    seal(ground,4.42,violet,pink,false)
    ground:light(violet,2,14)
    for j,p in {V(-6.7,6.77,-.5),V(0,9.85,-2),V(6.7,6.77,-.5)} do
        local frame=C(p)*A(-.03,(2-j)*.38,0)
        local start=j*.08
        local irisLayer=fx:layer("Aperture",function(t,u)
            return frame*roll((j==2 and 1 or -1)*t*.69),ease(u/.39)
        end,start,3.36,.19,.52)
        seal(irisLayer,j==2 and 2.58 or 2.14,violet,pink,false)
        irisLayer:halo(O,8.4,violet,.85)
        irisLayer:halo(O,3.9,pink,.87)
        irisLayer:star(I,1.68,white,3.4,.95)
        irisLayer:arc(I,2.59,.4,3.3,0,.11,iris,2.4)
        irisLayer:arc(I,2.48,3.4,2.1,.12,0,pink,2.2)
        chain(fx,p,center,violet,pink,.42+start)
    end
    wake(fx,5.96,violet,pink,.51)
    spray(fx,O,violet,pink,7.9,10,14,.25,true)
end

local function solstice(fx)
    for j,y in {.18,8.2} do
        local top=j==2
        local l=fx:layer("Astrolabe",function(t,u)
            return C(0,y,0)*spin(t*(top and -.41 or .32))*floor,ease(u/.62)
        end,top and .19 or 0,3.47,.28,.48)
        seal(l,5.4,gold,lemon,true)
        l:halo(O,7,gold,.8)
        l:light(gold,4.8,17)
        local sunburst=fx:layer("Sunburst",function(t)
            return C(0,top and y-.03 or y+.12,0)*roll(.06*sin(6*t))
        end,.52,3.33,.14,.37)
        sunburst:star(I,1.42,white,3,1.53)
        sunburst:halo(O,4.8,lemon,.82)
        local zodiac=fx:layer("Orbit",function(t) return C(0,y+.02,0)*spin(t*(top and 1 or -1)) end,.36,3.5,.23,.57)
        for i=1,6,(fx.lite and 2 or 1) do
            zodiac:arc(floor,6.14,i*pi/3,.56,.075,0,gold,2.4)
            zodiac:star(spin(i*pi/3)*C(6.1,0,0),.38,white,3)
        end
        spray(fx,V(0,y,0),gold,lemon,7,top and 1.8 or 4,14,.29,true)
    end
    chain(fx,Y*.23,Y*8.2,gold,white,.55)
    for j=1,3 do
        local l=fx:layer("Spiral",function(t)
            return spin(t*2+j*tau/3)*floor
        end,.58,3.22,.24,.55)
        l:arc(I,.48,0,tau*1.28,0,.082,gold,2,.86,8,1.42)
    end
    wake(fx,7,gold,lemon,.54)
end


-- A forked bolt is anchored to both ends even if the noise seed changes.
local function bolt(l,rng,a,b,w,col,hot,jitter,steps)
    local delta=b-a
    local p=a
    for i=1,steps do
        local f=i/steps
        local j=sin(f*pi)*jitter
        local q=a+delta*f+V(rng:NextNumber(-1,1),rng:NextNumber(-.3,.3),rng:NextNumber(-1,1))*j
        local thickness=w*(1.1-.55*f)
        l:stroke(p,q,thickness*2.4,thickness*1.9,col,2,.57)
        l:stroke(p,q,thickness*.83,thickness*.7,hot,3)
        if i%4==2 and i<steps-1 then
            local tip=q+delta*.11+V(rng:NextNumber(-1.3,1.3),.09,rng:NextNumber(-.9,.9))
            l:stroke(q,tip,thickness*.5,.03,hot,2.8)
            l:stroke(tip,tip+delta*.16+X*.59,.03,0,col,2.8)
        end
        p=q
    end
end

local function vortex(fx,fire)
    local color=fire and gold or rgb(36,102,255)
    local hot=fire and lemon or ice
    local edge=fire and amber or blue
    local rng=fx.rng
    local h=fire and 8.6 or 11.5
    local base=fx:layer("Cradle",function(t,u)
        return C(0,.47,0)*spin(-t),.07+.93*ease(u/.51)
    end,0,3.27,.14,.59)
    base:halo(O,9,color,.94)
    base:light(color,5.6,17)
    base:burst(fire and "fire_main" or "smoke_main",color,14,3.4,8,1.46,.75,.29,65,1)
    base:star(I,1.64,white,3,2.1)
    base:star(A(0,pi/2,0),1.33,white,2.3,2.2)
    wake(fx,7,color,hot,.21)
    spray(fx,Y*.65,color,hot,7.9,h,23,.27,true)
    for i=1,7,(fx.lite and 2 or 1) do
        local speed=(.74+.21*i)*(fire and 2.21 or 1.89)
        local layer=fx:layer("Shear",function(t,u)
            return spin(t*speed+i*2.4)*floor,.08+.92*ease(u/.58)
        end,.08+i*.033,3.44-i*.034,.21,.61)
        local r=fire and rng:NextNumber(2,4.3) or rng:NextNumber(.82,1.9)
        local rise=fire and rng:NextNumber(1.8,5.52) or rng:NextNumber(7.2,11.4)
        local span=fire and 3.88 or 7.23
        local delta=fire and .8 or 4.32
        local width=fire and .94 or .85
        layer:arc(I,r,0,span,width,0,i%2==0 and color or edge,1.58,fire and .96 or .54,rise,delta)
        layer:arc(C(0,0,.24),r+.12,.032,span*1.09,.14,0,hot,2.15,.96,rise*1.09,delta*1.1)
        layer:arc(C(0,0,.49),r+.2,.32,span*.92,0,.083,color,2.5,.9,rise*.92,delta*.97)
        for k=1,(fx.lite and 1 or 6) do
            local f=rng:NextNumber(.02,.85)
            local a=f*span
            local sub=C(0,0,rise*f+rng:NextNumber(-.6,.8))
            local len=rng:NextNumber(.31,1.62)
            layer:arc(sub,r+f*delta+.26,a,len,0,rng:NextNumber(.017,.125),k%2==0 and hot or color,2.1,1,len*rise/span,delta*len/span)
        end
    end
    if fire then
        for j=1,13,(fx.lite and 2 or 1) do
            local a=j*tau/13
            local rad=rng:NextNumber(1.45,3.9)
            local top=rng:NextNumber(4.2,9.5)
            local l=fx:layer("Flame tongue",function(t,u)
                return spin(a+t*1.33+.1*cos(t*5+j)),(.95+.08*cos(j*5+t*6))*ease(u/.55)
            end,.15+j*.015,3.28,.18,.47)
            local p,q,bend=V(rad,.32,0),V(rad+.3,top*.65,1.5),V(rad+1.26,top,2.45)
            local s=V(-.8,1.9,-2.1)
            local e=V(-.91,1.36,1.9)
            l:stroke(p,q,1.53,.56,amber,1.07,.88,s,e)
            l:stroke(q,bend,.56,0,gold,1.7,1,e*.49,V(.36,1.82,-.24))
            l:stroke(p+X*.11,q+X*.14,.52,.1,lemon,1.74,.94,s,e)
            l:stroke(q+X*.14,bend,.12,0,lemon,2.9,1,e*.49,V(.36,1.82,-.24))
            l:stroke(q-X*.36,q+V(.67,1.95,-.42),.27,0,gold,2.4,.9,Y,Y*.4)
        end
    else
        for j=1,3 do
            local l=fx:layer("Thunderhead",function(t,u)
                return C(0,h-.69*j,0)*roll(.17-.058*j)*spin(-t*(1+j*.6)),ease(u/.45)
            end,.39,3.25,.15,.57)
            l:arc(floor,4.74+j*.74,j,4.2,.28,0,color,1.7,.89,1,-.35)
            l:arc(floor,4.74+j*.74,j,-.84,.28,0,color,1.7,.89,-.2,.06)
            l:arc(floor,4.86+j*.74,j-.27,3.15,.13,0,hot,2.45,.97,1.16,-.26)
            l:star(C(0,0,4.74+j*.74),.73,white,3.6)
        end
        for j=1,5,(fx.lite and 2 or 1) do
            local l=fx:layer("Lightning",function(t)
                return spin(j*2.31+t*.47),1,.79+.2*cos(13*t+j*7)
            end,.37+.066*j,3.05,.053,.32)
            local far=j>3
            bolt(l,rng,V(.27,0,0),V(far and 4.1 or 1.5,h-.6,0),far and .11 or .235,blue,ice,far and 1.27 or .92,fx.lite and 9 or 16)
        end
    end
end

local function rupture(fx)
    local rng=fx.rng
    local center=V(0,2.73,0)
    local knot=fx:layer("Fuse",function(t,u)
        return C(center)*roll(-u*3.24),.08+.92*smooth(u/.65)
    end,0,.77,.12,.09)
    knot:star(I,1.19,red,2.1)
    knot:ring(I,1.24,.057,red,1.8)
    knot:light(red,2.6,13)
    local flash=fx:layer("Contact",function(t,u)
        return C(center)*roll(.06*sin(t*4)),(.74+.38*math.exp(-4*u))*(.98+.025*sin(t*12))
    end,.69,2.71,.02,.91)
    flash:star(C(0,0,1.05),3.05,rose,2.2,.81)
    flash:star(C(0,0,1.11),2.56,white,3,.86)
    flash:star(C(0,0,.6)*roll(.78),.86,white,3,1)
    flash:halo(O,11,red,.99)
    flash:halo(Z*.27,4.7,rose,.94)
    flash:light(red,5,20)
    for _,item in flash.beams do item[1].ZOffset=1.41 end
    flash:burst("smoke_main",red,16,3.27,3,1.59,.97,.42,180,.5)
    flash.particles[1][1].ZOffset=1.16
    flash:burst("fire_sparks_main",red,42,1.42,23,1.18,.91,.92,170,-9)
    local smoke=fx:layer("Ink",still(C(center-Z*.9)),.77,3.58,.13,.7)
    smoke:burst("smoke_main",rgb(28,0,7),68,6.3,11,2.48,0,.97,180,.38)
    smoke:burst("smoke_main",rgb(141,0,8),24,3.36,15,1.97,.34,.64,154,.56)
    for j=1,4 do
        local l=fx:layer("Scars",function(t,u)
            return C(center)*roll((j%2==0 and .085 or -.11)*t),
                (.12+.78*ease(u/.34)+.14*u)
        end,.655+.017*j,3.11+.11*j,.04,1.31)
        for i=1,(fx.lite and 14 or 34) do
            local a=rng:NextNumber(0,tau)
            local dir=V(cos(a),sin(a)*.78,rng:NextNumber(-.96,.38))
            local r=rng:NextNumber(3.42,9.38)
            local d=dir*r
            local tangent=d*.28+V(rng:NextNumber(-1.67,1.67),rng:NextNumber(-1.45,1.45),0)
            local w=rng:NextNumber(.07,.73)
            local p=V(0,0,-.9)+dir*.6
            local q=p+d
            l:stroke(p,q,w,0,black,0,.48,tangent,d*.25).ZOffset=-.21
            if i%4==0 then
                l:stroke(p+Z*.25,q,w*.12,0,red,1.24,.67,tangent,d*.25)
                l:stroke(q,q+dir*.51,.076,0,red,2.25,.97)
            end
        end
    end
    local spike=fx:layer("Spire",function(_,u)
        return C(center-Z),ease(u/.2)
    end,.72,2.86,.02,1.15)
    spike:stroke(O,Y*7.3,1.36,0,black,0,.85)
    spike:stroke(O,Y*7,.92,0,rgb(128,0,2),1.35)
    spike:stroke(O,Y*6,.18,0,red,2.7)
    for j=1,28,(fx.lite and 2 or 1) do
        local v=spin(j*.87)*V(rng:NextNumber(4,11),0,0)
        spike:stroke(Y*-1.56,v-Y*1.61,.49,0,black,0,.86)
        spike:stroke(Y*-1.43,v-Y*1.58,.055,0,red,1.44,.7)
    end
    spray(fx,center,red,rose,9.6,4,26,.68,false)
    local wave=fx:layer("Fault",function(_,u) return C(0,.09,0),ease(u/.59) end,.69,1.63,0,.77)
    wave:ring(floor,8.33,.052,red,2.14)
end


local function crosscut(fx)
    local center=Y*3.63
    local windup=fx:layer("Windup",function(t,u)
        return C(center)*roll(-t*3),.1+.9*math.sin(pi*.9*u/.8)
    end,0,.8,.1,.12)
    windup:arc(I,2.8,0,3.84,.11,0,red,1.65)
    windup:arc(I,2.53,pi,3.99,.13,0,rose,1.94)
    windup:star(I,.94,red,2)
    windup:light(red,2.2,11)
    for j=1,2 do
        local sign=j==1 and 1 or -1
        local start=.71+.128*(j-1)
        local function blade(t,u)
            return C(center)*roll(sign*(.48-.138*u))*A(.21*sign,-.18*sign,0)*spin(sign*(.48-u*.74))
        end
        local l=fx:layer("Edge",blade,start,2.19+.26*j,0,1.12)
        local radius=9.6
        local arc=C(0,0,-radius)*floor
        for _,side in {-1,1} do
            local span=side*1.13
            l:arc(arc,radius,-pi/2,span,1.31,0,black,0,.74)
            l.beams[#l.beams][1].ZOffset=-1.18
            l:arc(arc,radius+.26,-pi/2,span*1.09,.73,0,red,2.7)
            l:arc(arc,radius+.34,-pi/2,span,.31,0,rose,2.4)
            l:arc(arc,radius+.38,-pi/2,span*.95,.143,0,white,2.3)
            l:arc(arc*C(0,0,.56),radius+.08,-pi/2,span*1.16,.053,0,red,2.3)
            l:arc(arc*C(0,0,-.87),radius-.67,-pi/2,span*.78,.061,0,rose,2.2)
        end
        local tail=fx:layer("Follow through",function(t,u)
            return C(center)*roll(sign*(.44-.24*u))*A(.28*sign,0,0)*spin(sign*(2.36-u*1.85))
        end,start+.02,2.74,.05,.95)
        tail:arc(floor,5.4,.1,3.85,.63,0,red,2.71,1,1.33,.85)
        tail:arc(floor,5.54,.12,3.29,.16,0,white,2.54,.97,1.11,.77)
        tail:arc(floor,5.97,.16,4.39,.041,0,rose,2.87,.93,1.28,1.2)
        tail:arc(floor,5.4,.1,-.54,.63,0,red,2.71,1,-.18,-.1)
        tail:arc(floor,5.54,.12,-.55,.16,0,white,2.54,.97,-.18,-.12)
        tail:star(C(5.46,0,-.54),1.04,white,3.6)
    end
    local flash=fx:layer("Flash",still(C(center+Z)),.838,.888,0,0)
    flash:star(I,3.4,white,3.65,1.1)
    flash:halo(O,10,white,.9)
    local split=fx:layer("Afterglow",function(_,u)
        return C(center+Z*.6)*roll(.09),1-.31*u
    end,.84,2.69,.01,.99)
    split:star(I,1.27,rose,2.6,1.2)
    split:light(red,6.5,19)
    split:halo(O,10,red,.93)
    split:burst("fire_sparks_main",red,58,.85,17,1.83,.94,.86,170,-9)
    split:arc(I,4.47,.28,2.45,.059,0,rose,2.28)
    split:arc(I,4.58,3.05,2.77,0,.048,red,2.39)
    spray(fx,center,red,rose,9,4.7,18,.78,false)
    wake(fx,6.62,red,rose,.75)
end

-- The reference sheet's small cosmic projectile becomes a travelling singularity.
local function comet(fx)
    local rng=fx.rng
    local function path(t)
        local f=math.clamp((t-.28)/2.58,0,1)
        return C(-8+11.6*ease(f)+f*3.5,6.33-3.66*f,.46+f*3)*roll(-.29)*A(0,-.23,0)
    end
    local function flight(t,u)
        return path(t),.04+.96*ease(u/.48)
    end
    local core=fx:layer("Occultation",flight,.08,3.13,.08,.29)
    core:ball(4.86,black,1,Enum.Material.SmoothPlastic)
    core:light(cyan,4,17)
    local disk=fx:layer("Accretion",function(t,u)
        return path(t)*roll(t*1.78),.07+.93*ease(u/.46)
    end,.09,3.21,.21,.45)
    disk:ring(I,2.56,.21,cyan,2.74)
    disk:ring(I,2.48,.067,white,2.72)
    disk:halo(O,12,blue,.77)
    for j=1,13,(fx.lite and 2 or 1) do
        local a=j*2.399
        local cf=A(.39*sin(a),.37*cos(a),a)
        disk:arc(cf,2.53+j*.036,0,2.26,.21,0,j%2==0 and violet or cyan,2.2,1,.28,.51)
        if j%3==1 then disk:star(C(polar(a)*2.66),j%2==0 and .47 or 1.03,ice,3) end
    end
    for j=1,3 do
        local l=fx:layer("Wake",function(t,u)
            return path(t)*A(t*(1.66+.45*j),0,0),ease(u/.72)
        end,.12+.05*j,3.05,.23,.66)
        for i=1,(fx.lite and 7 or 14) do
            local a=rng:NextNumber(0,tau)
            local radial=V(0,cos(a),sin(a))*rng:NextNumber(1.8,2.64)
            local head=radial*.19-X*1.25
            local last=V(-rng:NextNumber(6.3,16),.3,.1)+radial*.51
            local s=-X*2.25+radial*1.15
            local e=-X*2.9+radial*.52
            l:stroke(head,last,rng:NextNumber(.059,.37),0,({cyan,iris,blue})[j],1.49,.72,s,e).ZOffset=-.63
            if i%4==0 then l:stroke(head*1.08,last,.046,0,ice,2.4,.76,s,e).ZOffset=-.64 end
        end
        bolt(l,rng,V(-1.96,.8,.67),V(-10,1.14,1.7),.102,violet,ice,1.22,11)
    end
    local flare=fx:layer("Exit",function(_,u)
        return path(3)*roll(.5),ease(u/.39)
    end,2.84,3.72,.07,.56)
    flare:star(I,4.2,white,2.55,1.1)
    flare:ring(I,4.35,.064,cyan,2.8)
    flare:burst("sparkles_main",cyan,52,1.12,18,.79,.9,.85,176,1)
end

local Library={}
Library.shots={
    {name="Solar Tide", build=sun, color=gold, focus=3.76, height=17.75, tilt=.21, peak=1.65, bloom=.37},
    {name="Nightfall", build=gates, color=violet, focus=4.83, height=18.9, tilt=.25, peak=1.36},
    {name="Solstice", build=solstice, color=gold, focus=3.88, height=18.8, tilt=.33, peak=1.53},
    {name="Stormbreak", build=function(fx) vortex(fx,false) end, color=cyan, focus=4.95, height=19.5, tilt=.2, peak=1.75, bloom=.46},
    {name="Fault Star", build=rupture, color=red, focus=3.45, height=15.72, tilt=.26, peak=1.16},
    {name="Cinder Crown", build=function(fx) vortex(fx,true) end, color=gold, focus=3.61, height=16.5, tilt=.31, peak=1.18, bloom=.32},
    {name="Crosscut", build=crosscut, color=red, focus=3.14, height=16.5, tilt=.22, peak=1.31},
    {name="Event Horizon", build=comet, color=cyan, focus=4.58, height=15.8, tilt=.19, peak=1.71, bloom=.38},
}
function Library.new(index, origin, parent, seed, lite)
    local shot=assert(Library.shots[index], "Unknown effect index")
    local fx=Ink.new(shot.name,origin or I,parent or workspace,seed,lite)
    shot.build(fx)
    return fx
end

-- For games: one independently cancellable local cast with automatic cleanup.
function Library.play(index,origin,parent,seed,lite)
    assert(game:GetService("RunService"):IsClient(),"Call Supernova.play from a LocalScript")
    local fx=Library.new(index,origin,parent,seed,lite)
    local elapsed=0
    local connection
    local function cancel()
        if connection then connection:Disconnect() connection=nil end
        fx:destroy()
    end
    fx:seek(0)
    connection=game:GetService("RunService").PreRender:Connect(function(dt)
        elapsed+=dt
        if elapsed>=3.77 or fx.dead or not fx.folder.Parent then cancel() else fx:seek(elapsed) end
    end)
    return cancel
end
return Library
