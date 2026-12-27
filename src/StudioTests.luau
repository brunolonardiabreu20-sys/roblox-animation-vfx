-- In Play, run require(game.ReplicatedStorage.StudioTests)() on the client.
local Library=require(script.Parent.Supernova)
return function()
    local run=game:GetService("RunService")
    assert(run:IsStudio() and run:IsClient(),"Run tests in Studio Play on the client")
    local sandbox=Instance.new("Folder")
    sandbox.Name,sandbox.Parent="TestStage",workspace
    local origin=CFrame.new(196,0,0)*CFrame.Angles(0,.8,0)
    local counts={}
    local function check()
        for i,shot in Library.shots do
            local sizes={}
            for _,lite in {false,true} do
                local cast=Library.new(i,origin,sandbox,719,lite)
                local total=0
                for _,l in cast.layers do
                    total+=#l.beams
                    assert(not l.p.CanTouch and not l.p.CanQuery and not l.p.CanCollide and l.p.Anchored)
                    for _,pair in l.particles do assert(not pair[1].Enabled) end
                end
                table.insert(sizes,total)
                for _,time in {0,.1,.41,.75,shot.peak,2.1,3.1,3.79} do
                    cast:seek(time)
                    if time==shot.peak then
                        assert(#cast.folder:GetChildren()>0,shot.name)
                        for _,p in cast.folder:GetChildren() do
                            assert((p.Position-origin.Position).Magnitude<40,"Invalid offset")
                        end
                    end
                end
                assert(#cast.folder:GetChildren()==0,"Late geometry")
                cast:seek(.41)
                cast:setRate(.25)
                for _,layer in cast.layers do
                    for _,pair in layer.particles do
                        assert(pair[1].TimeScale==.25)
                    end
                end
                cast:setRate(0)
                for _,layer in cast.layers do
                    for _,pair in layer.particles do assert(pair[1].TimeScale==0) end
                end
                cast:destroy()
                cast:destroy()
                assert(#sandbox:GetChildren()==0,"Cast survived destruction")
                task.wait()
            end
            assert(sizes[2]<sizes[1],shot.name)
            counts[i]=string.format("%s %d/%d",shot.name,sizes[1],sizes[2])
        end
        local strike=Library.new(7,origin,sandbox)
        for _,hz in {12,30,60} do
            local seen=0
            for frame=0,hz do
                strike:seek(frame/hz)
                if strike.folder:FindFirstChild("Flash") then seen+=1 end
            end
            assert(seen>0 and seen<=math.ceil(.05*hz),"Lost flash or long hold")
        end
        strike:destroy()
        local stopA=Library.play(5,origin,sandbox)
        local stopB=Library.play(6,origin,sandbox,33,true)
        task.wait(.12)
        assert(#sandbox:GetChildren()==2)
        stopA() stopA()
        assert(#sandbox:GetChildren()==1,"Cancel leaked into concurrent cast")
        task.wait(3.99)
        assert(#sandbox:GetChildren()==0,"Automatic cleanup failed")
        stopB()
    end
    local ok,err=pcall(check)
    sandbox:Destroy()
    assert(ok,tostring(err))
    return "PASS | "..table.concat(counts,", ")
end
