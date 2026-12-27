local Library=require(game:GetService("ReplicatedStorage"):WaitForChild("Supernova"))
local Lighting=game:GetService("Lighting")
local gui=Instance.new("ScreenGui")
gui.Name,gui.ResetOnSpawn="Supernova",false
gui.Parent=game:GetService("Players").LocalPlayer:WaitForChild("PlayerGui")
local V,C,A=Vector3.new,CFrame.new,CFrame.Angles
local rgb=Color3.fromRGB
local stage=Instance.new("Folder")
stage.Name,stage.Parent="Observatory",workspace
Lighting.ClockTime=0
Lighting.Brightness=.6
Lighting.EnvironmentDiffuseScale=.25
Lighting.EnvironmentSpecularScale=.45
Lighting.Ambient,Lighting.OutdoorAmbient=rgb(48,58,88),rgb(66,74,100)
Lighting.FogColor,Lighting.FogStart,Lighting.FogEnd=rgb(13,16,36),36,115
for _,item in Lighting:GetChildren() do
    if item:IsA("PostEffect") or item:IsA("Atmosphere") then item:Destroy() end
end
local bloom=Instance.new("BloomEffect")
bloom.Name="Radiance"
bloom.Intensity,bloom.Size,bloom.Threshold=.62,42,1.05
bloom.Parent=Lighting
local function part(name,cf,size,col,mat)
    local p=Instance.new("Part")
    p.Name,p.CFrame,p.Size,p.Color,p.Material=name,cf,size,col,mat or Enum.Material.SmoothPlastic
    p.Anchored,p.CastShadow,p.CanQuery,p.CanTouch,p.CanCollide=true,false,false,false,false
    p.Parent=stage
    return p
end
local rng=Random.new(12)
part("Underlay",C(0,-1.05,0),V(240,2,240),rgb(16,19,37))
for x=-8,8 do
    for z=-10,6 do
        local shade=rng:NextInteger(72,87)
        part("Basalt",C(4*x,-.26,4*z),V(3.98,.52,3.98),rgb(shade-9,shade,shade+20),Enum.Material.Slate)
    end
end
for i=1,84 do
    local angle=i*math.pi/42
    local h=rng:NextNumber(1,7)
    part("Pinnacle",A(0,angle,0)*C(0,h*.39,-rng:NextNumber(46,78))*A(.1,.42,.26),
        V(rng:NextNumber(4,15),h,12),rgb(27,32,61),Enum.Material.Slate)
end

for i=1,260 do
    local r=rng:NextNumber(.035,.15)
    part("Star",C(rng:NextNumber(-85,85),rng:NextNumber(5,51),rng:NextNumber(-95,-51)),V(r,r,r),rgb(148,169,250),Enum.Material.Neon)
end
local current,fx,spec,t=0,nil,nil,0
local paused,auto,rate,angle=false,true,1,0
local hud=Instance.new("Frame")
hud.Size,hud.BackgroundTransparency,hud.Parent=UDim2.fromScale(1,1),1,gui
local function text(name,label,pos,size,max,button)
    local l=Instance.new(button and "TextButton" or "TextLabel")
    l.Name,l.Text=name,label
    l.Position,l.Size=pos,size
    l.AnchorPoint=Vector2.new(.5,.5)
    l.BackgroundTransparency=button and .18 or 1
    l.BackgroundColor3=rgb(20,22,38)
    l.TextColor3=rgb(250,249,255)
    l.TextScaled=true
    l.Font=Enum.Font.GothamBold
    l.Parent=hud
    local lim=Instance.new("UITextSizeConstraint",l)
    lim.MaxTextSize,lim.MinTextSize=max,8
    if button then
        Instance.new("UICorner",l).CornerRadius=UDim.new(0,8)
        local outline=Instance.new("UIStroke",l)
        outline.ApplyStrokeMode=Enum.ApplyStrokeMode.Border
        outline.Transparency,outline.Color=.69,rgb(129,128,156)
    end
    return l
end
local header=text("Title","",UDim2.fromScale(.5,.061),UDim2.fromScale(.74,.065),26)
local sub=text("Index","",UDim2.fromScale(.5,.118),UDim2.fromScale(.76,.034),12)
for i,l in {header,sub} do
    l.AnchorPoint=Vector2.new(0,.5)
    l.Position=UDim2.fromScale(.036,i==1 and .134 or .063)
    l.TextXAlignment=Enum.TextXAlignment.Left
    l.TextStrokeTransparency=.72
