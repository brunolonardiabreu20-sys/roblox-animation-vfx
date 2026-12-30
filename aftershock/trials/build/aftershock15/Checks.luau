-- Run in the Studio client of Aftershock-Trials. All casts are temporary.
local deck=require(game.ReplicatedStorage.MotionDeck)
local gui=game.Players.LocalPlayer.PlayerGui:WaitForChild("Aftershock")
gui.Control:Fire("Peak",1220)
assert(#deck.shapes==7 and not deck.fallback, "Mesh templates unavailable")
local stats={casts=0,frames=0,active=0,reverse=0,locks=0,checks={}}
local function visible(c,name)
    local p=c.folder:FindFirstChild(name)
    return p and p.Transparency==0 and p or nil
end
for _,lite in {false,true} do
    for i=1,15 do
        local m=deck.list[i]
        local c=deck.new(i,lite)
        c.folder.Parent=nil
        assert(#c.tracks==(lite and m.lite or m.full))
        local still,rest,back={},{},{}
        for f=0,120 do
            c:seek(f/24)
            local count=0
            for k,v in c.tracks do
                local p=v.p
                if p.Transparency==0 then
                    local pt=p.Position
                    assert(pt.Magnitude<64 and p.Size.Magnitude<70,i.." off stage "..p.Name)
                    assert(p.Anchored and not p.CanCollide and p:IsA("MeshPart"))
                    count+=1
                end
                if i==11 and f>=34 and f<=78 then
                    if f==34 then still[k]={p.CFrame,p.Size,p.Transparency}
                    else
                        local prev=still[k]
                        assert(prev[3]==p.Transparency)
                        if p.Transparency==0 then
                            assert((prev[1].Position-p.Position).Magnitude<.003 and (prev[2]-p.Size).Magnitude<.003 and prev[1].LookVector:Dot(p.CFrame.LookVector)>.9999, "Lock drift "..p.Name)
                            stats.locks+=1
                        end
                    end
                end
                if i==14 and p.Name:match("^slab%d+_tile$") then
                    if f==0 then rest[k]=p.CFrame
                    elseif f==120 then
                        assert(p.Transparency==0 and (rest[k].Position-p.Position).Magnitude<.001 and rest[k].UpVector:Dot(p.CFrame.UpVector)>.9999,"Bad rewind")
                        stats.reverse+=1
                    end
                end
                if f==m.peak then back[k]={p.Transparency,p.Position,p.CFrame.LookVector,p.Size} end
            end
            if i==15 and (f==7 or f==26) then
                local blades=0
                for j=0,99 do
                    local key="blade"..j.."_"
                    if visible(c,key.."edge") then blades+=1 end
                    assert(visible(c,key.."mark1") and visible(c,key.."mark-1"))
                end
                assert(blades==(f==7 and 0 or 100))
                for j=0,9 do assert(visible(c,"walk"..j.."_1")) end
            elseif i==8 and f==59 then
                assert(visible(c,"EntryBody") and not visible(c,"DropBody"))
            elseif i==8 and f==60 then
                assert(not visible(c,"EntryBody") and visible(c,"DropBody"))
            end
            stats.frames+=1
            stats.active+=count
            if f==m.peak then assert(count>0) table.insert(stats.checks,count) end
        end
        c:seek(m.peak/24)
        for k,v in c.tracks do
            local p=v.p
            local old=back[k]
            assert(old[1]==p.Transparency and (p.Transparency==1 or ((old[2]-p.Position).Magnitude<.002 and old[3]:Dot(p.CFrame.LookVector)>.9999 and (old[4]-p.Size).Magnitude<.002)), "Nonrepeatable "..p.Name)
        end
        c:destroy()
        assert(#c.tracks==0 and not c.folder.Parent)
        stats.casts+=1
        task.wait()
    end
end
assert(stats.reverse==90 and stats.locks>0)
return game:GetService("HttpService"):JSONEncode(stats)