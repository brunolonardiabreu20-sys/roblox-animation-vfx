local R=game:GetService("ReplicatedStorage")
local Actor=require(R:WaitForChild("Actor"))
local Arena=require(R:WaitForChild("Arena"))
local V,C,hex=Vector3.new,CFrame.new,Color3.fromHex
local list={"Vault","Counter","Volley","Leviathan"}
local shots={}
for _,name in list do table.insert(shots,require(R:WaitForChild(name))) end
local gui=Instance.new("ScreenGui")
gui.Name="Kinetic"
gui.ResetOnSpawn=false
gui.Parent=game.Players.LocalPlayer:WaitForChild("PlayerGui")
local function button(parent,x,w,label,fn)
    local b=Instance.new("TextButton")
    b.Size=UDim2.fromOffset(w,42)
    b.Position=UDim2.fromOffset(x,0)
    b.BackgroundColor3=hex("15162d")
    b.TextColor3=hex("f3f5ff")
    b.Font,b.TextSize=Enum.Font.GothamBold,15
    b.Text=label
    b.AutoButtonColor=true
    Instance.new("UICorner",b).CornerRadius=UDim.new(0,8)
    b.Parent=parent
    b.Activated:Connect(fn)
    return b
end
local frame=Instance.new("Frame")
frame.Size=UDim2.fromOffset(592,42)
frame.AnchorPoint=Vector2.new(.5,1)
frame.Position=UDim2.new(.5,0,1,-14)
frame.BackgroundTransparency=1
frame.Parent=gui
local scale=Instance.new("UIScale",frame)
local title=Instance.new("TextLabel")
title.Position=UDim2.new(.045,0,.055,0)
title.Size=UDim2.new(.6,0,.052,0)
title.TextXAlignment=Enum.TextXAlignment.Left
title.TextColor3=hex("ffffff")
title.TextStrokeTransparency=.68
title.BackgroundTransparency=1
title.Font=Enum.Font.GothamBlack
title.TextScaled=true
title.Parent=gui
local lim=Instance.new("UITextSizeConstraint",title)
lim.MaxTextSize=28
local subtitle=title:Clone()
subtitle.Size=UDim2.new(.5,0,.033,0)
subtitle.Position=UDim2.new(.045,0,.112,0)
subtitle.Font=Enum.Font.GothamBold
subtitle:FindFirstChildOfClass("UITextSizeConstraint").MaxTextSize=15
subtitle.Parent=gui
local shot,world,actors,paint,index,f,paused
local view,speed,cycle=1,1,true
local function choose(i)
    if world then world:Destroy() end
    world=Instance.new("Folder")
    world.Name="KineticStage"
    world.Parent=workspace
    index=(i-1)%#shots+1
    shot=shots[index]
    f,paused=0,false
    actors={}
    for j=1,shot.count or 1 do actors[j]=Actor.new(world,j==2) end
    paint=Arena.make(world,index,shot)
    title.Text=string.format("%02d   /   %s",index,shot.name)
    subtitle.Text=shot.caption
    subtitle.TextColor3=hex(shot.color)
    gui:SetAttribute("Shot",index)
end
local function control(cmd,x)
    if cmd=="Shot" then choose(x)
    elseif cmd=="Frame" then f=x%shot.length paused=true
    elseif cmd=="Play" then f=x or 0 paused=false
    elseif cmd=="HUD" then gui.Enabled=x
    elseif cmd=="View" then view=x or view%4+1
    elseif cmd=="Speed" then speed=x or (speed==1 and .25 or 1)
    elseif cmd=="Auto" then cycle=not cycle
    elseif cmd=="Pause" then paused=not paused
    elseif cmd=="Pose" then
        paused=true
        for _,t in shot.poses do if f<t-.001 then f=t return end end
        f=shot.poses[1]
    end
end
local ev=Instance.new("BindableEvent")
ev.Name="Control"
ev.Parent=gui
ev.Event:Connect(control)
button(frame,0,58,"Prev",function() choose(index-1) end)
local pause=button(frame,64,74,"Pause",function() control("Pause") end)
button(frame,144,58,"Next",function() choose(index+1) end)
local rate=button(frame,208,68,"1x",function() control("Speed") end)
local angle=button(frame,282,80,"Hero",function() control("View") end)
local loop=button(frame,368,76,"Cycle",function() control("Auto") end)
button(frame,450,75,"Pose",function() control("Pose") end)
local number=button(frame,531,61,"000",function() control("Play",0) end)
local line=Instance.new("Frame",frame)
line.Position=UDim2.fromOffset(2,-7)
line.BorderSizePixel=0
choose(1)
game:GetService("RunService").PreRender:Connect(function(dt)
    if not paused then
        f+=dt*30*speed
        if f>=shot.length then choose(cycle and index+1 or index) end
    end
    local states,focus,height=shot.sample(f)
    local poses={}
    for i,s in states do poses[i]=actors[i](s) end
    paint(f,states,poses)
    local cam=workspace.CurrentCamera
    local w,h=cam.ViewportSize.X,cam.ViewportSize.Y
    local a=({shot.angle or .26,0,1.45,f/shot.length*6.283})[view]
    local dir=V(math.sin(a),view==4 and .47 or .135,math.cos(a)).Unit
    local span=math.max(height,(shot.width or 17)*h/math.max(1,w))
    cam.CameraType,cam.FieldOfView=Enum.CameraType.Scriptable,34
    cam.CFrame=CFrame.lookAt(focus+dir*(span/(2*math.tan(math.rad(17)))),focus)
    cam.Focus=C(focus)
    scale.Scale=math.clamp(math.min((w-24)/592,h/460),.45,1.13)
    pause.Text=paused and "Play" or "Pause"
    number.Text=string.format("%03d",math.floor(f))
    number.TextColor3=subtitle.TextColor3
    rate.Text=speed==1 and "1x" or "0.25x"
    angle.Text=({"Hero","Side","Front","Orbit"})[view]
    loop.Text=cycle and "Cycle" or "Repeat"
    line.Size=UDim2.fromOffset(588*f/shot.length,3)
    line.BackgroundColor3=subtitle.TextColor3
    gui:SetAttribute("Frame",f)
end)
