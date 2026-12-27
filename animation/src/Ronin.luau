-- Articulated hard-surface character. Each assembly follows one named frame.
local Motion = require(script.Parent.Choreography)
local V,C,A,rad = Vector3.new,CFrame.new,CFrame.Angles,math.rad
local X,Y,Z = Vector3.xAxis,Vector3.yAxis,Vector3.zAxis
local steel,black,pearl,gold,mint,red,white = "293356","0d1025","d9eaff","ffac4c","4dfbff","e6274c","fffaff"
local Ronin = {}
local function limbFrame(a,b,side)
    local y=(b-a).Unit
    local x=y:Cross(side).Unit
    return CFrame.fromMatrix((a+b)*.5,x,y)
end
local function hinge(a,b,pole,len)
    local d=b-a
    local v=d.Unit
    return (a+b)*.5+(pole-v*v:Dot(pole)).Unit*math.sqrt(math.max(0,len*len-d:Dot(d)*.25))
end
local function step(t,at,over)
    local u=math.clamp((t-at)/(over-at),0,1)
    return u*u*(3-2*u)
end
function Ronin.solve(t)
    local k=Motion.sample(t)
    local pose={}
    local hip=V(k[2],k[3],0)
    local torso=C(hip)*A(0,rad(-k[5]),0)*A(0,0,rad(k[4]))
    pose.Chest=torso
    pose.Belt=C(hip)*A(0,rad(-k[5]*.45),0)
    pose.Mask=C(torso*V(0,1.44,0))*A(0,rad(k[5]*.22-14),rad(k[4]*.25+3))
    local travel=step(k[1],23,30)-step(k[1],72,82)
    for _,sign in {-1,1} do
        local right=sign==1
        local s=right and "R" or "L"
        local pivot=hip+Z*.34*sign
        local u=right and k[11] or travel
        local ankle=V(right and (.31+u*1.06) or (-1.22+.56*u),.29+u*(1-u)*(right and 1.33 or .68),.48*sign)
        local knee=hinge(pivot,ankle,V(1,0,sign*.39),1.18)
        pose[s.."Thigh"]=limbFrame(knee,pivot,Z)
        pose[s.."Shin"]=limbFrame(ankle,knee,Z)
        pose[s.."Boot"]=C(ankle)*A(0,rad(right and -7 or 24),-.28*u*(1-u))
        local shoulder=torso*V(0,1.04,.70*sign)
        local angle=rad(right and k[6] or k[10]-62)
        local arc=A(0,rad(right and math.min(8,k[5]*.56)-8 or 19),0)*A(0,0,angle)
        local reach=arc.XVector*(right and k[7] or 1.44)+Z*(sign*.18)
        local wrist=shoulder+reach.Unit*math.min(1.79,reach.Magnitude)
        local elbow=hinge(shoulder,wrist,V(-.67,-.62,sign*1.22),.91)
        pose[s.."Arm"]=limbFrame(elbow,shoulder,Z)
        pose[s.."Cuff"]=limbFrame(wrist,elbow,Z)
        pose[s.."Hand"]=C(wrist)*(right and A(0,rad(k[9]),0)*A(0,0,rad(k[8])) or pose[s.."Cuff"].Rotation)
    end
    -- Overlapping cloth motion follows the previous chest poses.
    local anchor=torso*V(-.35,1.32,.08)
    for j=1,8 do
        local past=Motion.sample(t-j*1.25)
        local flutter=.25*math.sin((t*.1-j*.125)*math.pi)+.012*(k[4]-past[4])
        local cf=A(0,.23*math.sin(t*math.pi/30-j*.32),flutter+.10-.05*j)
        pose["Silk"..j]=C(anchor)*cf*C(-.225,0,0)
        anchor-=cf.XVector*.45
    end
    return pose
end
function Ronin.new(parent)
    local model=Instance.new("Model")
    model.Name="Sable"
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
    local function sword(cf,x,y,z,color,shape,neon)
        add("RHand",cf,x,y,z,color,shape,neon)
    end
    sword(C(-.04,0,0),1.33,.18,.18,red,"Cylinder")
    sword(C(-.68,0,0),.16,.26,.26,gold,"Cylinder")
    sword(C(.43,0,0),.11,.76,.76,gold,"Cylinder")
    sword(C(.50,0,0),.13,.6,.6,black,"Cylinder")
    sword(C(2.13,0,0),3.22,.31,.125,steel)
    sword(C(2.13,.15,0),3.23,.064,.143,gold)
    sword(C(2.13,-.14,0),3.24,.09,.15,mint,nil,true)
    sword(C(2.12,-.034,0),3,.04,.148,white,nil,true)
    sword(C(3.99,-.005,0)*A(0,-math.pi/2,0),.13,.35,.54,mint,"Wedge",true)
    for i=0,2 do sword(C(.77+i*.22,.035,0)*A(0,0,-.5),.07,.22,.15,gold) end
    model.Parent=parent
    return function(t,origin)
        local pose=Ronin.solve(t)
        for _,a in items do a[1].CFrame=origin*pose[a[2]]*a[3] end
        return pose
    end,model
end
return Ronin
