-- Original casts 1..4, the reference sheet 5..19, and 19 + a public preset ID.
local rs=script.Parent
local F=require(rs:WaitForChild("Forge"))
local C,A,V,rgb=CFrame.new,CFrame.Angles,Vector3.new,Color3.fromRGB
local X,Y,Z,O=Vector3.xAxis,Vector3.yAxis,Vector3.zAxis,Vector3.zero
local cos,sin=math.cos,math.sin
local Atlas={}
local original,sheet={},{}
for i,name in {"Faultline","Undertow","Parallax","Daybreak"} do
    original[i]=require(rs:WaitForChild(name))
end
for _,name in {"Strikes","Bolts","Spheres","Specters"} do
    for index,effect in require(rs:WaitForChild(name)) do
        assert(not sheet[index],"Duplicate reference")
        sheet[index]=effect
    end
end
for i=1,15 do assert(sheet[i],"Missing reference "..i) end

Atlas.shapes={"Sigil","Double helix","Shards","Lotus","Talons"}
Atlas.motions={"Spin","Heartbeat","Pendulum","Vortex"}
Atlas.palettes={"Glacier","Ember","Orchid","Jade"}
Atlas.swatches={rgb(46,210,255),rgb(255,112,36),rgb(206,103,255),rgb(71,244,137)}
Atlas.sheet=sheet
Atlas.original=original
function Atlas.id(f,s,m,p)
    assert(f>=1 and f<=15 and s>=1 and s<=5 and m>=1 and m<=4 and p>=1 and p<=4)
    return (f-1)*80+(s-1)*16+(m-1)*4+p
end
function Atlas.decode(id)
    assert(id%1==0 and id>=1 and id<=1200,"Preset must be 1 to 1200")
    local i=id-1
    return math.floor(i/80)+1,math.floor(i/16)%5+1,math.floor(i/4)%4+1,i%4+1
end

-- Preserve value contrast, including the deep shadows and white cores of the sheet.
local function tint(fx,p)
    local cache,sequences={},{}
    local master=Atlas.swatches[p]:ToHSV()
    local function convert(col)
        if cache[col] then return cache[col] end
        local h,s,v=col:ToHSV()
        local value=col
        if v>.066 and s>.064 then
            local hue=master+.092*sin((h-.3)*F.tau)
            value=Color3.fromHSV(hue%1,math.min(.98,s*.96+.039),v)
        end
        cache[col]=value
        return value
    end
    local function recolor(item)
        local seq=item.Color
        local pts=seq.Keypoints
        if #pts==2 and pts[1].Value==pts[2].Value then
            local c=pts[1].Value
            if not sequences[c] then sequences[c]=ColorSequence.new(convert(c)) end
            item.Color=sequences[c]
        else
            for i,k in pts do pts[i]=ColorSequenceKeypoint.new(k.Time,convert(k.Value)) end
            item.Color=ColorSequence.new(pts)
        end
    end
    for _,layer in fx.layers do
        layer.p.Color=convert(layer.p.Color)
        for _,b in layer.beams do recolor(b[1]) end
        for _,b in layer.particles do recolor(b[1]) end
        for _,l in layer.lights do l[1].Color=convert(l[1].Color) end
        for _,h in layer.halos do h[5].ImageColor3=convert(h[5].ImageColor3) end
    end
end

