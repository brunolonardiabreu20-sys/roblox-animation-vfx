-- Isolated showcase only. Imports all four rounds, with no character or network state.
local rs=game:GetService("ReplicatedStorage")
local light=game:GetService("Lighting")
local F=require(rs:WaitForChild("Forge"))
local V,C,A,rgb=Vector3.new,CFrame.new,CFrame.Angles,Color3.fromRGB
local gui=Instance.new("ScreenGui")
gui.Name="Aftershock"
gui.ResetOnSpawn=false
gui.Parent=game.Players.LocalPlayer:WaitForChild("PlayerGui")
local stage=Instance.new("Folder")
stage.Name,stage.Parent="Basin",workspace
local bloom=Instance.new("BloomEffect")
bloom.Name,bloom.Size,bloom.Threshold="Glow",43,1.04
bloom.Parent=light
light.ClockTime,light.Brightness=0,1
light.Ambient,light.OutdoorAmbient=rgb(76,81,108),rgb(96,109,148)
light.EnvironmentSpecularScale=.5
light.FogColor,light.FogStart,light.FogEnd=rgb(28,28,65),41,152
local function part(cf,size,col,material)
    local p=Instance.new("Part")
    p.Anchored,p.CanCollide,p.CanQuery,p.CanTouch,p.CastShadow=true,false,false,false,false
    p.Size,p.CFrame,p.Material,p.Color=size,cf,material or Enum.Material.Slate,col
    p.Parent=stage
    return p
end
local rng=Random.new(44)
part(C(0,-1.05,0),V(128,2,128),rgb(24,32,52))
for i=-6,6 do
    for j=-7,6 do
        local tone=rng:NextInteger(48,58)
        part(C(4*i,-.42,4*j),V(3.973,.84,3.973),rgb(tone-6,tone,tone+19))
    end
end
for i=1,68 do
    local cf=F.rot(i*F.tau/68)*C(0,-2,-rng:NextNumber(42,70))
    -- Preserve the far skyline while leaving the camera's semicircle open.
    if cf.Z>0 then cf=cf+cf.Position.Unit*90 end
    part(cf*A(.23,i*.52,.32),V(9,rng:NextNumber(9,32),11),rgb(31,32,61))
end
for i=1,24 do
    local a=i*F.tau/24
    local cf=F.rot(a)*C(0,0,-33.2)
    if cf.Z>0 then cf=cf*C(0,0,-90) end
    local h=math.cos(a*3)*2.1+5
    part(cf*C(0,h/2-1,0),V(2.3,h+2,2.3),rgb(47,52,76))
    part(cf*C(0,h+.08,0),V(2.4,.115,2.4),rgb(46,76,132),Enum.Material.Neon)
    part(cf*C(0,h+.37,0),V(2.6,.42,2.6),rgb(66,66,92))
    part(cf*C(0,h+1.87,0)*F.roll(.785)*A(0,.78,0),V(.6,.6,.6),rgb(58,87,148),Enum.Material.Neon)
end
for i=1,180 do
    local r=rng:NextNumber(.045,.17)
    part(C(F.rad(i*.27,75,rng:NextNumber(7,48))),V(r,r,r),rgb(141,158,214),Enum.Material.Neon)
end
local shots={}
for _,id in {"Faultline","Undertow","Parallax","Daybreak"} do
    table.insert(shots,require(rs:WaitForChild(id)))
end
local hud=Instance.new("Frame")
hud.BackgroundTransparency,hud.Size,hud.Parent=1,UDim2.fromScale(1,1),gui
local function label(parent,cap,width,height,x,y,fontsize,button)
    local l=Instance.new(button and "TextButton" or "TextLabel")
    l.Name,l.Text=cap,cap
    l.AnchorPoint=Vector2.new(button and .5 or 0,.5)
    l.Size,l.Position=UDim2.new(width,button and -5 or 0,height,0),UDim2.fromScale(x,y)
    l.Font,l.TextScaled=Enum.Font.GothamBold,true
    local size=Instance.new("UITextSizeConstraint",l)
    size.MaxTextSize=fontsize
    l.TextColor3=rgb(251,251,255)
    l.BackgroundColor3,l.BackgroundTransparency=rgb(17,22,41),button and .08 or 1
    if button then
        Instance.new("UICorner",l).CornerRadius=UDim.new(0,8)
        local edge=Instance.new("UIStroke",l)
        edge.Color,edge.Transparency,edge.ApplyStrokeMode=rgb(133,159,208),.68,Enum.ApplyStrokeMode.Border
    else
        l.TextXAlignment=Enum.TextXAlignment.Left
        l.TextStrokeTransparency=.66
    end
    l.Parent=parent
    return l
