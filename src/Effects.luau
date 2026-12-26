-- Fixed pools. No per-frame instance creation or delayed cleanup tasks.
local part=require(script.Parent.Canvas).part
local C,V,A,hex = CFrame.new,Vector3.new,CFrame.Angles,Color3.fromHex
local pi, clamp, sin, cos = math.pi, math.clamp, math.sin, math.cos
local function make(parent)
    local bin=Instance.new("Folder",parent)
    bin.Name="Effects"
    local cyan, blue, gold, ice = "4AF4FF","487BFF","FF7A26","E4FFFF"
    local function piece(name,color)
        local p=part(bin,name,C(),V(.1,.1,.1),hex(color),nil,true)
        p.Transparency=1
        return p
    end
    local function pool(n,name,colors)
        local a={}
        for j=1,n do a[j]=piece(name,colors[(j-1)%#colors+1]) end
        return a
    end
    local arc=pool(40,"Arc",{cyan,cyan,ice,cyan})
    local sparks=pool(23,"Splinter",{ice,gold,gold})
    local motes=pool(13,"Mote",{ice,cyan,blue})
    local lines=pool(7,"Velocity",{blue,cyan,ice})
    for _,p in ipairs(lines) do Instance.new("SpecialMesh",p).MeshType=Enum.MeshType.Sphere end
    for _,p in ipairs(sparks) do Instance.new("SpecialMesh",p).MeshType=Enum.MeshType.Sphere end
    local core=piece("Core",ice)
    Instance.new("SpecialMesh",core).MeshType=Enum.MeshType.Sphere
    local socket=piece("Exhaust",blue)
    local a,b=Instance.new("Attachment",socket),Instance.new("Attachment",socket)
    a.Position,b.Position=V(0,.19,0),V(0,-.19,0)
    local trail=Instance.new("Trail",socket)
    trail.Attachment0,trail.Attachment1=a,b
    trail.FaceCamera,trail.Enabled=true,false
    trail.LightEmission,trail.Lifetime,trail.MinLength=1,.145,.025
    trail.WidthScale=NumberSequence.new(1,0)
    trail.Color=ColorSequence.new(hex(cyan),hex(blue))
    trail.Transparency=NumberSequence.new(.15,1)
    local hit=C(4.48,2.84,.55)
    local port=piece("ImpactSocket",ice)
    port.CFrame=hit
    local dust=Instance.new("ParticleEmitter",Instance.new("Attachment",port))
    dust.Enabled,dust.Rate=false,0
    dust.Texture="rbxasset://textures/particles/sparkles_main.dds"
    dust.Color=ColorSequence.new(hex("FFFDDD"),hex(gold))
    dust.Size=NumberSequence.new(.25,0)
    dust.LightEmission=1
    dust.Speed,dust.Lifetime=NumberRange.new(5,12),NumberRange.new(.15,.36)
    dust.SpreadAngle=Vector2.new(180,180)
    dust.Drag=3
    local self={root=bin,bursts=0}
    local spent=false
    function self:reset(keepHistory)
        trail.Enabled=false
        trail:Clear()
        dust:Clear()
        if not keepHistory then
            spent=false
            self.bursts=0
        end
        for _,obj in ipairs(bin:GetChildren()) do obj.Transparency=1 end
    end
    local function ring(cf,r,width,pct,rot,alpha,color)
        for j,p in ipairs(arc) do
            if j<=math.floor(#arc*pct+.5) then
                local theta=rot+2*pi*j/#arc
                p.Size=V(2*math.tan(pi/#arc)*r+.008,width,.043)
                p.CFrame=cf*A(0,0,theta)*C(0,r,0)
                p.Color=hex(j%10==0 and ice or color)
                p.Transparency=alpha
            elseif pct<1 then
                local theta=rot+2*pi*j/#arc
                p.Size=V(2*math.tan(pi/#arc)*r+.008,width*.75,.04)
                p.CFrame=cf*A(0,0,theta)*C(0,r,0)
                p.Color=hex("537292")
                p.Transparency=.48
            else p.Transparency=1 end
        end
    end
    function self:draw(f,base,on,still)
        local t=f.t
        local charge=on and f.phase=="Charge"
        local dash=on and f.phase=="Dash"
        local impact=on and f.hit and t<1.58
        local land=on and f.landing and t<2.2
        socket.CFrame=base*C(-.73,0,0)
        trail.Enabled=dash and not still
        if not on or still then trail:Clear() dust:Clear() end
        if f.hit and not spent then
            spent=true
            if impact and not still then
                self.bursts+=1
                dust:Emit(18)
            end
        end
        local u=clamp((t-1.18)/.4,0,1)
        local l=clamp((t-1.64)/.56,0,1)
        if charge then
            ring(C(f.x,f.y,-.82),2.37-.63*f.wind,.067,.07+.93*f.wind,-pi/2+.35,.15,cyan)
        elseif impact then
            ring(hit, .55+1.86*(1-(1-u)^3),.115-.083*u,1,u,u^.53,gold)
        elseif land then
            ring(C(4.03,.564,0)*A(pi/2,0,0),.57+2.18*(1-(1-l)^2),.14-.10*l,1,l,l,"67FFB4")
        else
            for _,p in ipairs(arc) do p.Transparency=1 end
        end
        for j,p in ipairs(motes) do
            if charge then
                local angle=j*2.4+2.2*f.wind
                local q=(j*.37+2*t)%1
                p.CFrame=C(f.x,f.y,-.53)*A(0,0,angle)*C(0,3.04-q*1.91,0)*A(0,0,.36)
                p.Size=V(.073,.13+q*.37,.063)
                p.Transparency=1-.88*sin(q*pi)
            else p.Transparency=1 end
        end
        for j,p in ipairs(lines) do
            if dash then
                local len=(f.x+5.51)*(.36+.58*((j*.361)%1))
                local offset = (j-4)*.18
                p.Size=V(math.max(.06,len),j==4 and .16 or (j%2==0 and .054 or .033),.055)
                p.CFrame=C(f.x-1-len*.5,f.y+offset,-.13)*A(0,0,f.move=="Feint" and .14 or .028)
                p.Transparency=.14+math.abs(j-4)*.094
            else p.Transparency=1 end
        end
        core.Transparency=impact and math.min(1,u*3.45) or 1
        core.CFrame=hit
        core.Size=V(.58,.79,.54)*(1-.78*u)
        for j,p in ipairs(sparks) do
            if impact then
                local q=clamp(u*(1+.48*(j%4)/3),0,1)
                local theta=2*pi*j/#sparks+.21*sin(j*7)
                local d=(1-(1-q)^3)*(1.26+1.22*((j*.71)%1))
                p.Size=V((.04+.088*(j%3)/2)*(1-.7*q),.085+(1-q)*(.35+.84*(j%4)/3),.071)
                p.CFrame=hit*C(0,-q*q*.46,0)*A(0,0,theta)*C(0,.34+d,-.45+.15*cos(j))
                p.Transparency=q*q
            else p.Transparency=1 end
        end
    end
    function self:destroy()
        self:reset()
        bin:Destroy()
    end
    return self
end
return make
