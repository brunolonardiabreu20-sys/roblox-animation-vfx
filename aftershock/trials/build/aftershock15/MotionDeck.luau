-- Baked motion in a local, seekable player. Time and all state belong to a single cast.
local bank=script.Parent:WaitForChild("MotionBank")
local http=game:GetService("HttpService")
local codec=game:GetService("EncodingService")
local assets=game:GetService("AssetService")
local V,C,A=Vector3.new,CFrame.new,CFrame.Angles
local read,byte=buffer.readi16,buffer.readu8
local unit=1.35
local Deck={list=http:JSONDecode(bank:WaitForChild("Index").Value),shapes={},meshes={}}
local function template(g)
    local mesh=assert(assets:CreateEditableMesh())
    local ids={}
    for j,v in g[2] do ids[j]=mesh:AddVertex(V(v[1],v[2],v[3])) end
    for _,t in g[3] do
        local face=mesh:AddTriangle(ids[t[1]],ids[t[2]],ids[t[3]])
        if g[1]~="ball" then
            local normal=mesh:AddNormal()
            mesh:SetFaceNormals(face,{normal,normal,normal})
        end
    end
    local result,immutable=assets:CreateDataModelContentAsync(Content.fromObject(mesh))
    mesh:Destroy()
    assert(result==Enum.CreateContentResult.Success,tostring(result))
    local p=assets:CreateMeshPartAsync(immutable,{CollisionFidelity=Enum.CollisionFidelity.Box})
    p.Name=g[1]
    table.insert(Deck.meshes,immutable)
    return p
end
local geometry=http:JSONDecode(bank:WaitForChild("Solids").Value)
for k,g in geometry do
    local ok,part=pcall(template,g)
    if ok then Deck.shapes[k]=part
    else
        if not Deck.fallback then warn("Aftershock fallback geometry",part) end
        Deck.fallback=true
    end
end
function Deck.get(i)
    local m=assert(Deck.list[i])
    local tilt,focus=.375,2.67
    if i==4 or i==7 or i==14 then tilt,focus=.7,i==4 and 1.7 or 2.31 end
    if i==8 then tilt,focus=.067,3.17 end
    if i==12 or i==13 then focus=3.32 end
    if i==15 then tilt,focus=.86,3.25 end
    local h=i==15 and 13 or ((i==8 or i==12 or i==13) and 12 or 11.4)
    return {title=m.title,style=m.test,accent=Color3.fromHex(m.accent),peak=m.peak/24,
        bloom=i==15 and .095 or .17,focus=focus*unit,tilt=tilt,height=h*unit,trial=i}
end
local function load(i)
    local folder=bank:WaitForChild("Clip"..i)
    local pieces={}
    for j=1,Deck.list[i].chunks do pieces[j]=folder:WaitForChild(tostring(j)).Value end
    local b=codec:Base64Decode(buffer.fromstring(table.concat(pieces)))
    assert(buffer.len(b)==Deck.list[i].bytes,"Incomplete motion data")
    return b
end
local function sample(b,k)
    local x,y,z=read(b,k+1),read(b,k+3),read(b,k+5)
    local q=1/32760
    local cf=C(x*unit/800,z*unit/800,-y*unit/800,read(b,k+15)*q,read(b,k+19)*q,-read(b,k+17)*q,read(b,k+13)*q)
    return cf,V(read(b,k+7),read(b,k+11),read(b,k+9))*(unit/800)
end
local function part(kind)
    local source=Deck.shapes[kind]
    if source then return source:Clone(),nil,source.Size end
    local p=Instance.new(kind==5 and "WedgePart" or "Part")
    local rot
    if kind==5 then rot=A(0,math.pi,0)
    elseif kind==4 then p.Shape=Enum.PartType.Cylinder rot=A(0,0,math.pi/2)
    elseif kind==2 then p.Shape=Enum.PartType.Ball
    elseif kind==3 or kind==6 or kind==7 then rot=A(0,math.pi/4,0) end
    return p,rot,Vector3.one
end
function Deck.new(i,lite)
    local b=load(i)
    local root=Instance.new("Folder")
    root.Name="Trial_"..i
    root:SetAttribute("Lite",lite)
    local cast={folder=root,tracks={},data=b}
    local k=0
    while k<buffer.len(b) do
        local kind,g,keep,n=byte(b,k)+1,byte(b,k+1)/32,byte(b,k+2)==1,byte(b,k+3)
        local name=buffer.readstring(b,k+4,n)
        k+=4+n
        local col=Color3.fromRGB(byte(b,k),byte(b,k+1),byte(b,k+2))
        local count=byte(b,k+3)
        k+=4
        local spans={}
        for j=1,count do
            local size=byte(b,k)
            k+=1
            local stop=k+(size-1)*21
            spans[j]={start=byte(b,k),finish=byte(b,stop),first=k,last=stop}
            k+=size*21
        end
        if not lite or keep then
            local p,rot,ratio=part(kind)
            p.Name=name
            p.Anchored,p.CanCollide,p.CanTouch,p.CanQuery,p.CastShadow=true,false,false,false,false
            p.Material=g>.1 and Enum.Material.Neon or Enum.Material.SmoothPlastic
            p.Color=g>.1 and col:Lerp(Color3.new(),i==15 and .18 or .13) or col
            p.Transparency=1
            p.Parent=root
            table.insert(cast.tracks,{p=p,spans=spans,rot=rot,ratio=ratio,swap=rot~=nil and kind==4})
        end
    end
    assert(k==buffer.len(b) and #cast.tracks==(lite and Deck.list[i].lite or Deck.list[i].full))
    function cast:seek(seconds)
        local t=math.clamp(seconds*24,0,120)
        for _,o in self.tracks do
            local active=nil
            for _,s in o.spans do
                if t>=s.start and t<s.finish+1 then active=s break end
            end
            local p=o.p
            if not active then
                if o.visible then p.Transparency=1 o.visible=false end
                continue
            end
            if not o.visible then p.Transparency=0 o.visible=true end
            local j=o.key or active.first
            if j<active.first or j>active.last or byte(b,j)>t then j=active.first end
            while j<active.last and byte(b,j+21)<=t do j+=21 end
            if j~=o.key then
                o.key=j
                o.c0,o.s0=sample(b,j)
                if j<active.last then o.c1,o.s1=sample(b,j+21) end
            elseif j==active.last or (active.last==active.first+21 and o.c0==o.c1 and o.s0==o.s1) then
                continue
            end
            local cf,sz=o.c0,o.s0
            if j<active.last then
                local a=(t-byte(b,j))/(byte(b,j+21)-byte(b,j))
                cf=cf:Lerp(o.c1,a)
                sz=sz:Lerp(o.s1,a)
            end
            if o.rot then cf*=o.rot end
            if o.swap then sz=V(sz.Y,sz.X,sz.Z) end
            sz=sz*o.ratio
            if o.lastSize~=sz then p.Size=sz:Max(V(.002,.002,.002)) o.lastSize=sz end
            p.CFrame=cf
        end
    end
    function cast:setRate(_) end
    function cast:destroy()
        self.folder:Destroy()
        table.clear(self.tracks)
        self.data=nil
    end
    cast:seek(0)
    root.Parent=workspace
    return cast
end
return Deck