local M=require(script.Parent.Motion)
local Actor=require(script.Parent.Actor)
local trail=require(script.Parent.Streak)
local V,C,A=Vector3.new,CFrame.new,CFrame.Angles
local function sample(f)
    local t=f-math.clamp(f-42,0,2)
    local function k(keys) return M.keys(t,keys) end
    local up=math.clamp((t-23)/39,0,1)
    local travel=M.beat(t,24,62)
    local flight=4*2.32*up*(1-up)
    local s=M.stance(t,3.2-1.58*travel)
    s.h=k({{0,2.14},{16,1.62},{23,2.18},{48,2.08},{62,1.95},{67,1.62},{83,1.98},{101,2.11}})
    s.lean=k({{0,-4},{15,-24},{24,13},{32,7},{43,0},{53,6},{62,-14},{67,-34},{87,5}})
    s.nod=k({{0,14},{21,27},{39,-18},{57,-12},{69,5},{89,-6}})
    s.spin=k({{20,0},{34,40},{42,84},{49,93},{62,0}})
    s.twist=12-30*M.beat(t,22,44)+25*M.beat(t,52,79)
    s.wind=math.sin(t*.15)*.32
    -- The left knee leads. The right leg passes it and whips over the shoulders.
    s.L=k({{0,V(-.60,0,-.46)},{14,V(-.60,0,-.46)},{24,V(1.38,1.35,-.59)},
        {33,V(1.95,1.70,-.52)},{42,V(-.44,.27,-.60)},{50,V(-.62,.65,-.52)},{62,V(-.72,0,-.48)}})
    s.R=k({{0,V(.65,0,.49)},{22,V(.65,0,.49)},{32,V(-.67,.29,.52)},
        {37,V(1.12,.82,.54)},{42,V(2.26,1.84,.52)},{47,V(1.24,2.86,.68)},
        {54,V(.84,1.53,.56)},{62,V(.76,0,.5)}})
    s.RToe=k({{23,0},{32,-38},{42,49},{46,72},{61,0}})
    s.LToe=k({{15,0},{32,28},{45,-33},{61,0}})
    s.RH=k({{0,V(.65,-1.48,.24)},{17,V(1.26,-.56,.33)},{28,V(-.88,.54,.82)},
        {43,V(-.68,-1.45,.63)},{57,V(-.49,-1.48,.39)},{68,V(1.26,-.59,.38)},{92,V(.1,-1.61,.24)}})
    s.LH=k({{0,V(.85,-1.1,-.29)},{18,V(-1.31,-.68,-.34)},{31,V(1.02,.6,-.69)},
        {42,V(1.01,-.87,-.83)},{56,V(-.55,-1.48,-.42)},{67,V(1.39,-.56,-.33)},{91,V(.46,-1.54,-.19)}})
    s.h+=flight
    s.R+=V(0,flight,0) s.L+=V(0,flight,0)
    local follow=M.beat(f,46,65)
    return {s},V(s.x+1.55-7.28*follow,3.17+.52*flight,.15),10.8+.6*follow
end
local foot=Actor.solve(sample(42)[1]).RBoot
local hit=foot*V(1.255,-.045,0)
local net=V(-10.8,3.94,-1)
local function ball(f)
    if f<42 then
        local t=(42-f)/42
        return hit+V(t*8.3,t*8.5-t*t*10.4,t*2)
    end
    if f<=44 then return hit end
    if f<=59 then
        local u=(f-44)/15
        return hit:Lerp(net,u)+V(0,2.86*u*(1-u),0)
    end
    local v=math.min((f-59)/16,1)
    local b=math.clamp((f-75)/15,0,1)
    return net+V(1.42*v+1.5*b,-3.34*v*v+2.68*b*(1-b),.9*v)
end
local function setup(world,part)
    for i=-11,11 do
        part(world,C(2*i,.003,0),V(1.997,.012,10.6),i%2==0 and "127768" or "157f70")
    end
    for _,z in {-4,4} do
        part(world,C(-10,3.1,z),V(.19,6.2,.19),"dfffff",true)
        part(world,C(-6,.018,z),V(8,.02,.09),"edfff4")
    end
    part(world,C(-2,.018,0),V(.10,.02,8),"edfff4")
    part(world,C(-10,6.2,0),V(.2,.2,8.20),"dfffff",true)
    for j=0,12 do
        local y=j*.5
        part(world,C(-11.4,y,0),V(.032,.032,8),"95cdce").Transparency=.43
        for _,z in {-4,4} do
            part(world,C(-10.70,y,z),V(1.4,.033,.033),"95cdce").Transparency=.43
        end
    end
    for j=-8,8 do
        part(world,C(-11.4,3,j*.5),V(.03,6,.03),"95cdce").Transparency=.45
    end
    local body=part(world,C(),V(1.20,1.20,1.20),"eaffff",false,Enum.PartType.Ball)
    body.Name="MatchBall"
    local patches={}
    for j=0,5 do
        local cf=(j<4 and A(0,j*math.pi/2,0) or A(0,0,j==4 and 1.57 or -1.57))*C(.572,0,0)
        table.insert(patches,{part(world,C(),V(.072,.42,.42),"172147",false,Enum.PartType.Cylinder),cf})
    end
    local tail=trail(world,part,44,59,5,.51,"3cf9ff",ball)
    local swing=trail(world,part,36,42,6,.23,"afff49",function(t)
        return Actor.solve(sample(t)[1]).RBoot*V(.61,0,0)
    end)
    local shadow=part(world,C(),V(.02,1.17,1.17),"073448",false,Enum.PartType.Cylinder)
    return function(f)
        local x=ball(f)
        local rot=f*.115+math.clamp(f-44,0,15)*.33
        body.CFrame=C(x)*A(.28,rot*.74,rot)
        for _,b in patches do b[1].CFrame=body.CFrame*b[2] end
        shadow.CFrame=C(x.X,.025,x.Z)*A(0,0,math.pi/2)
        shadow.Transparency=math.clamp(x.Y*.09,.18,.93)
        tail(f) swing(f)
    end
end
return {name="OVERHEAD",caption="Track  /  Scissor  /  Strike",length=105,poses={16,23,33,42,49,59,69,84},
    setup=setup,sample=sample,angle=.29,width=17,hit=42,color="aeff4c",ball=ball,impact=function() return hit end}
