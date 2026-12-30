-- Peak poses in a common 3D view above the arena. Nothing is pre-rendered.
local F=require(script.Parent:WaitForChild("Forge"))
local A=require(script.Parent:WaitForChild("Atlas"))
local light=game:GetService("Lighting")
local C,V=CFrame.new,Vector3.new
local Sheet={}
local function makeBackdrop()
    local p=Instance.new("Part")
    p.Name="Preview wall"
    p.Anchored,p.CanCollide,p.CanTouch,p.CanQuery,p.CastShadow=true,false,false,false,false
    p.Material=Enum.Material.Neon
    p.Color=Color3.fromRGB(10,9,30)
    p.Size=V(1400,1024,1)
    p.CFrame=C(0,1000,-396)
    p.Parent=workspace
    return p
end
function Sheet.new(cells,old)
    local entries={}
    local wall=makeBackdrop()
    local fogStart,fogEnd=light.FogStart,light.FogEnd
    light.FogStart,light.FogEnd=395,499
    for i,cell in cells do
        if cell.Visible then
            local shot=old and A.original[i] or A.sheet[i]
            local fx=F.new(shot.title,CFrame.identity,workspace,1227,true)
            shot.build(fx)
            -- The preview wall has no floor to mask the underside of a sphere.
            if not old and (i==3 or i==6 or i==7) then
                for _,l in fx.layers do
                    if l.p.Name=="Containment" or l.p.Name=="Rose glass" or l.p.Name=="Heat mirage" then
                        l.cover=0
                        local canopy=fx:layer("Canopy",F.at(C(0,.21,-.7)),0,4,.01,.13)
                        local radius=l.sphere*.5
                        for z=1,10 do
                            canopy:arc(C(),radius*(z-.5)/10,0,math.pi,
                                radius*.11,radius*.11,l.p.Color,.53,.19+.28*z/10)
                        end
                        break
                    end
                end
            end
            fx:setRate(0)
            table.insert(entries,{fx=fx,shot=shot,cell=cell,slot=i})
        end
    end
    local view=C(0,1000,0)
    local lastSize
    local board={}
    function board:draw(cam)
        cam.CameraType=Enum.CameraType.Scriptable
        cam.FieldOfView=24
        cam.CFrame=view
        cam.Focus=view*C(0,0,-135)
        if cam.ViewportSize==lastSize then return end
        lastSize=cam.ViewportSize
        for _,item in entries do
            local shot,cell=item.shot,item.cell
            local size=cell.AbsoluteSize
            if size.Y<5 then lastSize=nil; continue end
            local pixel=cell.AbsolutePosition+size*Vector2.new(.50,.422)
            local ray=cam:ScreenPointToRay(pixel.X,pixel.Y)
            local padding=old and 1.17 or ({1.32,1.02,.95,1.12,1,1.07,1.13,1.04,1.12,1.1,1.03,1.18,1.26,1.11,1.19})[item.slot]
            local span=math.max(shot.height*padding,28*size.Y/size.X)
            local depth=span*cam.ViewportSize.Y/(2*math.tan(math.rad(12))*size.Y)
            local at=view.Position+ray.Direction*depth
            local facing=CFrame.lookAt(at,view.Position)*CFrame.Angles(0,math.pi,0)
            local tilt=CFrame.lookAt(V(.094,shot.tilt,1),V(0,0,0)).Rotation:Inverse()
            item.fx.origin=facing*tilt*C(0,-shot.focus,0)
            item.fx:seek(shot.peak)
        end
    end
    function board:destroy()
        for _,i in entries do i.fx:destroy() end
        wall:Destroy()
        light.FogStart,light.FogEnd=fogStart,fogEnd
    end
    return board
end
return Sheet
