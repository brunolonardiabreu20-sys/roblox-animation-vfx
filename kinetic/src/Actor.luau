local V,C,A,rad = Vector3.new,CFrame.new,CFrame.Angles,math.rad
local X,Y,Z = Vector3.xAxis,Vector3.yAxis,Vector3.zAxis
local steel,black,pearl,gold,mint,red,white = "293356","0d1025","d9eaff","ffac4c","4dfbff","e6274c","fffaff"
local Actor = {}
local function limbFrame(a,b,side)
    local y=(b-a).Unit
    if math.abs(y:Dot(side))>.999 then side=Y end
    local x=y:Cross(side).Unit
    return CFrame.fromMatrix((a+b)*.5,x,y)
end
local function hinge(a,b,pole,len)
    local d=b-a
    local v=d.Unit
    return (a+b)*.5+(pole-v*v:Dot(pole)).Unit*math.sqrt(math.max(0,len*len-d:Dot(d)*.25))
end

-- Targets in local space relative to ground under the pelvis. Facing is +X.
function Actor.solve(s)
    local pose={}
    local hip=V(0,s.h,0)
    local body=C(hip)*A(0,rad(s.twist or 0),0)*A(0,0,rad(s.lean))
    local root=C(s.x,0,s.z or 0)*A(0,rad(s.yaw or 0),0)
    local pivot=V(0,s.h+.3,0)
    root=root*C(pivot)*A(0,0,rad(s.spin or 0))*C(-pivot)
    pose.Chest=body
    pose.Mask=C(body*V(0,1.44,0))*A(0,rad((s.twist or 0)*.4-7),rad(s.lean*.31+(s.nod or 0)))
    pose.Belt=C(hip)*A(0,rad((s.twist or 0)*.35),0)
    for _,sign in {-1,1} do
        local q=sign==1 and "R" or "L"
        local foot=s[q]
        local socket=hip+Z*(sign*.34)
        local ankle=V(foot.X,foot.Y+.29,foot.Z)
        local knee=hinge(socket,ankle,V(1,.04,sign*.23),1.18)
        pose[q.."Thigh"]=limbFrame(knee,socket,Z)
        pose[q.."Shin"]=limbFrame(ankle,knee,Z)
        pose[q.."Boot"]=C(ankle)*A(0,0,rad(s[q.."Toe"] or 0))
        local shoulder=body*V(0,1.04,sign*.70)
        local arm=s[q.."H"]
        local hand=shoulder+arm.Unit*math.min(1.806,arm.Magnitude)
        local elbow=hinge(shoulder,hand,V(-.8,-.78,sign*.94),.91)
        pose[q.."Arm"]=limbFrame(elbow,shoulder,Z)
        pose[q.."Cuff"]=limbFrame(hand,elbow,Z)
        pose[q.."Hand"]=C(hand)*pose[q.."Cuff"].Rotation
    end
    local anchor=body*V(-.35,1.32,.08)
    for j=1,8 do
        local wave=.21*math.sin(s.f*.30-j*.55)+(s.wind or 0)*.65
        local cf=A(0,.22*math.sin(s.f*.135-j*.45),wave-.036*j)
        pose["Silk"..j]=C(anchor)*cf*C(-.225,0,0)
        anchor-=cf.XVector*.45
    end
    for n,v in pose do pose[n]=root*v end
    return pose
