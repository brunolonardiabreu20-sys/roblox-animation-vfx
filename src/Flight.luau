-- Pure time sampler. Positive X is forward and positive Y is up.
local Flight = {}
Flight.moves = {"Strike","Feint","Perch"}
Flight.marks = {.16,.79,1.06,1.215,1.34,1.74,2.18}
Flight.duration = 2.7
Flight.launch, Flight.arrive = .91, 1.18
local function span(t,a,b)
    return math.clamp((t-a)/(b-a),0,1)
end
local function smooth(t,a,b)
    local v = span(t,a,b)
    return v*v*(3-2*v)
end
function Flight.pose(move,t)
    local perch, miss = move=="Perch", move=="Feint"
    local wind = smooth(t,.33,.91)
    local fly = span(t,.91,1.18)
    local launch = smooth(t,.91,1.18)
    local brake = smooth(t,1.18,1.61)
    local recover = smooth(t,1.44,2.13)
    local fold = smooth(t,.76,1.02)-smooth(t,1.15,1.4)
    local recoil = math.sin(brake*math.pi)
    local prep = wind*(1-launch)
    local beat = math.sin(t*10.5)
    local x = -4.6-.71*prep+(miss and 9.14 or 7.53)*launch
    local y = 2.7+.093*beat*(1-wind)-.34*prep+.13*beat*recover
    local angle = .03*beat+.22*prep-.12*math.sin(fly*math.pi)
    local wings = .63*beat*(1-wind)+.94*prep+.86*recoil+.43*beat*recover
    local toes, planted = 0,false
    if perch then
        local travel = smooth(t,.64,1.64)
        local down = span(t,1.39,1.64)
        x = -4.6-.36*prep+8.63*travel
        y = 3.5+.08*beat*(1-wind)-1.78*smooth(t,.64,1.15)+.45*smooth(t,1.15,1.39)-.67*down^2
        y -= .16*math.sin(span(t,1.64,1.89)*math.pi)
        angle = -.25*math.sin(travel*math.pi*2)+.16*math.sin(down*math.pi)
        wings = .62*beat*(1-wind)+1.02*smooth(t,1.09,1.45)-1.32*smooth(t,1.52,2.06)
        fold = .61*math.sin(travel*math.pi)+.89*smooth(t,1.67,2.1)
        toes,planted = smooth(t,1.18,1.59), t>=1.64
    elseif miss then
        y += 2.84*smooth(t,.70,1.115)-.3*brake
        angle += .26*math.sin(fly*math.pi)
        x += 1.47*brake
    else
        x -= 1.42*brake+.6*recover
        y += .58*recoil
        angle += .49*recoil
    end
    local phase
    if perch then
        phase = if t<.64 then "Hover" elseif t<1.15 then "Approach" elseif t<1.64 then "Flare" else "Perched"
    else
        phase = if t<.33 then "Hover" elseif t<.91 then "Charge" elseif t<1.18 then "Dash"
            elseif t<1.44 then (miss and "Clear" or "Contact") else "Recover"
    end
    return {
        t=t, move=move, phase=phase, x=x, y=y, angle=angle, fold=fold,
        wings=wings, toes=toes, planted=planted, wind=wind, fly=fly,
        tail= -.19*math.sin((t-.055)*10.5)*(1-fold)+.35*prep-.3*recoil,
        hit=not miss and not perch and t>=1.18, landing=perch and t>=1.64,
    }
end
return Flight
