-- Run from the Studio client command bar during Play, in the standalone Koa Lab.
local gui = game.Players.LocalPlayer.PlayerGui:WaitForChild("KoaReview",15)
local seek = gui:WaitForChild("Seek",15)
local lengths = {96,90,96,96,96,138,120,132,120,132,174,192,198,192,192,144}
local beats = {42,52,25,63,74,82,36,46,84,106,103,155,139,97,109,73}
local summary, total = {}, 0
local previous
for index,expected in ipairs(lengths) do
    local id,frames,parts,moving = seek:Invoke(index,1,false)
    assert(id == string.format("%02d",index) and frames == expected,"Unexpected shot or frame count")
    assert(previous == nil or previous.Parent == nil,"Previous model leaked")
    local model = workspace:FindFirstChild("Koa "..id)
    previous = model
    local pieces = model:GetChildren()
    assert(#pieces == parts and moving > 0 and moving <= parts,"Unexpected number of parts")
    local initial = {}
    for _,p in ipairs(pieces) do
        assert(p.Anchored and not (p.CanCollide or p.CanTouch or p.CanQuery),"Unsafe preview part")
        initial[p] = p.CFrame
    end
    for f = 1,frames do
        seek:Invoke(index,f,false)
        assert(gui:GetAttribute("Shot") == index and gui:GetAttribute("Frame") == f,"Seek failed")
        local cam = workspace.CurrentCamera
        assert(cam.CFrame.Position.Magnitude < 1000 and cam.FieldOfView > 0,"Invalid camera")
        if f == beats[index] then
            local changed, inView = 0, 0
            for _,p in ipairs(pieces) do
                assert(p.Position.Magnitude < 1000,"Out of range")
                if p.CFrame ~= initial[p] then
                    changed += 1
                    local _,visible = cam:WorldToViewportPoint(p.Position)
                    if visible and p.Transparency < 1 then inView += 1 end
                end
            end
            assert(changed > 0 and inView > 0,"Missing motion on screen at "..id)
        end
        if f % 40 == 0 then task.wait() end
    end
    seek:Invoke(index,frames-0.5,false)
    assert(gui:GetAttribute("Frame") == frames-1,"Subframe seek failed")
    table.insert(summary,string.format("%s %d frames, %d parts, %d animated",id,frames,parts,moving))
    total += frames
end
seek:Invoke(15,95,true)
task.wait(0.5)
assert(gui:GetAttribute("Frame") > 95,"Clock failed")
seek:Invoke(15,109,false)
task.wait(0.1)
assert(gui:GetAttribute("Frame") == 109,"Pause failed")
return "PASS "..total.." frames\n"..table.concat(summary,"\n")
