local RS=game:GetService("ReplicatedStorage")
local prefs=game:GetService("GuiService")
local Canvas=require(RS:WaitForChild("Canvas"))
local Flight=require(RS:WaitForChild("Flight"))
local world,gui,title,sub,controls,aim=Canvas.new("MotionLab",Color3.fromHex("73F4FC"))
local part=Canvas.part
local C,V,A,hex=CFrame.new,Vector3.new,CFrame.Angles,Color3.fromHex
local function block(name,cf,size,color,light)
    return part(world,name,cf,size,hex(color),nil,light)
end
local function pad(x,y,d,h,color,light)
    return part(world,"Pad",C(x,y,0)*A(0,0,math.pi/2),V(h,d,d),hex(color),Enum.PartType.Cylinder,light)
end
block("Sky",C(0,2,-34),V(250,190,1),"101A36")
block("Deck",C(0,-.2,0),V(250,.4,150),"1C3050")
for j=-12,12 do
    local h=2.77+math.sin(j*43)*1.73
    block("Tower",C(j*2.38,h/2,-17-math.cos(j*5)*4),V(2.22,h,2.2),"1D2A49")
    local depth=-15.86-math.cos(j*5)*4
    if j%3==0 then
        block("Beacon",C(j*2.38,h+.45,depth-.55),V(.044,.96,.05),"384664")
        block("Pin",C(j*2.38,h+.94,depth-.55),V(.086,.086,.086),"E06759",true)
    end
    for k=1,3 do
        local x=j*2.38+(k-2)*.49
        local color=if (j+k)%5==0 then "A78770" else "425F89"
        block("Window",C(x,h-.32,depth),V(.26,.082,.032),color,true).Transparency=.5
    end
    block("Grid",C(j*2,.002,0),V(.024,.01,33),"35517C")
    block("Runway",C(j*1.32,.02,2.7),V(.46,.025,.066),"486F99",true).Transparency=.45
end
for j=1,37 do
    block("Star",C(math.sin(j*73)*25,5+math.sin(j*47)*6,-29),V(.052,.052,.052),"607CA3",true)
end
for j=-7,1 do block("Grid",C(0,.004,j*2),V(60,.01,.022),"35517C") end
local horizon=block("Horizon",C(0,.076,-6),V(60,.044,.06),"34629A",true)
local arrows={}
for s=-1,1,2 do
    for j=-1,1 do
        table.insert(arrows,block("Heading",C(j*1.32,.02,s*.36)*A(0,s*.68,0),V(1.17,.03,.13),"649BC8",true))
    end
end
local beacon=pad(-4.6,.046,3.14,.082,"49CADC",true)
pad(-4.6,.1,2.97,.075,"263858")
pad(4.03,.23,3.46,.46,"203455")
pad(4.03,.41,3.49,.07,"FFAF31",true)
pad(4.03,.49,3.42,.08,"42628A")
local shadow=pad(-4.6,.165,1.76,.02,"0A1123")
local target=Instance.new("Model",world)
target.Name="Prism"
for j=1,4 do
    local cf=A(0,0,math.pi*.5*j+math.pi*.25)*C(0,.72,0)
    part(target,"Brace",cf,V(1.46,.15,.34),hex("DA6B4E"),nil,false)
    part(target,"Shell",cf*C(0,.18,0),V(1.08,.15,.3),hex("643A73"))
end
part(target,"Gem",A(0,0,math.pi/4),V(.63,.63,.68),hex("FFB85C"),nil,false)
target.WorldPivot=C()
local bird,draw=require(RS:WaitForChild("Falcon"))(world)
local fx=require(RS:WaitForChild("Effects"))(world)
local ix, t, mark, speed, on=1,0,0,1,true
local reduced=prefs.ReducedMotionEnabled
local function restart()
    t,mark=0,0
    if reduced then mark,t=1,Flight.marks[1] end
    fx:reset()
end
local function handle(action)
    if action=="Move" then ix=ix%3+1 restart()
    elseif action=="Replay" then restart()
    elseif action=="Speed" then
        speed=speed==1 and .25 or 1
        if not reduced then mark=0 end
    elseif action=="Pose" then
        mark=mark%#Flight.marks+1
        t=Flight.marks[mark]
        fx:reset()
    elseif action=="Effects" then
        on=not on
        fx:reset(true)
    end
end
controls({"Replay","Move","Speed","Pose","Effects"}, handle)
prefs:GetPropertyChangedSignal("ReducedMotionEnabled"):Connect(function()
    reduced=prefs.ReducedMotionEnabled
    restart()
end)
restart()
local last
game:GetService("RunService").PreRender:Connect(function(dt)
    if mark==0 then
        t+=dt*speed
        if t>=Flight.duration then restart() end
    end
    local f=Flight.pose(Flight.moves[ix],t)
    local y=if f.move=="Feint" then 3.52 elseif f.move=="Perch" then 3.02 else 2.6
    aim(18.8,gui.AbsoluteSize.Y<415 and 14.2 or 11.9,V(0,y,0),.152)
    horizon.Transparency=f.move=="Perch" and 1 or .69
    beacon.Transparency=f.landing and .87 or .08
    for _,v in ipairs(arrows) do v.Transparency=f.landing and .91 or .32 end
    local base=draw(f)
    local reaction=f.hit and math.sin(math.pi*math.clamp((t-1.18)/.44,0,1)) or 0
    target:PivotTo(C(5.56+reaction*.72,2.84+reaction*.27,.5)*A(0,.12,reaction*.78))
    local desired=if f.move=="Perch" then nil else world
    if target.Parent~=desired then target.Parent=desired end
    shadow.CFrame=C(f.x, math.abs(f.x-4.03)<1.65 and .55 or .165,0)*A(0,0,math.pi*.5)
    shadow.Transparency=math.clamp(.2+f.y*.115,0,1)
    fx:draw(f,base,on,mark>0)
    gui:SetAttribute("Bursts",fx.bursts)
    local state=string.format("%s    /    %s    /    %s",string.upper(f.phase),mark>0 and ("POSE "..mark) or (speed==1 and "1x" or "0.25x"),on and "FX ON" or "FX OFF")
    if last~=state or gui:GetAttribute("Move")~=f.move then
        title.Text, sub.Text, last=f.move,state,state
        gui:SetAttribute("Phase",f.phase)
        gui:SetAttribute("Move",f.move)
        gui:SetAttribute("Mark",mark)
        gui:SetAttribute("FX",on)
        gui:SetAttribute("Speed",speed)
    end
end)