end
local row=Instance.new("Frame")
row.Name="Transport"
row.AnchorPoint,row.Position=Vector2.new(.5,1),UDim2.fromScale(.5,.96)
row.Size,row.BackgroundTransparency=UDim2.fromScale(.95,.09),1
local lim=Instance.new("UISizeConstraint",row)
lim.MaxSize,lim.MinSize=Vector2.new(655,42),Vector2.new(0,30)
row.Parent=hud
local bar=Instance.new("Frame")
bar.BorderSizePixel,bar.Size,bar.BackgroundColor3=0,UDim2.new(1,-8,0,2),rgb(47,50,72)
bar.Position,bar.Parent=UDim2.fromOffset(4,-9),row
local line=bar:Clone()
line.Position,line.Parent=UDim2.fromOffset(0,0),bar
local buttons={}
local low=false
local ready,readyIndex,lastSample
local function dropPreview()
    if ready then ready:destroy() ready,readyIndex=nil,nil end
end
local function choose(n)
    current=(n-1)%#Library.shots+1
    spec=Library.shots[current]
    bloom.Intensity=spec.bloom or .62
    if fx then fx:destroy() end
    if current==readyIndex then
        fx,ready,readyIndex=ready,nil,nil
    else
        dropPreview()
        fx=Library.new(current,nil,nil,nil,low)
    end
    lastSample=nil
    t=0
    gui:SetAttribute("Index",current)
    header.Text=spec.name
    sub.Text=string.format("S U P E R N O V A     /     %02d    OF    %02d",current,#Library.shots)
    sub.TextColor3=spec.color:Lerp(Color3.new(1,1,1),.48)
    line.BackgroundColor3=sub.TextColor3
end
local function command(cmd,n)
    if cmd=="Next" or cmd=="Back" then choose(current+(cmd=="Next" and 1 or -1)) paused=false
    elseif cmd=="Pause" then paused=not paused
    elseif cmd=="Auto" then auto=not auto dropPreview()
    elseif cmd=="Detail" then
        local saved=t
        low=not low
        dropPreview()
        choose(current)
        t=saved
    elseif cmd=="Rate" then rate=rate==1 and .25 or 1
    elseif cmd=="View" then angle=(angle+1)%4
    elseif cmd=="HUD" then hud.Visible=not hud.Visible
    elseif cmd=="Shot" then choose(n) paused=false
    elseif cmd=="Peak" then choose(n or current) paused=true t=spec.peak
    elseif cmd=="Seek" then paused=true t=math.clamp(n,0,3.8)
    elseif cmd=="Bloom" then bloom.Enabled=not bloom.Enabled end
    buttons.Detail.Text=low and "Lite" or "Full"
    buttons.Pause.Text=paused and "Play" or "Pause"
    buttons.Auto.Text=auto and "Cycle" or "Repeat"
    buttons.Rate.Text=rate==1 and "1x" or "0.25x"
    buttons.View.Text=({"Front","Side","High","Orbit"})[angle+1]
end
for i,name in {"Back","Pause","Next","Auto","Rate","View","Detail"} do
    local b=text(name,name,UDim2.fromScale((i-.5)/7,.5),UDim2.new(1/7,-6,1,0),15,true)
    b.Parent=row
    b.Activated:Connect(function() command(name) end)
    buttons[name]=b
end
local control=Instance.new("BindableEvent")
control.Name,control.Parent="Control",gui
control.Event:Connect(command)
local keys={Left="Back",Right="Next",Space="Pause",H="HUD",V="View",B="Bloom",P="Peak",R="Rate",L="Auto",D="Detail"}
game:GetService("UserInputService").InputBegan:Connect(function(input,used)
    local action=keys[input.KeyCode.Name]
    if not used and action then command(action) end
end)
command("Shot",1)
game:GetService("RunService").PreRender:Connect(function(dt)
    if not paused then
        t+=dt*rate
        if t>=3.81 then
            if auto then choose(current+1) else t=0 end
        end
    end
    fx:setRate(paused and 0 or rate)
    if t~=lastSample then fx:seek(t) lastSample=t end
    -- Prepare only the next shot, outside the render callback.
    if t>3.28 and auto and not paused and not readyIndex then
        local index=current%#Library.shots+1
        readyIndex=index
        task.defer(function()
            if readyIndex==index and not ready then ready=Library.new(index,nil,nil,nil,low) end
        end)
    end
    line.Size=UDim2.fromScale(t/3.81,1)
    local cam=workspace.CurrentCamera
    local aspect=cam.ViewportSize.X/math.max(1,cam.ViewportSize.Y)
    local h=math.max(spec.height,22/math.max(.1,aspect))*(hud.Visible and 1.06 or .91)
    local focus=V(0,spec.focus+(hud.Visible and -.43 or .26),0)
    local yaw=angle==1 and 1.13 or angle==3 and (t-1.9)*.59 or .064
    local dir=V(math.sin(yaw),angle==2 and 1.46 or spec.tilt,math.cos(yaw)).Unit
    cam.CameraType,cam.FieldOfView=Enum.CameraType.Scriptable,37
    cam.CFrame=CFrame.lookAt(focus+dir*(h/(2*math.tan(math.rad(18.5)))),focus)
    cam.Focus=C(focus)
end)
