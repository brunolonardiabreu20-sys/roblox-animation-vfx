-- A visual index and a four-part preset picker with immediate playback.
local rs=script.Parent
local Atlas=require(rs:WaitForChild("Atlas"))
local Sheet=require(rs:WaitForChild("Sheet"))
local rgb,S=Color3.fromRGB,UDim2.fromScale
local ice,white,muted=rgb(121,224,255),rgb(246,248,255),rgb(177,189,221)
local dark,base,edge=rgb(10,12,30),rgb(27,34,62),rgb(80,92,143)
local violet=rgb(161,152,255)
local function frame(parent,name,x,y,w,h,col)
    local f=Instance.new("Frame")
    f.Name,f.Position,f.Size=name,S(x,y),S(w,h)
    f.BorderSizePixel=0
    f.BackgroundTransparency=col and 0 or 1
    f.BackgroundColor3=col or base
    f.Parent=parent
    return f
end
local function style(b,radius)
    Instance.new("UICorner",b).CornerRadius=UDim.new(0,radius or 9)
    local line=Instance.new("UIStroke")
    line.Thickness,line.Color,line.Transparency=1,edge,.41
    line.ApplyStrokeMode=Enum.ApplyStrokeMode.Border
    line.Parent=b
end
local function label(parent,name,text,x,y,w,h,sz,col,kind)
    local b=Instance.new(kind or "TextLabel")
    b.Name,b.Text,b.Position,b.Size=name,text,S(x,y),S(w,h)
    b.TextScaled,b.Font,b.TextColor3=true,Enum.Font.GothamBold,col or white
    b.BackgroundColor3,b.BackgroundTransparency=base,kind and 0 or 1
    b.BorderSizePixel=0
    local cap=Instance.new("UITextSizeConstraint",b)
    cap.MaxTextSize=sz
    if kind then style(b) end
    b.Parent=parent
    return b
end
local function button(parent,name,text,x,y,w,h,fn,sz)
    local b=label(parent,name,text,x,y,w,h,sz or 15,white,"TextButton")
    b.Activated:Connect(fn)
    return b
end
local function active(b,on,color)
    b.BackgroundColor3=on and (color or ice) or base
    b.TextColor3=on and dark or white
end