local anchorNames={
    [2]="White coal",[3]="Fuchsia conductor",[4]="Midnight",[5]="Garnet spear",
    [8]="Sun drop",[9]="Event horizon",[11]="Cranium",[12]="Compass star",
    [14]="Blue atmosphere",[15]="Dark satellite"
}
local radii={5.2,3.05,6.35,4.51,3.17,7.02,5.41,3.49,5.62,6.7,3.58,3.03,6.77,6.54,3.44}
local floorHeight={[1]=4.1,[6]=2.9,[7]=3.4,[10]=5.9,[13]=5.2}
local function ornament(fx,f,s,m,p)
    local col=Atlas.swatches[p]
    local hot=col:Lerp(Color3.new(1,1,1),.78)
    local dark=Color3.fromHSV((select(1,col:ToHSV())+.117)%1,.89,.94)
    local r=radii[f]
    local tracker
    for _,l in fx.layers do if l.p.Name==anchorNames[f] then tracker=l break end end
    local function center(t)
        if tracker then
            local cf=tracker.pose(t,t-tracker.start)
            return cf.Position
        end
        return Y*(floorHeight[f] or 5.2)
    end
    local n=({8,3,12,7,4})[s]
    local first=math.max(.21,tracker and tracker.start or 0)
    local last=math.min(4.26,tracker and tracker.finish or 4.26)
    local function piece(j)
        local phi=j*F.tau/n
        local phase=phi+.52*s
        return fx:layer(Atlas.shapes[s],function(t,u)
            local a,scale,z,bend=phi,1,0,0
            if m==1 then
                a+=1.61*t
                bend=.14*sin(t*2.1)
            elseif m==2 then
                local beat=math.max(0,sin(6.72*t))
                scale=.76+.34*beat^3
                a+=.26*cos(3.36*t)
                z=.53*sin(t*6.72)
            elseif m==3 then
                a+=.89*sin(t*3)
                bend=.83*cos(t*3)
                z=1.07*sin(phase+3*t)
            else
                a-=2.42*t
                scale=.86+.24*sin(phase+4.7*t)
                z=1.61*cos(phase+4.7*t)
                bend=.42
            end
            local growth=.19+.81*F.ease(u/.91)
            local collapse=1-.82*F.smooth((t-last+.54)/.54)
            local plane=(f==1 or f==6 or f==7 or f==13) and A(-1.13,0,0) or A(.16,0,0)
            return C(center(t))*plane*A(0,bend,0)*F.roll(a)*C(0,0,z),scale*growth*collapse
        end,first+.022*j,last,.13,.61)
    end
    for j=1,n do
        local l=piece(j)
        if s==1 then
            -- A radial dial with open diamonds and a double track.
            l:arc(C(),r,-.37,.73,.098,.038,col,2.14)
            l:arc(C(),r*.9,-.28,.55,.039,.091,dark,2.15)
            for _,d in {-1,1} do
                local q=V(.99*r,.081*r*d,0)
                l:stroke(X*r*.86,q,.053,.13,hot,2.12)
                l:stroke(q,X*r*1.26,.13,0,col,2.41)
            end
        elseif s==2 then
            for _,d in {-1,1} do
                local frame=A(.76*d,.11,0)*C(0,0,-1.33)
                l:arc(frame,r,-1.23,3.91,.43,0,col,1.52,.9,2.66,-r*.29)
                l:arc(frame,r*1.04,-1.22,3.9,.069,0,hot,2.19,.93,2.66,-r*.29)
            end
        elseif s==3 then
            local tip=X*r*(j%2==0 and 1.42 or 1.19)+Z*math.cos(j)
            local root=X*r*.69
            local mid=V(.97*r,.066*r,.11*r)
            l:stroke(root,mid,.041,.134*r,dark,1.4)
            l:stroke(mid,tip,.134*r,0,col,1.62)
            l:stroke(root,tip,.115,.016,hot,2.3)
            if not fx.lite then l:star(C(tip),.25,hot,2) end
        elseif s==4 then
            local from=X*r*.39
            local tip=X*r*1.26
            for _,d in {-1,1} do
                local h=V(.33*r,.51*r*d,.37*r)
                l:stroke(from,tip,.43,0,col,1.63,.88,h,V(.26*r,-.41*r*d,-.16*r))
                l:stroke(from,tip,.077,0,hot,2.13,.93,h*1.18,V(.27*r,-.49*r*d,-.19*r))
            end
        else
            local u=V(.89*r,-.35*r,0)
            local tip=V(.51*r,1.12*r,0)
            l:stroke(u,tip,.82,0,dark,1.71,.9,V(.44*r,.39*r,0),V(-.66*r,.18*r,.35*r))
            l:stroke(u+X*.24,tip,.21,0,hot,2.23,1,V(.54*r,.39*r,0),V(-.66*r,.22*r,.35*r))
            l:arc(C(),r*.84,-.78,.99,.47,0,col,1.9)
            l:arc(C(),r*1.28,-.18,.95,.115,0,col,1.97)
        end
    end
end
function Atlas.get(index)
    assert(index%1==0 and index>=1 and index<=1219,"Unknown gallery entry")
    if index<=4 then return original[index] end
    if index<=19 then return sheet[index-4] end
    local id=index-19
    local f,s,m,p=Atlas.decode(id)
    local base=sheet[f]
    local out=table.clone(base)
    out.accent=Atlas.swatches[p]
    out.title=base.title
    out.style=table.concat({Atlas.shapes[s],Atlas.motions[m],Atlas.palettes[p]},"  /  ")
    out.height=math.max(base.height,2.81*radii[f])
    out.build=function(fx)
        base.build(fx)
        tint(fx,p)
        ornament(fx,f,s,m,p)
    end
    return out
end
return Atlas
