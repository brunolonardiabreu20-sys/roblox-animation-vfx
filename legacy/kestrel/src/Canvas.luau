-- A fixed presentation camera and a responsive row of controls.
local Canvas = {}
local V, C, rgb = Vector3.new, CFrame.new, Color3.fromRGB
function Canvas.part(parent, name, cf, size, color, shape, neon)
    local p = Instance.new("Part")
    p.Name = name
    p.Anchored = true
    p.CanCollide, p.CanTouch, p.CanQuery = false, false, false
    p.CastShadow = false
    p.Size, p.Color, p.CFrame = size, color, cf
    p.Shape = shape or Enum.PartType.Block
    p.Material = neon and Enum.Material.Neon or Enum.Material.SmoothPlastic
    p.Parent = parent
    return p
end
function Canvas.new(name, accent)
    local lighting = game:GetService("Lighting")
    lighting.ClockTime, lighting.Brightness = 10, 1.7
    lighting.Ambient, lighting.OutdoorAmbient = rgb(137,136,167), rgb(159,164,189)
    local world = Instance.new("Folder")
    world.Name, world.Parent = name, workspace
    local gui = Instance.new("ScreenGui")
    gui.Name, gui.ResetOnSpawn = name, false
    gui.Parent = game:GetService("Players").LocalPlayer:WaitForChild("PlayerGui")
    local function label(text, pos, size, fontSize, color, button)
        local el = Instance.new(button and "TextButton" or "TextLabel")
        el.AnchorPoint = Vector2.new(.5,.5)
        el.BackgroundTransparency = button and 0 or 1
        el.BackgroundColor3 = rgb(36,48,78)
        el.Position, el.Size = pos, size
        el.Text, el.TextColor3 = text, color
        el.Font = Enum.Font.GothamBold
        el.TextScaled = true
        local limit = Instance.new("UITextSizeConstraint")
        limit.MinTextSize, limit.MaxTextSize, limit.Parent = 8, fontSize, el
        el.Parent = gui
        return el
    end
    local headline = label("", UDim2.fromScale(.5,.105), UDim2.fromScale(.87,.084), 33, rgb(248,251,255))
    local caption = label("", UDim2.fromScale(.5,.18), UDim2.fromScale(.95,.041), 15, accent)
    local function controls(list, callback)
        local row = Instance.new("Frame")
        row.AnchorPoint, row.Position = Vector2.new(.5,1), UDim2.fromScale(.5,.966)
        row.Size, row.BackgroundTransparency = UDim2.fromScale(.95,.105), 1
        local limit = Instance.new("UISizeConstraint")
        limit.MaxSize, limit.Parent = Vector2.new(660,48), row
        limit.MinSize = Vector2.new(0,36)
        row.Name, row.Parent = "Controls", gui
        for i, text in ipairs(list) do
            local el = label(text, UDim2.fromScale((i-.5)/#list,.5), UDim2.new(1/#list,-5,1,0), 15, rgb(241,249,255), true)
            el.Name, el.Parent = text, row
            Instance.new("UICorner",el).CornerRadius = UDim.new(0,10)
            local padding = Instance.new("UIPadding",el)
            padding.PaddingLeft, padding.PaddingRight = UDim.new(.07,0), UDim.new(.07,0)
            if i == 1 then el.BackgroundColor3, el.TextColor3 = accent, rgb(16,28,49) end
            el.Activated:Connect(function() callback(text) end)
        end
        local signal = Instance.new("BindableEvent")
        signal.Name, signal.Parent = "Control", gui
        signal.Event:Connect(callback)
    end
    local function aim(width, height, center, slope)
        local cam = workspace.CurrentCamera
        local size = cam.ViewportSize
        local d = math.max(height, width * size.Y / math.max(1,size.X)) / (2 * math.tan(math.rad(16)))
        cam.CameraType, cam.FieldOfView = Enum.CameraType.Scriptable, 32
        cam.CFrame = CFrame.lookAt(center + V(0,slope,1).Unit*d, center)
        cam.Focus = C(center)
    end
    return world, gui, headline, caption, controls, aim
end
return Canvas
