-- Run in the Play client. No network, scene changes or server authority required.
local rs=game:GetService("ReplicatedStorage")
local F=require(rs:WaitForChild("Forge"))
local function sample(name,lite)
    local mod=require(rs[name])
    local holder=Instance.new("Folder")
    local offset=CFrame.new(18,39,17)*CFrame.Angles(0,.4,0)
    local fx=F.new("Check",offset,holder,1227,lite)
    mod.build(fx)
    local n=0
    for _,l in fx.layers do
        assert(l.start<l.finish and l.finish<=4.58,l.p.Name)
        assert(l.p.Anchored and not l.p.CanCollide and not l.p.CanTouch and not l.p.CanQuery)
        n+=1+#l.p:GetDescendants()
        for _,b in l.beams do assert(b[1].Attachment0 and b[1].Attachment1) end
    end
    for i=0,46 do
        fx:seek(i*.1)
        for _,p in fx.folder:GetChildren() do
            assert(p.Position.Magnitude<200 and p.Size.Magnitude<65,p.Name)
        end
    end
    assert(#fx.folder:GetChildren()==0,"Uncleared cast")
    fx:seek(mod.peak)
    local total=#fx.folder:GetDescendants()
    assert(total>0,"Empty peak")
    fx:setRate(0)
    local signature={}
    for _,layer in fx.layers do
        if layer.p.Parent then
            if layer.p.Name=="Rim slab" or layer.p.Name=="Crest" then
                table.insert(signature,tostring(layer.p.CFrame))
            end
            for _,b in layer.particles do assert(b[1].TimeScale==0) end
        end
    end
    local key=table.concat(signature,"|")
    fx:setRate(.25)
    for _,l in fx.layers do
        for _,b in l.particles do assert(b[1].TimeScale==.25) end
    end
    fx:seek(0)
    fx:seek(mod.peak)
    assert(#fx.folder:GetDescendants()==total,"Replay mismatch")
    if mod.hit then
        local h=mod.hit
        local p=mod.track(h)
        assert(mod.track(h-.05).X<p.X and mod.track(h+.16).X<p.X and mod.track(h+.09)==p)
        for _,t in {h-.02,h,h+.05,h+.13} do
            fx:seek(t)
            local ball=fx.folder:FindFirstChild("Ball")
            assert(ball and (ball.Position-offset*mod.track(t)).Magnitude<.001)
            local balls=0
            for _,part in fx.folder:GetChildren() do
                if part.Name=="Ball" then balls+=1 end
                if t>h+.104 and part.Name=="Wake" then
                    assert(part:FindFirstChildOfClass("Beam").Color.Keypoints[1].Value.B>.9,"Red trail after parry")
                end
            end
            assert(balls==1 and (t<h or fx.folder:FindFirstChild("Contact")))
        end
    end
    fx:destroy()
    fx:destroy()
    assert(#holder:GetChildren()==0)
    holder:Destroy()
    return {layersAndChildren=n,atPeak=total},key
end
return function()
    local results={}
    for _,name in {"Faultline","Undertow","Parallax","Daybreak"} do
        local full,a=sample(name,false)
        local lite,b=sample(name,true)
        assert(lite.layersAndChildren<full.layersAndChildren)
        assert(a==b,"Layout changed in Lite for "..name)
        results[name]={Full=full,Lite=lite}
    end
    return results
end
