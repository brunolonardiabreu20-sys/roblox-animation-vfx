-- Run up the left roof. Five support frames, then a foot swings under the hips.
local M=require(script.Parent.Motion)
local V,pi,sin=Vector3.new,math.pi,math.sin
local function stride(f,shift,sign)
    local u=(f+shift)%18
    local x=.58-u*.235
    local y=0
    if u>5 then
        local a=(u-5)/13
        x=x+4.23*M.ease(a)-.62*sin(a*2*pi)
        y=sin(pi*a)^2
    end
    return V(x,y,sign*.44)
end
local function sprint(f)
    local s=M.stance(f,-5.6+(f-36)*.235)
    local a=sin(pi*f/9+.6)
    s.lean=-18-3*a
    s.h=2.12-.128*sin(pi*f/4.5)
    s.R,s.L=stride(f,0,1),stride(f,9,-1)
    s.RH=V(-a*1.32,-1.15+.69*math.abs(a),.14)
    s.LH=V(a*1.32,-1.15+.69*math.abs(a),-.14)
    s.twist=18*a
    return s
end
local function sample(f)
    local s=sprint(math.min(f,36))
    local coil=M.beat(f,36,41)
    local push=M.beat(f,41,46)
    local air=math.clamp((f-46)/35,0,1)
    local tuck=M.beat(f,47,56)-M.beat(f,68,80)
    local land=M.beat(f,74,81)
    local down=M.beat(f,81,85)-M.beat(f,88,104)
    local settle=M.beat(f,81,101)
    local d=1.32*M.beat(f,36,46)
    s.x+=d+9.42*air+.55*settle
    s.h+=-.53*coil+.53*push+4*4.45*air*(1-air)-.58*down
    s.lean+=-21*coil+39*push-27*tuck-32*down-8*land
    s.spin=-360*M.beat(f,48,79)
    s.twist*=1-coil
    s.wind=-.6*tuck+.74*down
    local function foot(leg,sign)
        local p=leg-V(d,0,0)
        if sign<0 then p=p:Lerp(V(-.35,.05,-.50),coil) end
        p=p:Lerp(V(sign*.36,1.15,sign*.56),tuck)
        local go=M.beat(f,67,81)
        return p:Lerp(V((sign>0 and .93 or -.39)-.55*settle,0,sign*.51),go)
    end
    s.R,s.L=foot(s.R,1),foot(s.L,-1)
    local lift=V(0,4*4.45*air*(1-air),0)
    s.R+=lift s.L+=lift
    s.RToe,s.LToe=-38*tuck,-53*tuck
    for _,sign in {-1,1} do
        local k=sign==1 and "RH" or "LH"
        local a=s[k]:Lerp(V(-1.45,-.74,sign*.22),coil)
        a=a:Lerp(V(.73,1.39,sign*.25),push)
        a=a:Lerp(V(.83,-1.13,sign*.27),M.beat(f,46,56))
        a=a:Lerp(V(1.32,-.36,sign*.61),M.beat(f,68,78))
        a=a:Lerp(V(-1.48,-.82,sign*.32),M.beat(f,80,86))
        s[k]=a:Lerp(V(.26,-1.53,sign*.1),M.beat(f,87,104))
    end
    return {s},V(s.x+1.15,3.03+1.48*math.sin(air*pi),0),13.9
end
return {name="SKYLINE",caption="Run  /  Tuck  /  Stick",length=113,poses={38,46,63,81,85},sample=sample,color="42ecff",hit=81}
