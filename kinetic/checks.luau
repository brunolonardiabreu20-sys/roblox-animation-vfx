-- Paste in the Client command bar of Kinetic.rbxlx during Play.
-- Samples deterministic poses four times per frame. Does not simulate networked gameplay.
local R=game.ReplicatedStorage
local A=require(R.Actor)
local V=Vector3.new
local counts=0
local function checkFloor(name)
    local clip=require(R[name])
    local ref=require(R.Motion).stance(0,0)
    local holder=Instance.new("Folder")
    local draw,model=A.new(holder,false)
    local pose=draw(ref)
    local boxes={}
    for _,p in model:GetChildren() do
        local g=p:GetAttribute("Group")
        table.insert(boxes,{g,pose[g]:ToObjectSpace(p.CFrame),p.Size*.5})
    end
    holder:Destroy()
    local minimum,reach,edge=999,0,999
    local plant,drift={},0
    for j=0,clip.length*4-1 do
        local f=j/4
        local states=clip.sample(f)
        for _,s in states do
            counts+=1
            local p=A.solve(s)
            for _,item in boxes do
                local c,d=p[item[1]]*item[2],item[3]
                local y=c.Y-math.abs(c.XVector.Y)*d.X-math.abs(c.YVector.Y)*d.Y-math.abs(c.ZVector.Y)*d.Z
                assert(y==y and y>-.001,name.." floor "..item[1].." at "..f)
                minimum=math.min(minimum,y)
            end
            for _,side in {"L","R"} do
                local leg=(s[side]+V(0,.29-s.h,side=="R" and -.34 or .34)).Magnitude
                reach=math.max(leg,reach)
                assert(leg<=2.361,"Unreachable foot at "..f)
                if name=="Vault" then
                    local b=p[side.."Boot"]
                    if f>46 and f<81 then
                        for _,x in {-.35,.65} do
                            local shoe=b*V(x,-.29,0)
                            if math.abs(shoe.X)>3 then edge=math.min(edge,shoe.Y) end
                        end
                    elseif f>=81 then
                        plant[side]=plant[side] or b.Position
                        drift=math.max(drift,(plant[side]-b.Position).Magnitude)
                    end
                end
            end
        end
    end
    if name=="Vault" then
        assert(edge>.1 and edge<999 and drift<.00001)
        print("Skyline clearance and landing drift",edge,drift)
    end
    print(name,"minimum height and maximum leg reach",minimum,reach)
end
for _,name in {"Vault","Counter","Volley","Leviathan"} do checkFloor(name) end

local function sample(name,f,i) return A.solve(require(R[name]).sample(f)[i or 1]) end
local function duel(t,i) return sample("Counter",t,i) end
local gap=(duel(21,1).LHand.Position-duel(21,2).RHand.Position).Magnitude
local chest=duel(50,2).Chest:PointToObjectSpace(duel(50,1).RHand.Position)
assert(math.abs(gap-.46)<.035 and math.abs(chest.X-.83)<.03 and math.abs(chest.Y-1)<.1 and math.abs(chest.Z)<.13)
for j=1,2 do
    local strike=duel(50,j)
    for i=1,12 do
        local held=duel(50+i/4,j)
        for name,cf in strike do assert(cf==held[name],"Drift during hit hold") end
    end
end
print("Parry separation and fist in chest coordinates",gap,chest)

local volley=require(R.Volley)
local best,when=999,-1
for i=0,59*4 do
    local f=i/4
    local r=sample("Volley",f).RBoot:PointToObjectSpace(volley.ball(f))
    local d=(r-V(math.clamp(r.X,-.35,.655),math.clamp(r.Y,-.29,.14),math.clamp(r.Z,-.34,.34))).Magnitude
    if d<best then best,when=d,f end
end
local goal=volley.ball(59)
assert(when==42 and math.abs(best-.6)<.001)
assert(goal.X+.6 < -10 and goal.Y+.6<6.2 and math.abs(goal.Z)+.6<4)
print("First minimum distance to boot, distance and goal",when,best,goal)

local dragon=require(R.Leviathan)
local dodge=sample("Leviathan",40)
local height=math.min(dodge.LBoot.Y,dodge.RBoot.Y)-dragon.head(40).Y
assert(height>3.3)
local hit=dragon.head(66):PointToObjectSpace(sample("Leviathan",66).RHand.Position)
assert((hit-V(-2.99,0,0)).Magnitude<.001)
print("Boots above head pivot and fist in head space",height,hit)
assert(counts==2224)
print("Kinetic passed",counts,"actor samples")
return counts
