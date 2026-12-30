-- Standalone review interface. Games only need MotionPlayer and the chosen shot.
local Players = game:GetService("Players")
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")
local Store = game:GetService("ReplicatedStorage")
local Motion = require(Store:WaitForChild("MotionPlayer"))
local bank = Store:WaitForChild("KoaBank")
local gui = Instance.new("ScreenGui")
gui.Name = "KoaReview"
gui.ResetOnSpawn = false
gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")

Lighting.Brightness = 1.3
Lighting.GlobalShadows = false
Lighting.Ambient = Color3.fromRGB(155,147,166)
Lighting.OutdoorAmbient = Color3.fromRGB(167,159,176)
Lighting.ClockTime = 14
Lighting.EnvironmentDiffuseScale = 0
Lighting.EnvironmentSpecularScale = 0

local catalog = {
    "A treat in sight", "Rooftop skid", "Hot egg juggling", "Sleepy hatchling", "Three bounces",
    "Stuck hammer", "Wall run to backflip", "Perfect parry", "The fake-out hatch", "The shortcut",
    "Hammer recall", "Dragon takeoff", "Four-arm combo", "Bridge rescue", "Dawn guardian", "Cinderfall"
}
local navy = Color3.fromRGB(26,21,44)
local ice = Color3.fromRGB(142,251,225)
local yellow = Color3.fromRGB(255,204,99)
local paper = Color3.fromRGB(255,248,232)
local function round(ui,r)
    local c = Instance.new("UICorner")
    c.CornerRadius = UDim.new(0,r)
    c.Parent = ui
end
local function panel(name,w,h,y)
    local panel = Instance.new("Frame")
    panel.Size = UDim2.fromOffset(w,h)
    panel.AnchorPoint = Vector2.new(.5,1)
    panel.Name = name
    panel.Position = UDim2.new(.5,0,1,y)
    panel.BackgroundColor3 = navy
    panel.BorderSizePixel = 0
    panel.Parent = gui
    round(panel,12)
    local scale = Instance.new("UIScale")
    scale.Parent = panel
    local function fit()
        scale.Scale = math.min(1, (gui.AbsoluteSize.X-16)/w, gui.AbsoluteSize.Y/460)
    end
    gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(fit)
    fit()
    return panel
end
local controls = panel("Timeline",574,60,-8)
local heading = panel("Title",376,36,-8)
heading.AnchorPoint = Vector2.new(.5,0)
heading.Position = UDim2.new(.5,0,0,6)
local function button(p,label,x,y,width,height,emphasis)
    local b = Instance.new("TextButton")
    b.Name = label
    b.Text = label
    b.Font = Enum.Font.GothamBold
    b.TextSize = 15
    b.Size = UDim2.fromOffset(width,height)
    b.Position = UDim2.fromOffset(x,y)
    b.BackgroundColor3 = emphasis or Color3.fromRGB(55,47,76)
    b.TextColor3 = emphasis and navy or paper
    b.Parent = p
    round(b,7)
    return b
end
local title = button(heading,"Loading motion",4,3,368,30)
title.BackgroundTransparency = 1
title.TextColor3 = paper
local back = button(controls,"Prev",10,10,63,40)
local toggle = button(controls,"Pause",80,10,78,40,yellow)
local step = button(controls,"+1 f",165,10,58,40)
local rate = button(controls,"1x",230,10,64,40)
local mode = button(controls,"Play all",301,10,82,40)
local indexLabel = button(controls,"Frame",390,10,103,40)
indexLabel.TextColor3 = ice
indexLabel.BackgroundTransparency = 1
local nextShot = button(controls,"Next",500,10,64,40)
local bar = Instance.new("Frame")
bar.Name = "Progress"
bar.BorderSizePixel = 0
bar.BackgroundColor3 = ice
bar.Parent = controls
local selection, playhead, playing, playlist, speed = 15, 1, true, true, 1
local active, busy, last = nil, false, nil

local function refresh()
    if not active then return end
    local camera = workspace.CurrentCamera
    local cf,vfov = active:seek(playhead)
    local resolution = camera.ViewportSize
    local aspect = math.max(resolution.X,1) / math.max(resolution.Y,1)
    camera.CameraType = Enum.CameraType.Scriptable
    camera.CFrame = cf
    camera.Focus = cf*CFrame.new(0,0,-21.5)
    camera.FieldOfView = math.min(118,math.deg(2*math.atan(math.tan(math.rad(vfov/2))*math.max(1.24,1.84/aspect))))
    local frame = math.clamp(math.floor(playhead),1,active.info.frames)
    if last~=frame then
        last = frame
        gui:SetAttribute("Frame",frame)
        indexLabel.Text = string.format("%03d / %03d",frame,active.info.frames)
        bar.Size = UDim2.fromOffset(550*frame/active.info.frames,3)
        bar.Position = UDim2.fromOffset(12,54)
    end
end

local function setPlaying(value)
    playing = value
    toggle.Text = value and "Pause" or "Play"
end

local function load(index)
    if busy then return false end
    busy = true
    selection = (index-1)%#catalog+1
    local key = string.format("%02d",selection)
    title.Text = key .. "   /   " .. catalog[selection]
    local model = Motion.load(bank:WaitForChild(key), workspace, CFrame.new(0,60,0))
    if active then active:destroy() end
    active = model
    playhead = 1
    last = nil
    gui:SetAttribute("Shot",selection)
    gui:SetAttribute("Total",active.info.frames)
    gui:SetAttribute("Parts",active.count)
    refresh()
    busy = false
    return true
end

back.Activated:Connect(function() load(selection-1) end)
nextShot.Activated:Connect(function() load(selection+1) end)
toggle.Activated:Connect(function() setPlaying(not playing) end)
rate.Activated:Connect(function()
    speed = if speed==1 then .5 elseif speed==.5 then .25 else 1
    rate.Text = tostring(speed) .. "x"
end)
mode.Activated:Connect(function()
    playlist = not playlist
    mode.Text = if playlist then "Play all" else "Loop"
end)
step.Activated:Connect(function()
    if busy or not active then return end
    setPlaying(false)
    playhead = math.floor(playhead)%active.info.frames + 1
    refresh()
end)
local function jumpBeat()
    if busy or not active then return end
    setPlaying(false)
    local target = 1
    for _,mark in active.info.markers do
        if mark[1]>playhead then target = mark[1] break end
    end
    playhead = target
    refresh()
end
title.Activated:Connect(jumpBeat)
indexLabel.Activated:Connect(jumpBeat)

-- A client-only entry point for Studio inspection. No server state is exposed.
local inspect = Instance.new("BindableFunction")
inspect.Name = "Seek"
inspect.OnInvoke = function(index,f,resume)
    assert(not busy and index>=1 and index<=#catalog, "Invalid shot or busy")
    setPlaying(false)
    if not active or selection~=index then load(index) end
    playhead = math.clamp(f,1,active.info.frames)
    refresh()
    setPlaying(resume==true)
    return active.info.id, active.info.frames, active.count, #active.parts
end
load(selection)
inspect.Parent = gui
RunService:BindToRenderStep("KoaReview",Enum.RenderPriority.Camera.Value+1,function(dt)
    if busy or not playing or not active then return end
    playhead += dt * speed * active.info.fps
    if playhead>=active.info.frames+1 then
        if playlist then
            task.defer(load,selection+1)
            playhead = 1
            return
        end
        playhead = 1+(playhead-1)%active.info.frames
    end
    refresh()
end)