return function(gui,hud,action,get)
    local ui={}
    local board
    local screen=frame(gui,"Index",0,0,1,1)
    local picker=frame(gui,"Picker",0,0,1,1)
    local list=frame(screen,"Gallery",.025,.136,.95,.853)
    local controls=frame(picker,"Dock",.5,.994,.97,.397,dark)
    controls.AnchorPoint=Vector2.new(.5,1)
    Instance.new("UISizeConstraint",controls).MaxSize=Vector2.new(924,260)
    style(controls,14)
    screen.Visible,picker.Visible=false,false
    local f,s,m,p=1,1,1,1
    local cells={}
    local choose=false
    local oldPage=false
    local preview=label(picker,"PresetTitle","",.037,.032,.58,.094,22,white)
    preview.TextXAlignment=Enum.TextXAlignment.Left
    local info=label(picker,"PresetInfo","",.037,.123,.51,.061,13,ice)
    info.TextXAlignment=Enum.TextXAlignment.Left
    local input=label(controls,"ID","",0,0,0,0,16,ice,"TextBox")
    input.Position,input.Size=S(.596,.058),S(.102,.181)
    input.PlaceholderText="1–1200"
    input.ClearTextOnFocus=true
    input.BackgroundColor3=rgb(7,10,25)
    local previous={}
    local familyButton
    local function clear()
        if board then board:destroy() board=nil end
        screen.Visible,picker.Visible,hud.Visible=false,false,true
    end
    local function mix(play)
        local id=Atlas.id(f,s,m,p)
        local shot=Atlas.get(id+19)
        input.Text=tostring(id)
        input.TextColor3=ice
        familyButton.Text=string.format("%02d    %s",f,shot.title)
        preview.Text=string.format("P%04d    /    %s",id,shot.title)
        info.Text=shot.style
        info.TextColor3=shot.accent
        for k,items in previous do
            local value=({s,m,p})[k]
            for i,b in items do
                active(b,i==value,k==3 and Atlas.swatches[i] or (k==1 and ice or violet))
            end
        end
        if play then action("Shot",id+19) end
    end
    function ui:remix(keep)
        clear()
        if not keep then
            local index=get()
            if index>19 then f,s,m,p=Atlas.decode(index-19)
            elseif index>4 then f=index-4 end
        end
        hud.Visible,picker.Visible=false,true
        mix(true)
    end
    local function selectTile(i)
        clear()
        if choose then f=i ui:remix(true)
        else action("Shot",oldPage and i or i+4) end
    end
    for j=1,15 do
        local tile=button(list,"FX"..j,"",0,0,0,0,function() selectTile(j) end)
        tile.BackgroundTransparency=1
        tile.UIStroke.Transparency=.81
        tile.MouseEnter:Connect(function() tile.UIStroke.Color=ice tile.UIStroke.Transparency=.14 end)
        tile.MouseLeave:Connect(function() tile.UIStroke.Color=edge tile.UIStroke.Transparency=.81 end)
        label(tile,"Tag","",.018,.039,.156,.111,13,ice)
        local name=label(tile,"Caption","",.02,.786,.96,.174,16,white)
        name.TextStrokeTransparency=.4
        cells[j]=tile
    end
    local function arrange()
        local cols=oldPage and 2 or (list.AbsoluteSize.X>list.AbsoluteSize.Y and 5 or 3)
        local rows=oldPage and 2 or 15/cols
        for i,tile in cells do
            tile.Visible=not oldPage or i<=4
            if tile.Visible then
                local shot=oldPage and Atlas.original[i] or Atlas.sheet[i]
                tile.Position=S(((i-1)%cols+.021)/cols,(math.floor((i-1)/cols)+.026)/rows)
                tile.Size=S(.958/cols,.948/rows)
                tile.Tag.Text=string.format("%02d",i)
                tile.Tag.TextColor3=shot.accent:Lerp(white,.34)
                tile.Caption.Text=shot.title
            end
        end
    end
    list:GetPropertyChangedSignal("AbsoluteSize"):Connect(arrange)
    local header=frame(screen,"Header",.029,.017,.942,.096)
    local heading=label(header,"Heading","",0,0,.373,1,20,white)
    heading.TextXAlignment=Enum.TextXAlignment.Left
    local tabs={}
    function ui:gallery(old,selecting)
        clear()
        oldPage,choose=old==true,selecting==true
        heading.Text=choose and "CHOOSE AN EFFECT" or "AFTERSHOCK   /   ATLAS"
        hud.Visible,screen.Visible=false,true
        tabs[2].Visible=not choose
        active(tabs[1],not oldPage)
        active(tabs[2],oldPage)
        arrange()
        board=Sheet.new(cells,oldPage)
    end
    function ui:close()
        local wasSelecting=choose and screen.Visible
        clear()
        if wasSelecting then ui:remix(true) end
    end
    tabs[1]=button(header,"Sheet","Effects  ·  15",.39,.12,.16,.76,function() ui:gallery(false,choose) end)
    tabs[2]=button(header,"Classics","Originals  ·  4",.563,.12,.16,.76,function() ui:gallery(true) end)
    button(header,"Presets","Presets  ·  1,200",.736,.12,.165,.76,function() ui:remix(choose) end)
    button(header,"Close","Close",.914,.12,.086,.76,function() ui:close() end)
    local strip=frame(hud,"Quick",.638,.041,.334,.078)
    Instance.new("UISizeConstraint",strip).MaxSize=Vector2.new(420,41)
    local index=button(strip,"Browse","Effects",0,0,.32,1,function() ui:gallery() end)
    active(index,true)
    button(strip,"Presets","Presets",.338,0,.32,1,function() ui:remix() end)
    local function surprise()
        f,s,m,p=Atlas.decode(math.random(1,1200))
        if picker.Visible then mix(true) else action("Shot",19+Atlas.id(f,s,m,p)) end
    end
    button(strip,"Random","Shuffle",.677,0,.323,1,surprise)
    local function jump()
        local id=tonumber(input.Text:match("^%s*[Pp]?(%d+)%s*$"))
        if not id or id<1 or id>1200 then
            input.Text,input.TextColor3="1–1200",rgb(255,144,129)
            return
        end
        f,s,m,p=Atlas.decode(id)
        mix(true)
    end
    input.FocusLost:Connect(function(enter) if enter then jump() end end)
    local function cycle(d)
        f=(f-1+d)%15+1
        mix(true)
    end
    button(controls,"Prev","<",.016,.058,.059,.181,function() cycle(-1) end,18)
    familyButton=button(controls,"Family","",.085,.058,.309,.181,function() ui:gallery(false,true) end)
    button(controls,"Next",">",.404,.058,.059,.181,function() cycle(1) end,18)
    label(controls,"Hint","ID",.505,.064,.082,.16,14,muted)
    button(controls,"Go","Go",.71,.058,.078,.181,jump)
    button(controls,"Random","Shuffle",.8,.058,.183,.181,surprise)
    for k,group in {Atlas.shapes,Atlas.motions,Atlas.palettes} do
        local y=.282+.239*(k-1)
        local tag=label(controls,"Axis"..k,({"SHAPE","MOTION","COLOR"})[k],.026,y,.123,.187,12,muted)
        tag.TextXAlignment=Enum.TextXAlignment.Left
        previous[k]={}
        for j,name in group do
            local w=.84/#group
            local b=button(controls,"Option"..k.."_"..j,name,.153+w*(j-1),y,w-.011,.187,function()
                if k==1 then s=j elseif k==2 then m=j else p=j end
                mix(true)
            end,14)
            previous[k][j]=b
        end
    end
    local previewNav=frame(picker,"Actions",.682,.035,.287,.079)
    Instance.new("UISizeConstraint",previewNav).MaxSize=Vector2.new(365,43)
    button(previewNav,"Peak","Peak",0,0,.32,1,function() action("Peak") end)
    button(previewNav,"Replay","Replay",.34,0,.32,1,function() action("Shot",get()) end)
    active(button(previewNav,"Use","Use",.68,0,.32,1,function() clear(); action("Shot",get()) end),true)
    function ui:board(cam)
        if board then board:draw(cam) return true end
        return false
    end
    function ui:picking() return picker.Visible end
    function ui:isOpen() return screen.Visible or picker.Visible end
    function ui:advance(d)
        f,s,m,p=Atlas.decode((Atlas.id(f,s,m,p)-1+d)%1200+1)
        mix(true)
    end
    return ui
end
