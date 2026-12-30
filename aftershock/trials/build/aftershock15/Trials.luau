-- Three columns of five numbered challenges. T toggles the selector.
local Deck=require(script.Parent:WaitForChild("MotionDeck"))
local rgb,S=Color3.fromRGB,UDim2.fromScale
local function make(parent,class,name,x,y,w,h,cap,size)
    local o=Instance.new(class)
    o.Name,o.Position,o.Size=name,S(x,y),S(w,h)
    o.BorderSizePixel=0
    o.BackgroundColor3=rgb(23,32,58)
    if class~="Frame" then
        o.Font=Enum.Font.GothamBold
        o.Text=cap
        o.TextScaled=true
        o.TextColor3=rgb(235,246,255)
        o.TextXAlignment=Enum.TextXAlignment.Left
        Instance.new("UITextSizeConstraint",o).MaxTextSize=size
    end
    if class=="TextLabel" then o.BackgroundTransparency=1
    else Instance.new("UICorner",o).CornerRadius=UDim.new(0,8) end
    o.Parent=parent
    return o
end
return function(gui,hud,selectShot,current)
    local panel=make(gui,"Frame","Trials",.026,.035,.948,.93)
    panel.Visible=false
    panel.BackgroundColor3=rgb(8,14,31)
    panel.BackgroundTransparency=.03
    local title=make(panel,"TextLabel","Title",.035,.023,.7,.078,"AFTERSHOCK     /     15 CHALLENGES",24)
    local close=make(panel,"TextButton","Close",.83,.024,.14,.076,"Close",16)
    close.TextXAlignment=Enum.TextXAlignment.Center
    local rows={}
    local ui={}
    function ui:toggle()
        panel.Visible=not panel.Visible
        hud.Visible=not panel.Visible
        for i,btn in rows do
            btn.BackgroundColor3=current()==1219+i and rgb(47,77,115) or rgb(23,32,58)
        end
    end
    function ui:open() return panel.Visible end
    close.Activated:Connect(function() ui:toggle() end)
    for j,heading in {"TIMING  /  IMPACT","MOTION  /  INTERACTION","BOSS ATTACKS"} do
        local x=.033+(j-1)*.315
        local header=make(panel,"TextLabel","Group"..j,x,.13,.294,.053,heading,15)
        header.TextColor3=rgb(147,180,209)
        for r=1,5 do
            local i=(j-1)*5+r
            local shot=Deck.get(i)
            local cell=make(panel,"TextButton","Play"..i,x,.207+.151*(r-1),.301,.132,"",1)
            local tag=make(cell,"TextLabel","Index",.041,.22,.116,.54,string.format("%02d",i),21)
            tag.TextColor3=shot.accent
            make(cell,"TextLabel","Title",.18,.105,.796,.41,shot.title,18)
            local desc=make(cell,"TextLabel","Goal",.18,.555,.79,.288,shot.style,13)
            desc.TextColor3=rgb(175,193,221)
            rows[i]=cell
            cell.Activated:Connect(function() ui:toggle() selectShot(1219+i) end)
        end
    end
    return ui
end