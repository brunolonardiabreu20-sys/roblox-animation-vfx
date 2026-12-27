local R=game:GetService("ReplicatedStorage")
local player=game:GetService("Players").LocalPlayer
local V,C,hex=Vector3.new,CFrame.new,Color3.fromHex
local world=Instance.new("Folder")
world.Name="SableDemo"
world.Parent=workspace
local Motion=require(R:WaitForChild("Choreography"))
local Ronin=require(R:WaitForChild("Ronin"))
local stage=require(R:WaitForChild("Theatre"))(world)
local draw=Ronin.new(world)
local edge=require(R:WaitForChild("Edge"))(world)
local effects=true
local gui=Instance.new("ScreenGui")
gui.Name="Sable"
gui.ResetOnSpawn=false
gui.Parent=player:WaitForChild("PlayerGui")
local command=Instance.new("BindableEvent")
command.Name="Control"
command.Parent=gui
local t,speed,paused,angle=0,1,false,1
local views={"Hero","Side","Front","Orbit"}
local function control(action,value)
    if action=="Pause" then paused=not paused
    elseif action=="View" then angle=value or angle%4+1
    elseif action=="Slow" then speed=speed==1 and .25 or 1
    elseif action=="Frame" then t=value%Motion.frames paused=true
    elseif action=="Play" then t=value or 0 paused=false
    elseif action=="FX" then effects=not effects
    elseif action=="HUD" then gui.Enabled=not gui.Enabled
    elseif action=="Step" then t=(math.floor(t+.0001)+value)%Motion.frames paused=true
    end
end
command.Event:Connect(control)
local bar=Instance.new("Frame")
bar.AnchorPoint=Vector2.new(.5,1)
bar.Position=UDim2.new(.5,0,1,-12)
bar.Size=UDim2.fromOffset(582,66)
bar.BackgroundColor3=hex("10132b")
bar.BorderSizePixel=0
bar.Parent=gui
local scale=Instance.new("UIScale",bar)
Instance.new("UICorner",bar).CornerRadius=UDim.new(0,12)
local function button(x,w,s,fn)
    local b=Instance.new("TextButton")
    b.Text=s
    b.Font=Enum.Font.GothamBold
    b.TextSize=14
    b.BackgroundColor3=hex("292e4f")
    b.TextColor3=hex("f0f0ff")
    b.Size=UDim2.fromOffset(w,40)
    b.Position=UDim2.fromOffset(x,10)
    b.Parent=bar
    Instance.new("UICorner",b)
    b.Activated:Connect(fn)
    return b
end
local stamp=button(10,85,"SABLE",function() control("Play") end)
local fxButton=button(99,45,'VFX',function() control('FX') end)
stamp.BackgroundTransparency=1
stamp.TextColor3=hex("5bfbff")
button(150,48,"-1",function() control("Step",-1) end)
local pause=button(204,78,"Pause",function() control("Pause") end)
button(288,48,"+1",function() control("Step",1) end)
local rate=button(342,64,"1x",function() control("Slow") end)
local camera=button(412,80,"Hero",function() control("View") end)
button(498,74,"Hits",function()
    for _,f in Motion.hits do if t<f-.001 then control("Frame",f) return end end
    control("Frame",Motion.hits[1])
end)
local line=Instance.new("Frame")
line.BackgroundColor3=hex("51eefe")
line.BorderSizePixel=0
line.Position=UDim2.fromOffset(14,56)
line.Parent=bar
for _,f in Motion.hits do
    local mark=Instance.new("Frame")
    mark.BackgroundColor3=hex("ffb253")
    mark.Position=UDim2.fromOffset(14+554*f/Motion.frames,53)
    mark.Size=UDim2.fromOffset(3,9)
    mark.BorderSizePixel=0
    mark.Parent=bar
end
game:GetService("RunService").PreRender:Connect(function(dt)
    if not paused then t=(t+dt*30*speed)%Motion.frames end
    local p=draw(t,CFrame.identity)
    stage(p)
    edge(t,p,effects)
    local cam=workspace.CurrentCamera
    local w,h=cam.ViewportSize.X,cam.ViewportSize.Y
    scale.Scale=math.clamp(math.min((w-32)/582,h/625),.48,1.12)
    local theta=({.40,.0,1.46,(t/Motion.frames)*math.pi*2})[angle]
    local focus=V(.76,3.36+.73*math.max(0,math.cos((t-45)*math.pi/24))^2*(t>33 and t<57 and 1 or 0),0)
    local height=math.max(13.05,16*h/math.max(1,w))
    local dir=V(math.sin(theta),.11,math.cos(theta)).Unit
    cam.CameraType,cam.FieldOfView=Enum.CameraType.Scriptable,34
    cam.CFrame=CFrame.lookAt(focus+dir*(height/(2*math.tan(math.rad(17)))),focus)
    cam.Focus=C(focus)
    stamp.Text=string.format("F  %03d",math.floor(t))
    line.Size=UDim2.fromOffset(554*t/Motion.frames,3)
    fxButton.TextColor3=effects and hex("51eefe") or hex("9c97b4")
    pause.Text=paused and "Play" or "Pause"
    rate.Text=speed==1 and "1x" or "0.25x"
    camera.Text=views[angle]
    gui:SetAttribute("Frame",t)
end)
