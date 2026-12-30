-- ModuleScript in ReplicatedStorage/KoaHatch next to MotionPlayer and KoaBank/09.
-- Call from a LocalScript. The server still decides when and what to award.
local RunService = game:GetService("RunService")
local Store = script.Parent
local Motion = require(Store:WaitForChild("MotionPlayer"))
local shot = Store:WaitForChild("KoaBank"):WaitForChild("09")

return function(origin, onBeat)
    assert(RunService:IsClient(), "PlayHatch is a client visual")
    assert(typeof(origin) == "CFrame", "Expected the floor CFrame below the egg")
    local clip = Motion.load(shot, workspace, origin, function(_, category)
        return category ~= "stage"
    end)
    local elapsed, nextMarker = 0, 1
    local connection
    local function cancel()
        if not connection then return end
        connection:Disconnect()
        connection = nil
        clip:destroy()
    end
    connection = RunService.RenderStepped:Connect(function(dt)
        elapsed += dt
        local frame = 1 + elapsed * clip.info.fps
        clip:seek(frame)
        local marks = clip.info.markers
        while marks[nextMarker] and marks[nextMarker][1] <= frame do
            local mark = marks[nextMarker]
            nextMarker += 1
            if onBeat then task.spawn(onBeat, mark[2], mark[1]) end
            if not connection then return end
        end
        if elapsed >= clip.info.frames / clip.info.fps then cancel() end
    end)
    return cancel
end
