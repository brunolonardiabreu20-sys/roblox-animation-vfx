-- A rigid-panel mechanical bird. Hinges are local CFrames so the poses
-- can be inspected in any order without accumulating rotations.
local part = require(script.Parent.Canvas).part
local C,V,A,hex = CFrame.new, Vector3.new, CFrame.Angles, Color3.fromHex
local function build(parent)
    local bird = Instance.new("Model",parent)
    bird.Name="Kestrel"
    local panels={}
    local function piece(hinge,name,cf,size,color,shape,light)
        local p=part(bird,name,cf,size,hex(color),nil,light)
        if shape then Instance.new("SpecialMesh",p).MeshType = Enum.MeshType[shape] end
        table.insert(panels,{p,hinge,cf})
        return p
    end
    local pearl, shell, edge, ink, light, gold = "ECF7FF","3E78B4","24456B","142044","63F9FF","FFBA45"
    piece("body","Keel",C(-.07,0,0),V(2.01,1.18,1.23),edge,"Sphere")
    piece("body","Armor",C(.06,.15,0),V(1.88,1.1,1.28),pearl,"Sphere")
    piece("body","Breastplate",C(.55,-.12,0)*A(0,0,.14),V(.99,1,1.1),shell,"Sphere")
    piece("head","Cowl",C(),V(1.27,1.17,1.24),pearl,"Sphere")
    piece("head","Visor",C(.309,-.025,0),V(.93,.78,1.23),ink,"Sphere")
    piece("head","Beak",C(.73,-.18,0)*A(0,0,-.21),V(.75,.33,.42),gold,"Sphere")
    piece("head","Tip",C(.984,-.293,0)*A(0,0,-.6),V(.31,.2,.21),gold,"Sphere")
    for j=-1,1 do
        piece("tail","Rudder",C(-.61,0,.246*j)*A(0,.18*j,.09),V(1.56,.14,.34),j==0 and light or shell,"Sphere",j==0)
    end
    for s=-1,1,2 do
        local a,b="shoulder"..s,"tip"..s
        piece("head","Optic",C(.48,.032,.524*s)*A(0,-s*.46,.26),V(.315,.16,.107),light,"Sphere",true)
        piece("head","Fin",C(-.16,.339,.345*s)*A(0,0,-.295),V(1.1,.19,.23),edge,"Sphere")
        piece("body","Hub",C(-.08,.038,.632*s),V(.48,.48,.19),gold,"Sphere")
        piece("body","Bearing",C(-.08,.038,.717*s),V(.267,.267,.11),ink,"Sphere")
        piece("body","Power",C(-.08,.038,.774*s),V(.16,.16,.079),light,"Sphere",true)
        piece(a,"Upper",C(-.24,0,.51*s)*A(0,-.21*s,0),V(1.22,.37,1.58),pearl,"Sphere")
        piece(a,"Joint",C(-.53,.04,1.01*s),V(.74,.38,.65),gold,"Sphere")
        for j=1,4 do
            local yaw=-s*(.48+.17*j)
            local length=2.57-.31*j
            local base=C(-.184*j,0,.1*s)*A(.08*s,yaw,0)
            piece(b,"Blade",base*C(0,-.04*j,s*length*.44),V(.39,.181,length),({light,pearl,shell,edge})[j],"Sphere",j==1)
        end
        piece("foot"..s,"Shin",C(0,.31,0)*A(0,0,-.2),V(.17,.68,.18),ink,"Sphere")
        piece("foot"..s,"Talon",C(.098,.08,0),V(.53,.16,.227),gold,"Sphere")
    end
    local function draw(f)
        local base=C(f.x,f.y,0)*A(0,-.25,f.angle)
        local pose={body=base,head=base*C(.606,.416,0)*A(0,-.12,-.77*f.angle),
            tail=base*C(-.79,.14,0)*A(0,0,f.tail)}
        for s=-1,1,2 do
            local a,b="shoulder"..s,"tip"..s
            pose[a]=base*C(-.16,.15,.46*s)*A(-f.wings*s,-.73*f.fold*s,0)
            pose[b]=pose[a]*C(-.25,0,1.05*s)*A(-s*(.16+f.wings*.21+.13*math.sin(f.t*10.5-.85)*(1-f.fold)), -s*.26*f.fold,0)
            local lift = f.planted and .53 or f.y-.55-.42*f.toes
            pose["foot"..s]=C(f.x-.32+.36*f.toes,lift,s*.249)*A(0,-.25,(1-f.toes)*.88)
        end
        for _,panel in ipairs(panels) do
            panel[1].CFrame=pose[panel[2]]*panel[3]
        end
        return base
    end
    return bird,draw
end
return build
