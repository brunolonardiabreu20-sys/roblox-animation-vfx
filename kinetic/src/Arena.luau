local V,C,A,hex=Vector3.new,CFrame.new,CFrame.Angles,Color3.fromHex
local function part(parent,cf,size,color,lit,shape)
    local p=Instance.new("Part")
    p.Anchored=true
    p.CanCollide,p.CanQuery,p.CanTouch,p.CastShadow=false,false,false,false
    p.Size,p.Color,p.CFrame=size,hex(color),cf
    p.Material=lit and Enum.Material.Neon or Enum.Material.SmoothPlastic
    p.Shape=shape or Enum.PartType.Block
    p.Parent=parent
    return p
end
local Arena={part=part}
function Arena.make(world,id,shot)
    local function add(...) return part(world,...) end
    local lighting=game:GetService("Lighting")
    lighting.ClockTime,lighting.Brightness=15.4,1.6
    lighting.Ambient,lighting.OutdoorAmbient=hex("9398b4"),hex("abb6d3")
    lighting.FogStart,lighting.FogEnd=22,86
    lighting.FogColor=hex(({"65589f","a14261","366a99","372660"})[id])
    local bloom=lighting:FindFirstChild("KineticBloom") or Instance.new("BloomEffect")
    bloom.Name,bloom.Size,bloom.Intensity,bloom.Threshold="KineticBloom",28,.36,1.25
    bloom.Parent=lighting
    local rng=Random.new(17)
    local accent=shot.color
    local function roof(x,w)
        add(C(x,-.58,0),V(w,1.12,11),"151533")
        add(C(x,-6,.0),V(w-.2,10,10),"242644")
        for j=-3,3 do
            add(C(x,-.075,j*1.5),V(w,.15,1.48),j%2==0 and "313859" or "343e64")
        end
        for _,dir in {-1,1} do
            add(C(x,-.31,dir*5.51),V(w,.12,.06),accent,true)
            add(C(x+dir*(w/2-.22),.012,0),V(.22,.02,10.5),accent,true)
            add(C(x,.012,dir*3.4),V(w,.015,.06),"a4bcf2")
        end
        for j=0,math.floor(w/2)-1 do
            local dx=x-w*.5+1+j*2
            add(C(dx,.015,2.4)*A(0,.5,0),V(.22,.03,.46),"ec7145")
        end
    end
    if id==1 then roof(-18,30) roof(18,30) else roof(0,46) end
    for layer=1,2 do
        for i=-10,10 do
            local x=i*5.5+layer*1.2
            local h=rng:NextNumber(-5,layer==1 and 5 or 16)
            local z=-layer*15-rng:NextNumber(2,6)
            add(C(x,h-22,z),V(5,44,5),layer==1 and "252547" or "24203f")
            add(C(x,h+.035,z),V(4.96,.08,4.96),"504d77")
            for j=1,4 do
                local a=({accent,"fab075","f17095","9d91ff"})[rng:NextInteger(1,4)]
                add(C(x+1.18,h-j*.98,z+2.53),V(1.44,.23,.05),a,j==1)
                add(C(x-1.1,h-j*.98,z+2.53),V(.5,.23,.05),"636292")
            end
            if i%3==1 then
                add(C(x,h+1.83,z),V(.08,3.67,.08),"263553")
                add(C(x,h+3.75,z),V(.16,.16,.16),"ff296d",true)
            end
        end
    end
    for i=0,29 do
        local a=i*math.pi/15
        add(A(0,a,0)*C(0,0,-63),V(15,140,2),"35305b")
    end
    add(C(-24,10,-44),V(13,13,13),"ff8c6b",true,Enum.PartType.Ball)
    local update=shot.setup and shot.setup(world,part)
    local shadows={}
    for i=1,shot.count or 1 do
        shadows[i]=add(C(),V(.02,2,2),"14172e",false,Enum.PartType.Cylinder)
    end
    local spark={}
    for j=1,22 do
        local a=j*2.4
        local p=add(C(),V(.045,.052,.4),j%3==0 and "fff0b0" or accent,true)
        p.Transparency=1
        spark[j]={p,V(math.cos(a),.15+(j%7)*.19,math.sin(a))}
    end
    return function(f,states,poses)
        for i,s in states do
            local shadow=shadows[i]
            shadow.Transparency=(id==1 and math.abs(s.x)<3.8) and 1 or math.clamp(.18+(s.h-2)*.18,.18,.92)
            shadow.CFrame=C(s.x,.018,s.z or 0)*A(0,0,math.pi*.5)
        end
        local u=(f-shot.hit)/15
        if u>=0 and u<1 then
            local origin=shot.impact and shot.impact(f,poses) or V(5.43,.16,0)
            for j,b in spark do
                local dir=b[2]
                local loc=origin+dir*(.4+(1-(1-u)^3)*(2+j%5*.5))-V(0,u*u*1.9,0)
                b[1].CFrame=CFrame.lookAt(loc,loc+dir)
                b[1].Transparency=u
            end
        else for _,b in spark do b[1].Transparency=1 end end
        if update then update(f,states,poses) end
    end
end
return Arena
