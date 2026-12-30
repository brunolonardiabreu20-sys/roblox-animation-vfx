-- Play-mode checks for the reference collection. A detached folder keeps test
-- casts out of the arena. Each test frees its cast before the next one starts.
local Atlas=require(script.Parent:WaitForChild("Atlas"))
local Forge=require(script.Parent:WaitForChild("Forge"))
local Tests={}
local origin=CFrame.new(18,39,17)*CFrame.Angles(0,.4,0)
local finish=4.62

local function integer(n,limit)
    return type(n)=="number" and n>=1 and n<=limit and n%1==0
end

local function verifyId(id)
    assert(integer(id,1200),"Expected a preset number from 1 to 1200")
    local f,s,m,p=Atlas.decode(id)
    assert(integer(f,15) and integer(s,5) and integer(m,4) and integer(p,4),"Invalid decode for preset "..id)
    assert(Atlas.id(f,s,m,p)==id,"Preset round trip failed at "..id)
end

local function finite(v)
    return v==v and math.abs(v)<math.huge
end

local function sample(fx,t)
    fx:seek(t)
    for _,p in fx.folder:GetChildren() do
        local cf=p.CFrame
        assert(finite(cf.Position.Magnitude) and finite(cf.RightVector.Magnitude)
            and finite(cf.UpVector.Magnitude) and finite(cf.LookVector.Magnitude)
            and finite(p.Size.Magnitude) and finite(p.Transparency),
            "Nonfinite transform or size on "..p.Name.." at "..t)
    end
end

local function peak(fx,t)
    sample(fx,t)
    local visible=false
    for _,layer in fx.layers do
        if layer.p.Parent==fx.folder then
            if layer.p.Transparency<1 then visible=true end
            for _,item in layer.beams do
                local b=item[1]
                assert(b.Attachment0 and b.Attachment1 and finite(b.Width0) and finite(b.Width1)
                    and finite(b.CurveSize0) and finite(b.CurveSize1),"Invalid beam at "..layer.p.Name)
                if not visible and b.Enabled and (b.Width0>0 or b.Width1>0)
                    and b.Transparency.Keypoints[1].Value<1 then visible=true end
            end
        end
    end
    assert(visible,"No visible part or beam at peak")
    return #fx.folder:GetDescendants()
end

local function play(fx,shot,base)
    assert(finite(shot.peak) and shot.peak>0 and shot.peak<finish,"Invalid peak time")
    shot.build(fx)
    if base then
        for _,layer in fx.layers do
            assert(layer.start<layer.finish and layer.finish<=finish,"Bad timing on "..layer.p.Name)
            local p=layer.p
            assert(p.Anchored and not p.CanCollide and not p.CanTouch and not p.CanQuery,p.Name)
        end
        for i=0,46 do sample(fx,i*.1) end
        sample(fx,finish)
        assert(#fx.folder:GetChildren()==0,"Uncleared playback")
        fx:setRate(0)
    end
    local count=peak(fx,shot.peak)
    if base then
        for _,layer in fx.layers do
            for _,burst in layer.particles do
                assert(burst[1].TimeScale==0,"Particles still moving during pause")
            end
        end
        fx:setRate(.25)
        sample(fx,0)
        assert(peak(fx,shot.peak)==count,"Peak changed after rewind")
        fx:setRate(1)
    end
    sample(fx,finish)
    assert(#fx.folder:GetChildren()==0,"Uncleared cast at 4.62 s")
    return count
end

local function run(index,lite,base)
    local shot=Atlas.get(index)
    local holder=Instance.new("Folder")
    local fx=Forge.new("Atlas test",origin,holder,1227,lite)
    local ok,count=pcall(play,fx,shot,base)
    fx:destroy()
    if base then fx:destroy() end
    local empty=#holder:GetChildren()==0
    holder:Destroy()
    if not ok then
        error(("Atlas index %d (%s) in %s: %s"):format(index,shot.title,lite and "Lite" or "Full",tostring(count)))
    end
    assert(empty,"Destroy failed at atlas index "..index)
    return count
end

function Tests.bases()
    -- With 15*5*4*4 possible tuples, exact decoding of every ID proves full coverage.
    for id=1,1200 do verifyId(id) end
    local full,lite=0,0
    for i=1,15 do
        full=math.max(full,run(i+4,false,true))
        lite=math.max(lite,run(i+4,true,true))
        task.wait()
    end
    return {families=15,casts=30,ids=1200,maxFullPeak=full,maxLitePeak=lite}
end

function Tests.batch(firstPreset,lastPreset,lite)
    assert(integer(firstPreset,1200) and integer(lastPreset,1200) and firstPreset<=lastPreset,"Bad preset range")
    assert(type(lite)=="boolean","Choose true for Lite or false for Full")
    local count,largest=0,0
    for id=firstPreset,lastPreset do
        verifyId(id)
        local n=run(19+id,lite,false)
        largest=math.max(largest,n)
        count+=1
        if count%3==0 then task.wait() end
    end
    return {first=firstPreset,last=lastPreset,casts=count,lite=lite and 1 or 0,maxPeak=largest}
end

return Tests