end
function Actor.new(parent,rival)
    local steel,black,pearl,gold,mint,red=steel,black,pearl,gold,mint,red
    if rival then steel,black,pearl,gold,mint,red='572443','180f27','cf3c57','ffa073','ffd093','431a49' end
    local model=Instance.new("Model")
    model.Name=rival and "Vesper" or "Sable"
    local items={}
    local function add(g,cf,x,y,z,color,shape,neon)
        local p=Instance.new("Part")
        p.Name=string.format("%s_%03d",g,#items+1)
        p:SetAttribute("Group",g)
        p.Anchored=true
        p.CanCollide,p.CanTouch,p.CanQuery=false,false,false
        p.Color=Color3.fromHex(color)
        p.Shape=Enum.PartType[shape or "Block"]
        p.Size=V(x,y,z)
        p.Material=neon and Enum.Material.Neon or Enum.Material.SmoothPlastic
        p.Parent=model
        table.insert(items,{p,g,cf})
    end
    add("Chest",C(0,.66,0),.76,1.25,1.08,black)
    add("Chest",C(0,.96,0),.88,.66,1.28,steel)
    for j=1,3 do
        add("Chest",C(.38,.23+j*.255,0)*A(0,0,-.12),.20,.24,.82+j*.095,pearl)
    end
    add("Chest",C(.51,1.01,0)*A(.785,0,0),.09,.4,.4,gold)
    add("Chest",C(.57,1.01,0)*A(.785,0,0),.06,.25,.25,mint,nil,true)
    add("Belt",C(0,.08,0),.88,.28,1.19,red)
    add("Belt",C(.44,.08,0),.12,.28,.37,gold)
    add("Chest",C(0,1.35,0),1.05,.29,1.22,red)
    for j=1,8 do
        add("Silk"..j,C(),.49,.41-.025*j,.075,red)
        add("Silk"..j,C(0,-.155+.012*j,0),.50,.036,.088,gold)
    end
    add("Mask",C(0,.54,0),1.14,1.09,1.20,black)
    add("Mask",C(-.08,.79,0),1.16,.65,1.30,pearl)
    add("Mask",C(.48,.23,0)*A(0,0,.2),.27,.37,.88,steel)
    add("Mask",C(.643,.20,0),.035,.15,.27,black)
    for _,sign in {-1,1} do
        local g=sign==1 and "R" or "L"
        local function side(n,cf,x,y,z,color,shape,neon)
            add(g..n,cf,x,y,z,color,shape,neon)
        end
        add("Mask",C(.58,.54,.32*sign)*A(-.21*sign,0,0),.09,.12,.51,mint,nil,true)
        add("Mask",C(.51,.77,.34*sign)*A(-.26*sign,0,0),.3,.22,.72,pearl)
        add("Mask",C(.44,.89,.5*sign)*A(.95*sign,0,-.14),.2,.86,.18,gold)
        add("Mask",C(.50,1.25,.96*sign)*A(.46*sign,0,-.17),.105,.62,.096,gold)
        add("Mask",C(-.24,.38,.63*sign)*A(0,0,-.23),.67,.87,.18,steel)
        add("Mask",C(0,.58,.75*sign)*A(0,math.pi/2,0),.12,.4,.4,gold,"Cylinder")
        for _,limb in {"Arm","Cuff","Thigh","Shin"} do
            local leg=limb=="Thigh" or limb=="Shin"
            local h=leg and 1.18 or .91
            local w=leg and .52 or .42
            side(limb,C(),w,h,w,black)
            side(limb,C(0,.03,0),w+.11,h*.69,w+.10,(limb=="Thigh" or limb=="Arm") and steel or pearl)
            side(limb,C(0,-.26*h,0),w+.13,.10,w+.13,gold)
            side(limb,C(0,h*.41,0),w+.035,.25,w+.035,steel)
        end
        side("Arm",C(0,.36,sign*.08)*A(-.22*sign,0,0),.76,.52,.69,pearl)
        side("Arm",C(0,.15,sign*.09)*A(-.22*sign,0,0),.78,.09,.72,gold)
        side("Cuff",C(0,-.02,sign*.27),.19,.38,.065,mint,nil,true)
        side("Hand",C(),.45,.46,.45,black)
        side("Boot",C(.15,-.04,0),.92,.36,.63,steel)
        side("Boot",C(.15,-.225,0),1,.13,.68,black)
        side("Boot",C(.47,-.065,0),.37,.28,.65,pearl)
        side("Shin",C(.24,.39,0)*A(0,0,.15),.28,.41,.57,pearl)
    end
    model.Parent=parent
    return function(s)
        local pose=Actor.solve(s)
        for _,item in items do item[1].CFrame=pose[item[2]]*item[3] end
        return pose
    end,model
end
return Actor
