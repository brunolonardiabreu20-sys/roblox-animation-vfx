local M=require(script.Parent.Motion)
local Actor=require(script.Parent.Actor)
local trail=require(script.Parent.Streak)
local V,C,A=Vector3.new,CFrame.new,CFrame.Angles
local sin,pi=math.sin,math.pi
local function clock(f) return f-math.clamp(f-66,0,4) end
local function sample(f)
    local t=clock(f)
    local function k(keys) return M.keys(t,keys) end
    local up=math.clamp((t-27)/62,0,1)
    local fly=4*5.9*up*(1-up)
    local evade=M.beat(t,27,43)
    local strike=M.beat(t,50,66)
    local back=M.beat(t,66,89)
    local s=M.stance(t,-5.3-1.4*evade+5.9*strike-2.05*back)
    local coil=M.beat(t,10,22)-M.beat(t,22,27)
    local tuck=M.beat(t,27,40)-M.beat(t,48,60)
    local compress=M.beat(t,89,95)-M.beat(t,95,116)
    s.h=2.10-.43*coil-.47*compress
    s.twist=k({{0,7},{22,-31},{38,4},{55,-37},{66,23},{78,-10},{93,26},{118,4}})
    s.lean=k({{0,-7},{22,-34},{33,8},{45,12},{56,-16},{66,-26},{76,4},{88,-6},{95,-35},{116,-9}})
    s.nod=k({{0,19},{22,23},{38,-28},{49,-11},{66,3},{85,18},{120,10}})
    s.wind=-strike+.64*back+.42*compress
    s.R=k({{27,s.R},{39,V(1.02,1.44,.6)},{53,V(.42,.98,.49)},
        {66,V(-1.36,.54,.56)},{80,V(.33,.85,.5)},{89,V(.84,0,.55)}})
    s.L=k({{27,s.L},{40,V(-.44,1.44,-.5)},{56,V(.98,1.19,-.5)},
        {68,V(.89,.92,-.55)},{89,V(-.64,0,-.5)}})
    s.RToe=-40*(tuck+strike-back)
    s.LToe=-29*tuck
    s.RH=k({{0,V(.76,.11,.15)},{23,V(-.88,-.97,.30)},{36,V(1.02,1.09,.25)},
        {54,V(-1.18,-.72,.44)},{60,V(-.66,-.47,.35)},{66,V(1.74,.12,-.35)},
        {71,V(1.64,.08,-.29)},{84,V(.44,.72,.28)},{94,V(-1.49,-.57,.4)},{116,V(.39,-1.39,.13)}})
    s.LH=k({{0,V(1.24,.22,-.16)},{22,V(1.16,-.6,-.45)},{33,V(-1.27,.27,-.38)},
        {55,V(1.14,.52,-.19)},{67,V(-1.32,-.65,-.44)},{85,V(1.17,.42,-.19)},{95,V(.99,-1,-.18)},{117,V(.92,-.55,-.11)}})
    s.h+=fly
    s.R+=V(0,fly,0) s.L+=V(0,fly,0)
    local zoom=M.beat(f,44,66)-M.beat(f,71,88)
    local aim=V(.5-3.45*M.beat(t,22,38)+4.9*M.beat(t,45,64)-1.44*back,4.22+fly*.64,0)
    return {s},aim,14-4.18*zoom
end
local function fist(f) return Actor.solve(sample(f)[1]).RHand.Position end
local mark=fist(66)
local function head(f)
    local t=clock(f)
    local p=M.keys(t,{{0,V(5,5.43,0)},{19,V(7.16,6.59,0)},{26,V(7.9,6.93,0)},
        {40,V(-3.38,2.28,0)},{45,V(-3.17,2.33,0)},{59,V(3.02,6.73,0)},
        {66,mark+V(2.99,0,0)},{77,V(8.25,9.3,0)},{93,V(7.15,4.78,0)},{123,V(5,5.43,0)}})
    local pitch=M.keys(t,{{0,11},{24,-9},{37,5},{41,0},{55,19},{66,0},{76,-26},{97,11},{122,7}})
    return C(p)*A(0,0,math.rad(pitch))