end
local title=label(hud,"Nameplate",.35,.069,.037,.125,29)
local sub=label(hud,"Round",.4,.039,.037,.061,13)
local row=Instance.new("Frame")
row.BackgroundTransparency,row.AnchorPoint=1,Vector2.new(.5,1)
row.Size,row.Position,row.Parent=UDim2.fromScale(.95,.085),UDim2.fromScale(.5,.96),hud
local cap=Instance.new("UISizeConstraint",row)
cap.MaxSize,cap.MinSize=Vector2.new(766,44),Vector2.new(0,32)
local line=Instance.new("Frame")
line.BorderSizePixel,line.Position,line.Parent=0,UDim2.fromOffset(2,-7),row
local playing,rate,view,cycle,lite,time=true,1,1,true,false,0
local selected,shot,cast,previous
local function mount(index)
    if cast then cast:destroy() end
    selected=(index-1)%#shots+1
    shot=shots[selected]
    cast=F.new(shot.title,CFrame.identity,workspace,1227,lite)
    shot.build(cast)
    time,previous=0,nil
    title.Text=shot.title
    sub.Text=string.format("AFTERSHOCK    /    %03d",25*selected)
    sub.TextColor3=shot.accent:Lerp(Color3.new(1,1,1),.38)
    line.BackgroundColor3=sub.TextColor3
    bloom.Intensity=shot.bloom
    gui:SetAttribute("Shot",selected)
end
local names={"Front","Side","High","Orbit"}
local function control(cmd,value)
    if cmd=="Shot" then mount(value) playing=true
    elseif cmd=="Next" or cmd=="Back" then mount(selected+(cmd=="Next" and 1 or -1)) playing=true
    elseif cmd=="Pause" then playing=not playing
    elseif cmd=="Speed" then rate=rate==1 and .25 or 1
    elseif cmd=="Camera" then view=value or view%4+1
    elseif cmd=="Loop" then cycle=not cycle
    elseif cmd=="HUD" then hud.Visible=not hud.Visible
    elseif cmd=="Peak" then mount(value or selected) playing=false time=shot.peak
    elseif cmd=="Hold" then playing=false time=math.clamp(value,0,4.58)
    elseif cmd=="Quality" then
        local save=time
        lite=not lite
        mount(selected)
        time=save
    end
    gui:SetAttribute("View",names[view])
    gui:SetAttribute("Playing",playing)
    row.Pause.Text=playing and "Pause" or "Play"
    row.Speed.Text=rate==1 and "1x" or "0.25x"
    row.Camera.Text=names[view]
    row.Loop.Text=cycle and "Cycle" or "Repeat"
    row.Quality.Text=lite and "Lite" or "Full"
end
for i,name in {"Back","Pause","Next","Speed","Camera","Loop","Quality","Peak"} do
    local l=label(row,name,1/8,1,(i-.5)/8,.5,15,true)
    l.Activated:Connect(function() control(name) end)
end
local signal=Instance.new("BindableEvent")
signal.Name,signal.Parent="Control",gui
signal.Event:Connect(control)
local keys={H="HUD",Left="Back",Right="Next",P="Peak",V="Camera",Space="Pause",D="Quality",L="Loop",R="Speed"}
game:GetService("UserInputService").InputBegan:Connect(function(io,used)
    local action=keys[io.KeyCode.Name]
    if action and not used then control(action) end
end)
control("Shot",1)
game:GetService("RunService").PreRender:Connect(function(dt)
    if playing then
        time+=rate*dt
        if time>4.62 then
            if cycle and #shots>1 then mount(selected+1) else time=0 end
        end
    end
    gui:SetAttribute("Time",time)
    if previous~=time then
        cast:setRate(playing and rate or 0)
        cast:seek(time)
        previous=time
    else
        cast:setRate(playing and rate or 0)
    end
    line.Size=UDim2.new(time/4.62,-2,0,2)
    local cam=workspace.CurrentCamera
    local aspect=cam.ViewportSize.X/math.max(1,cam.ViewportSize.Y)
    local height=math.max(shot.height,37/math.max(.1,aspect))*(hud.Visible and 1.14 or 1)
    if view==2 then height*=1.2 end
    if view==3 then height=math.max(height,32.5) end
    local center=V(0,(view==3 and shot.focus*.48 or shot.focus)-(hud.Visible and .4 or 0),0)
    local yaw=({.094,.88,.33,(time-2.15)*.49})[view]
    local d=V(math.sin(yaw),view==3 and 1.85 or shot.tilt,math.cos(yaw)).Unit
    local dist=math.min(57,height/(2*math.tan(math.rad(19))))
    cam.CameraType,cam.FieldOfView=Enum.CameraType.Scriptable,math.deg(2*math.atan(height/(2*dist)))
    cam.CFrame=CFrame.lookAt(center+d*dist,center)
    cam.Focus=C(center)
end)
