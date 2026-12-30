-- Run in the Studio client command bar during Play in a blank place with KoaHatch.
local kit = game:GetService("ReplicatedStorage"):WaitForChild("KoaHatch",10)
local hatch = require(kit:WaitForChild("PlayHatch",10))
local origin = CFrame.new(8,120,2) * CFrame.Angles(0,math.rad(30),0)
local camera = workspace.CurrentCamera
local savedType, savedCF, savedFov = camera.CameraType, camera.CFrame, camera.FieldOfView
camera.CameraType = Enum.CameraType.Scriptable
camera.CFrame = CFrame.lookAt(origin:PointToWorldSpace(Vector3.new(5,5,15)),origin:PointToWorldSpace(Vector3.new(0,2,0)))
camera.FieldOfView = 26
local view = camera.CFrame
local success, message = pcall(function()
    local cancel = hatch(origin)
    local egg = workspace["Koa 09"]
    local n = #egg:GetChildren()
    assert(n == 260 and (egg["Egg • soft contact"].Position-origin.Position).Magnitude < 0.1)
    task.wait(0.15)
    cancel()
    cancel()
    assert(egg.Parent == nil,"Cancellation failed")
    local beats = {}
    local stop = hatch(origin,function(name,f) table.insert(beats,name.."@"..f) end)
    local model = workspace["Koa 09"]
    task.wait(5.4)
    assert(model.Parent == nil and #beats == 7,"Cleanup or markers failed")
    stop()
    assert(camera.CFrame == view and camera.FieldOfView == 26,"Camera changed")
    local result = table.concat(beats,", ")
    assert(result == "Knock@12, Crack@26, Hold@40, Feet first@68, Kick@72, Land@87, Cheep@104")
    return "PASS "..n.." parts / "..result.." / cancel, cleanup, placement and camera"
end)
camera.CFrame, camera.FieldOfView, camera.CameraType = savedCF, savedFov, savedType
assert(success,message)
return message
