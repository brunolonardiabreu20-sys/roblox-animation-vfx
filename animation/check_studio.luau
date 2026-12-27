-- Run from the Studio command bar in Play, Client context.
local R = require(game.ReplicatedStorage.Ronin)
local M = require(game.ReplicatedStorage.Choreography)
local g = game.Players.LocalPlayer.PlayerGui.Sable
local fx = workspace.SableDemo.Edge
local V = Vector3.new
local low, length, peak = math.huge, 0, 0
local first = R.solve(0)
for i=0,480 do
    local p = R.solve(i/4)
    low = math.min(low, (p.RHand * V(4.26,-.18,0)).Y)
    for _,s in {"R","L"} do
        local hip = p.Belt.Position+V(0,0,s=="R" and .34 or -.34)
        length = math.max(length,(hip-p[s.."Boot"].Position).Magnitude)
    end
    for name,cf in p do
        assert(cf.Position.Magnitude < 20, name)
        assert(math.abs(cf.XVector:Dot(cf.YVector)) < .001, name)
        if i==480 then assert(cf:FuzzyEq(first[name],.0001), "loop "..name) end
    end
end
assert(low > 0 and length <= 2.36, "Blade or leg out of bounds")
local function seek(frame)
    g.Control:Fire("Frame",frame)
    local rs=game:GetService("RunService")
    rs.Heartbeat:Wait()
    rs.PreRender:Wait()
    rs.Heartbeat:Wait()
    assert(math.abs(g:GetAttribute("Frame")-frame)<.001, "Frame mismatch")
    local count=0
    for _,v in fx:GetChildren() do
        if v:IsA("Beam") and v.Enabled then count+=1 end
    end
    return count
end
if seek(M.hits[1])==0 then g.Control:Fire("FX") end
for _,f in M.hits do assert(seek(f)>0, "No contact at "..f) end
g.Control:Fire("FX")
assert(seek(M.hits[1])==0,"Muted effect persisted")
g.Control:Fire("FX")
local count
for pass=1,2 do
    for i=0,119 do peak=math.max(peak,seek(i)) end
    if pass==1 then count=#fx:GetChildren() end
    assert(count==#fx:GetChildren(), "Effect pool grew on replay")
end
assert(seek(0)==0,"Residue at restart")
g.Control:Fire("Play",0)
print("Sable passed",low,length,peak,count)
return {tip=low,reach=length,maxBeams=peak,children=count}
