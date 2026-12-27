-- The set is isolated from the animation. No uploads, textures or plugins.
local V,C,A,hex=Vector3.new,CFrame.new,CFrame.Angles,Color3.fromHex
local function new(parent)
    local lights=game:GetService("Lighting")
    lights.ClockTime=15.6
    lights.Brightness=1.6
    lights.Ambient=hex("8593ba")
    lights.OutdoorAmbient=hex("a7aed9")
    lights.FogColor=hex("615a94")
    lights.FogStart=22
    lights.FogEnd=86
    local bloom=Instance.new("BloomEffect")
    bloom.Size,bloom.Threshold,bloom.Intensity=32,1.18,.55
    bloom.Parent=lights
    local function block(cf,x,y,z,color,luminous,shape)
        local p=Instance.new("Part")
        p.Name="Set"
        p.Anchored=true
        p.CanCollide,p.CanQuery,p.CanTouch,p.CastShadow=false,false,false,false
        p.Size,p.CFrame=V(x,y,z),cf
        p.Color=hex(color)
        p.Shape=shape or Enum.PartType.Block
        p.Material=luminous and Enum.Material.Neon or Enum.Material.SmoothPlastic
        p.Parent=parent
        return p
    end
    local rng=Random.new(324)
    block(C(0,-.52,0),68,1,36,"13162f")
    for i=-6,6 do
        block(C(0,-.08,i*2),56,.16,1.975,i%2==1 and "303459" or "373d64")
    end
    for _,z in {-2.8,2.8} do
        block(C(0,.007,z),50,.012,.045,"e69466")
        block(C(0,.008,z*1.05),50,.012,.012,"ac8491")
    end
    -- Horizontally layered silhouettes surround the stage, even from a side angle.
    for i=0,59 do
        local cf=A(0,i*math.pi/30,0)
        local z=rng:NextNumber(29,48)
        local y=rng:NextNumber(1,9)
        block(cf*C(0,y-26,-z)*A(0,0,.71),35,35,8,"37375c")
        block(cf*C(0,-3,-55),10,100,2,"575081")
    end
    for i=-8,8 do
        local cf=C(i*3.4,0,-8.5)
        block(cf*C(0,.35,0),.27,2.8,.27,"15152d")
        block(cf*C(0,1.77,0),.42,.16,.42,"b47456")
        if i%3==0 and i~=0 then
            block(cf*C(0,2.35,0),.59,.96,.59,"ff8341",true)
            block(cf*C(0,2.9,0),.9,.19,.9,"342039")
        end
    end
    for _,y in {.53,1.36} do block(C(0,y,-8.5),57,.16,.24,"291932") end
    for _,x in {-14,5} do
        local base=C(x,0,-17)
        for _,s in {-1,1} do
            block(base*C(3.7*s,3,0)*A(0,0,.048*s),.72,11,.74,"722442")
            block(base*C(3.7*s,.5,0),.99,3,.93,"242041")
            block(base*C(5.64*s,8.56,0)*A(0,0,.14*s),2.8,.49,1.22,"221936")
        end
        block(base*C(0,7,0),11,.48,.72,"8f3245")
        block(base*C(0,8,0),12,.6,.91,"9c3c4b")
        block(base*C(0,8.43,0),10,.44,1.22,"221936")
        block(base*C(0,7.5,0),1.14,1.9,1.16,"602f46")
    end
    for i=1,44 do
        local x,z=rng:NextNumber(-10,10),rng:NextNumber(-4.5,4.5)
        block(C(x,.027,z)*A(0,rng:NextNumber(-3,3),0),.165,.042,.082,"e78a9b")
    end
    local moon=block(C(-35,9,-29),8.4,8.4,8.4,"f76965",true,Enum.PartType.Ball)
    local shadow=block(C(),.034,1.75,2.98,"12142e",false,Enum.PartType.Cylinder)
    shadow.Transparency=.28
    return function(pose)
        local p=pose.Belt.Position
        shadow.CFrame=C(p.X,.008,p.Z)*A(0,math.pi/2,math.pi/2)
    end
end
return new
