-- Server command bar during Play. All timing samples use explicit timestamps.
return function()
    local Flight=require(script.Parent.Flight)
    local scratch=Instance.new("Folder")
    local bird,draw=require(script.Parent.Falcon)(scratch)
    local effects=require(script.Parent.Effects)(scratch)
    local n=#effects.root:GetDescendants()
    local function step(move,t,enabled,still)
        local pose=Flight.pose(move,t)
        local base=draw(pose)
        effects:draw(pose,base,enabled,still)
        return pose
    end
    local function hidden()
        for _,p in ipairs(effects.root:GetChildren()) do
            assert(p.Transparency==1, p.Name.." left visible")
        end
        assert(not effects.root.Exhaust.Trail.Enabled)
    end
    local runs=0
    for _,move in ipairs(Flight.moves) do
        for _,fps in ipairs({15,30,60,120}) do
            effects:reset()
            for j=0,math.floor(fps*Flight.duration) do
                local f=step(move,j/fps,true,false)
                if f.planted then
                    for _,p in ipairs(bird:GetChildren()) do
                        if p.Name=="Talon" then
                            assert(math.abs(p.Position.Y-p.Size.Y/2-.53)<.001,"foot slipped")
                        end
                    end
                end
                if move=="Feint" and f.x>3.25 then
                    assert(f.y>4.97,"clearance")
                end
            end
            assert(effects.bursts==(move=="Strike" and 1 or 0),"wrong dust count")
            assert(#effects.root:GetDescendants()==n,"pool grew")
            hidden()
            runs+=1
        end
    end
    effects:reset()
    step("Strike",1.16,true,false)
    assert(effects.root.Exhaust.Trail.Enabled)
    step("Strike",1.22,true,false)
    effects:reset(true)
    step("Strike",1.23,false,false)
    hidden()
    step("Strike",1.24,true,false)
    assert(effects.bursts==1,"rearmed impact")
    for _,move in ipairs(Flight.moves) do
        for _,t in ipairs(Flight.marks) do
            effects:reset()
            step(move,t,true,true)
            assert(effects.bursts==0,"paused emission")
            effects:reset()
            hidden()
        end
    end
    effects:destroy()
    bird:Destroy()
    assert(#scratch:GetDescendants()==0,"residue")
    scratch:Destroy()
    return string.format("PASS | %d runs | %d pooled descendants | 21 pose resets | teardown clean",runs,n)
end
