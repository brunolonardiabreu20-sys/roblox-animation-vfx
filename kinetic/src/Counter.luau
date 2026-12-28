local M=require(script.Parent.Motion)
local Actor=require(script.Parent.Actor)
local trail=require(script.Parent.Streak)
local V,C,A=Vector3.new,CFrame.new,CFrame.Angles
local function sample(f)
    -- Both fighters pause for three frames. The shutter, particles and camera use wall time.
    local t=f-math.clamp(f-50,0,3)
    local function k(keys) return M.keys(t,keys) end
    local function planted(s,side,fx,back)
        s.R=V(side*(fx-s.x),0,.50)
        s.L=V(side*(back-s.x),0,-.52)
    end
    local guard=M.beat(t,9,20)-M.beat(t,24,36)
    local load=M.beat(t,22,39)-M.beat(t,43,50)
    local hit=M.beat(t,43,50)-M.beat(t,55,70)
    local reach=M.beat(t,22,50)-M.beat(t,60,82)
    local a=M.stance(t,-1.92-.21*guard-.22*load+.34*reach+.257*hit)
    planted(a,1,-1.20,-2.63)
    a.lean=-8+12*guard-12*load-9*hit
    a.twist=-15+24*guard-27*load+39*hit
    a.h=2.04-.18*guard-.48*load+.04*hit
    a.wind=guard*.75-hit*.45
    a.RH=k({{0,V(.65,.24,-.22)},{22,V(.81,.54,-.28)},{38,V(-.30,-.58,.1)},
        {43,V(-.30,-.58,.1)},{50,V(1.73,-.175,-.22)},{54,V(1.73,-.175,-.22)},{70,V(.76,.14,-.17)}})
    a.LH=k({{0,V(.81,.21,.15)},{19,V(1.05,.21,.44)},{25,V(.94,.54,.48)},
        {41,V(.88,.42,.05)},{52,V(-.59,-.86,-.42)},{73,V(.96,.34,.16)}})
    local punch=M.beat(t,13,21)-M.beat(t,23,36)
    local recoil=M.beat(t,50,63)
    local step=M.beat(t,62,78)
    local shift=3.65*recoil+.7*step
    local b=M.stance(t,1.92-.38*punch+shift,180)
    planted(b,-1,1.20+3.65*recoil+1.20*M.beat(t,65,79),2.63+3.65*recoil)
    b.lean=k({{0,-10},{12,2},{21,-20},{35,-7},{50,-10},{56,27},{62,23},{69,-29},{88,-6}})
    b.twist=13+18*punch-40*M.beat(t,50,60)+42*M.beat(t,63,87)
    b.nod=22*M.beat(t,50,57)-25*M.beat(t,60,75)
    b.h=k({{0,2.04},{13,1.80},{20,2.02},{37,1.96},{50,2.04},{60,1.97},{66,1.62},{85,2.01}})
    local u=math.clamp((t-50)/14,0,1)
    local rise=4*1.72*u*(1-u)
    b.h+=rise
    b.R+=V(0,rise+.62*math.sin(math.pi*u)+.44*math.sin(math.pi*step),0)
    b.L+=V(0,rise,0)
    b.RToe=-27*math.sin(math.pi*u)
    b.wind=.76*math.sin(math.pi*u)
    b.RH=k({{0,V(.74,.35,.07)},{13,V(-.26,-.54,.05)},{21,V(1.70,.14,-.17)},
        {25,V(1.46,.75,.03)},{37,V(.61,-.35,.6)},{50,V(.71,-.24,.65)},{60,V(1.31,1,.38)},{73,V(1.23,-.68,.17)},{91,V(.74,.35,.07)}})
    b.LH=k({{0,V(.87,.11,.02)},{23,V(.39,.46,-.31)},{46,V(.45,-.77,-.37)},
        {57,V(-.90,.61,-.65)},{69,V(1.12,-.79,-.21)},{86,V(.98,.18,.08)}})
    local zoom=M.beat(f,24,49)-M.beat(f,53,69)
    return {a,b},V(.1+shift*.46,2.46+.42*zoom+.25*rise,0),8.3-1.04*zoom+1.4*recoil
end
local function point(t,i)
    local states=sample(t)
    return Actor.solve(states[i]).RHand.Position
end
local origin=point(50,1)
local function setup(world,part)
    for _,side in {-1,1} do
        local x=side*9
        part(world,C(x,1.75,-4),V(.61,3.5,.61),"242242")
        part(world,C(x,3.52,-4),V(.65,.20,.65),"ffab51",true)
        for i=1,3 do
            part(world,C(x*.5,.92*i,-4),V(9,.075,.09),side==1 and "ff4661" or "25ccff",true)
        end
    end
    local jab=trail(world,part,14,21,5,.22,"ff3652",function(t) return point(t,2) end)
    local cross=trail(world,part,43,50,7,.34,"56ffff",function(t) return point(t,1) end)
    local burst={}
    for i=1,16 do
        burst[i]=part(world,C(),V(.05,.05,.2),i%2==1 and "fffac5" or "ffa034",true)
    end
    return function(f)
        jab(f) cross(f)
        local hit=f>=50
        local u=(f-(hit and 50 or 21))/(hit and 9 or 6)
        for j,p in burst do
            p.Transparency=1
            if u>=0 and u<1 then
                local cf=C(hit and origin or point(21,2))*A(0,0,j*math.pi/8+.19)
                local len=(hit and 1.25 or .56)*(1-u)*(j%2==1 and 1 or .48)
                p.CFrame=cf*C(.15+len/2+u*(hit and 2 or 1),0,.27)
                p.Size=V(len,.11*(1-u)+.022,.05)
                p.Transparency=u
            end
        end
    end
end
return {name="REVERSAL",caption="Parry  /  Cross  /  Recoil",count=2,length=104,
    poses={12,21,39,50,53,60,69,88},sample=sample,setup=setup,angle=.22,width=11.5,
    color="ffb756",hit=50,impact=function() return origin end}