end
local function setup(world,part)
    local dark,blue,gold,ice,hot="171331","413998","ffad3c","64fff0","ff3568"
    local face,jaw,spine,eyes={},{},{},{}
    local function add(group,cf,x,y,z,col,glow,shape)
        local p=part(world,C(),V(x,y,z),col,glow,shape)
        table.insert(group,{p,cf})
        return p
    end
    local function place(group,cf)
        for _,b in group do b[1].CFrame=cf*b[2] end
    end
    local function plate(g,x,y,z,b,h,w,rot,col,glow)
        return add(g,C(x,y,z)*A(0,0,rot),b,h,w,col,glow)
    end
    plate(face,0,.36,0,2.9,2.05,2.74,.04,dark)
    plate(face,-1.64,.03,0,2.05,.87,2.10,.03,blue)
    plate(face,-1.87,.48,0,1.61,.23,1.8,.08,gold)
    plate(face,-2.695,0,0,.13,.55,1.9,0,dark)
    plate(face,-2.755,0,0,.07,.34,.47,0,ice,true)
    plate(face,.16,1.38,0,2.5,.34,2.26,.14,blue)
    plate(face,.71,1.68,0,2.8,.22,.56,.27,gold)
    plate(jaw,-1.7,.0,0,3.52,.45,2.3,-.018,blue)
    plate(jaw,-1.73,.23,0,3.18,.09,1.96,0,hot,true)
    plate(jaw,-2.2,-.28,0,2.44,.16,1.83,.01,gold)
    for _,side in {-1,1} do
        local z=side
        plate(face,-.31,.4,z*1.35,2.42,.90,.32,-.15,blue)
        plate(face,-.63,.57,z*1.54,1.65,.58,.15,.12,dark)
        table.insert(eyes,plate(face,-.84,.56,z*1.64,1.10,.23,.08,.22,ice,true))
        plate(face,-.47,.91,z*1.61,2.49,.26,.45,.27,gold)
        plate(face,.76,.16,z*1.38,1.63,.29,.51,.44,gold)
        plate(face,1.14,.65,z*1.55,2.11,.41,.40,.34,blue)
        plate(face,1.46,1.55,z*1.1,3.13,.44,.44,.45,gold)
        plate(face,3.19,2.31,z*1.1,1.73,.19,.22,.24,ice,true)
        plate(face,1.07,-.27,z*1.39,1.79,.22,.37,-.42,blue)
        plate(face,-2.42,.23,z*1.084,.31,.12,.07,0,dark)
        add(face,C(.55,.19,z*1.63)*A(0,1.57,0),.19,.86,.86,dark,false,Enum.PartType.Cylinder)
        add(face,C(.55,.19,z*1.75)*A(0,1.57,0),.08,.56,.56,ice,true,Enum.PartType.Cylinder)
        for i=1,4 do
            local x=-2.49+(i-1)*.47
            local h=i==1 and .66 or .32
            plate(face,x,-.38-h/2,z*.97,.18,h,.19,.08,"fff4d4")
            plate(jaw,x-.51,.4,z*.83,.15,.34,.15,-.08,"fff4d4")
        end
    end
    for i=1,15 do
        local r=1.22-.048*i
        local seg={}
        spine[i]=seg
        plate(seg,0,0,0,1.73,1.85*r,1.91*r,0,dark)
        plate(seg,.1,.05,0,1.31,2*r,2.07*r,0,blue)
        plate(seg,.52,0,0,.14,2.08*r,2.16*r,0,gold)
        plate(seg,.25,1.11*r,0,1.25,.42*r,.36,.38,gold)
        for _,sign in {-1,1} do
            plate(seg,0,.12,r*1.07*sign,.89,.17,.09,.15,ice,true)
        end
    end
    local warning={}
    for j=1,32 do
        warning[j]=part(world,C(-5.3,.043,0)*A(0,j*pi/16,0)*C(0,0,2.69),V(.48,.032,.097),hot,true)
    end
    local plume=trail(world,part,53,66,9,.42,ice,fist)
    local core=part(world,C(),V(1,1,1),ice,true,Enum.PartType.Ball)
    local ring={}
    for i=1,36 do ring[i]=part(world,C(),V(.1,.1,.1),i%2==0 and ice or gold,true) end
    return function(f)
        local t=clock(f)
        local base=head(f)
        local open=M.beat(t,7,25)-M.beat(t,32,39)+.48*(M.beat(t,66,75)-M.beat(t,79,96))
        local pulse=M.beat(t,9,21)-M.beat(t,37,42)
        place(face,base)
        place(jaw,base*C(.84,-.79,0)*A(0,0,open*.77+.025))
        for _,e in eyes do e.Color=Color3.fromHex(ice):Lerp(Color3.fromHex(hot),pulse) end
        for _,p in warning do p.Transparency=1-pulse*(.75+.23*sin(f*.78)) end
        local anchor=base*V(1.21,.14,0)
        for i,seg in spine do
            local lag=t*.128-i*.43
            local pitch=.45*sin(lag)+.11*math.cos(i*.33)
            -- Lift the neck progressively as the bite approaches the deck.
            pitch=math.max(pitch,math.clamp((2.23-anchor.Y)*.63,-.56,.44))
            local cf=A(0,.28*sin(lag*.67),pitch)
            place(seg,C(anchor)*cf*C(.71,0,0))
            anchor+=cf.XVector*1.42
        end
        plume(f)
        local q=math.clamp((f-66)/13,0,1)
        local size=(M.beat(f,43,61)-M.beat(f,68,74))*(1+.12*sin(f))
        core.CFrame=C(fist(f))
        core.Size=V(1,1,1)*math.max(.01,size)
        core.Transparency=1-.66*size
        for i,p in ring do
            local r=.54+4.64*(1-(1-q)^2)
            p.Size=V(.12,.14,r*.163)
            p.CFrame=C(mark)*A(0,.54,0)*A(i*pi/18+q,0,0)*C(0,r,0)
            p.Transparency=(f<66 and 1 or q)
        end
    end
end
return {name="LEVIATHAN",caption="Bait  /  Evade  /  Break",length=130,poses={22,27,40,54,66,71,81,93,119},
    color="66fff0",angle=.34,width=17,hit=66,setup=setup,sample=sample,head=head,impact=function() return mark end}
