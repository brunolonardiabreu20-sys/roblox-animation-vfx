-- Rendering primitives in cast-local coordinates. One anchored pivot per moving layer.
local Ink = {}
Ink.__index = Ink
local Layer = {}
Layer.__index = Layer
local V, C, A = Vector3.new, CFrame.new, CFrame.Angles
local X,Y,Z = Vector3.xAxis, Vector3.yAxis, Vector3.zAxis
local tau = 2*math.pi
local function saturate(t) return math.clamp(t,0,1) end
local function smooth(t) t=saturate(t) return t*t*(3-2*t) end
Ink.smooth = smooth
local fade = {}
for i=0,64 do fade[i]=NumberSequence.new(i/64) end

function Ink.new(name, origin, parent, seed, lite)
    local folder=Instance.new("Folder")
    folder.Name=name
    return setmetatable({folder=folder, parent=parent, origin=origin, layers={}, lite=lite, rate=1,
        rng=Random.new(seed or 719), time=-1},Ink)
end

-- Pose returns a local CFrame, an optional scale, and an optional opacity.
function Ink:layer(name, pose, start, finish, attack, tail)
    local p=Instance.new("Part")
    p.Name=name
    p.Size=V(.06,.06,.06)
    p.Anchored=true
    p.CastShadow,p.CanCollide,p.CanTouch,p.CanQuery=false,false,false,false
    p.Transparency=1
    local l=setmetatable({p=p, lite=self.lite, pose=pose, start=start or 0, finish=finish or 3.55,
        attack=attack or .22, tail=tail or .48, beams={}, halos={}, lights={}, particles={},
        size=1, opacity=-1},Layer)
    table.insert(self.layers,l)
    return l
end

-- The two optional tangent vectors run along the path and include handle length.
function Layer:stroke(a,b,w0,w1,color,power,alpha,t0,t1,segments)
    local p,q=Instance.new("Attachment"),Instance.new("Attachment")
    p.Position,q.Position=a,b
    p.Parent,q.Parent=self.p,self.p
    local beam=Instance.new("Beam")
    beam.Attachment0,beam.Attachment1=p,q
    beam.Width0,beam.Width1=w0,w1
    local c0,c1=0,0
    if t0 and t0.Magnitude>1e-5 then p.Axis=t0.Unit c0=t0.Magnitude end
    if t1 and t1.Magnitude>1e-5 then q.Axis=t1.Unit c1=t1.Magnitude end
    beam.CurveSize0,beam.CurveSize1=c0,c1
    beam.FaceCamera=true
    beam.Segments=segments or (t0 and 14 or 1)
    if self.lite then beam.Segments=math.max(1,math.ceil(beam.Segments*.55)) end
    beam.LightInfluence=0
    beam.LightEmission=(power==0) and 0 or 1
    beam.Brightness=power or 2
    beam.Color=typeof(color)=="ColorSequence" and color or ColorSequence.new(color)
    beam.Parent=self.p
    table.insert(self.beams,{beam,p,q,a,b,w0,w1,c0,c1,alpha or 1})
    return beam
end

function Layer:arc(frame,radius,angle,span,w0,w1,color,power,alpha,rise,delta)
    local n=math.max(1,math.ceil(math.abs(span)/(math.pi*.52)))
    local da=span/n
    local handle=4/3*math.tan(da/4)
    local function sample(f)
        local angle=angle+span*f
        local r=radius+(delta or 0)*f
        local dir=V(math.cos(angle),math.sin(angle),0)
        local point=frame*(dir*r+Z*((rise or 0)*f))
        local tan=V(-dir.Y,dir.X,0)*r*handle+(dir*(delta or 0)+Z*(rise or 0))/(3*n)
        return point,frame:VectorToWorldSpace(tan),w0+(w1-w0)*f
    end
    local a,ta,wa=sample(0)
    for i=1,n do
        local b,tb,wb=sample(i/n)
        self:stroke(a,b,wa,wb,color,power,alpha,ta,tb,math.max(4,math.ceil(math.abs(da)*10)))
        a,ta,wa=b,tb,wb
    end
end

function Layer:ring(cf,r,w,col,power,alpha)
    self:arc(cf,r,0,tau,w,w,col,power,alpha)
end

-- A four-point glint has concave sides and a thin diffraction line.
function Layer:star(cf,r,col,power,aspect)
    for j=0,3 do
        local rot=cf*A(0,0,j*math.pi/2)
        local d=r*(j%2==0 and (aspect or .72) or 1)
        self:stroke(cf.Position,rot*(X*d),r*.22,0,col,power or 4,1,rot.RightVector*d*.09,rot.RightVector*d*.7,10)
        if not self.lite then self:stroke(cf.Position,rot*(X*d*1.52),r*.029,0,col,power or 4,.9) end
    end
end

function Layer:halo(pos,diameter,color,opacity)
    local att=Instance.new("Attachment")
    att.Position,att.Parent=pos,self.p
    local gui=Instance.new("BillboardGui")
    gui.Size=UDim2.fromScale(diameter,diameter)
    gui.LightInfluence=0
    gui.Brightness=1.6
    gui.Parent=att
    local glow=Instance.new("ImageLabel")
    glow.Size=UDim2.fromScale(1,1)
    glow.BackgroundTransparency=1
    glow.Image="rbxasset://textures/glow.png"
    glow.ImageColor3=color
    glow.Parent=gui
    table.insert(self.halos,{gui,att,pos,diameter,glow,opacity or .68})
end

function Layer:light(color,brightness,range)
    local l=Instance.new("PointLight")
    l.Color,l.Range,l.Parent=color,range,self.p
    table.insert(self.lights,{l,brightness})
end

function Layer:ball(diameter,color,opacity,material)
    self.p.Shape=Enum.PartType.Ball
    self.p.Material=material or Enum.Material.Neon
    self.p.Size=V(1,1,1)*diameter
    self.p.Color=color
    self.sphere,self.cover=diameter,opacity or 1
end

-- Burst once on entering the layer. The timeline and root own its entire lifetime.
function Layer:burst(texture,col,count,diameter,speed,life,emission,opacity,spread,gravity)
    local emitter=Instance.new("ParticleEmitter")
    emitter.Enabled=false
    emitter.Texture="rbxasset://textures/particles/"..texture..".dds"
    emitter.LightEmission,emitter.LightInfluence=emission,0
    emitter.Brightness=1.8
    emitter.Lifetime=NumberRange.new(life*.58,life)
    emitter.Speed=NumberRange.new(speed*.25,speed)
    emitter.Acceleration=Y*gravity
    emitter.Drag=1.6
    emitter.SpreadAngle=Vector2.new(spread,spread)
    emitter.Rotation=NumberRange.new(-180,180)
    emitter.RotSpeed=NumberRange.new(-60,60)
    emitter.Color=ColorSequence.new(col)
    local S=NumberSequenceKeypoint.new
    emitter.Transparency=NumberSequence.new({S(0,1-opacity*.76),S(.18,1-opacity),S(.72,1-opacity*.4),S(1,1)})
    emitter.Size=NumberSequence.new({S(0,diameter*.3),S(.17,diameter),S(1,diameter*.2)})
    emitter.Parent=self.p
    table.insert(self.particles,{emitter,self.lite and math.ceil(count*.39) or count})
end

function Layer:paint(scale,opacity)
    scale=math.max(.001,scale)
    local resize=math.abs(scale-self.size)>.0005
    local level=math.round(saturate(opacity)*64)
    local recolor=level~=self.opacity
    if resize or recolor then
        for _,b in self.beams do
            if resize then
                b[2].Position,b[3].Position=b[4]*scale,b[5]*scale
                b[1].Width0,b[1].Width1=b[6]*scale,b[7]*scale
                b[1].CurveSize0,b[1].CurveSize1=b[8]*scale,b[9]*scale
            end
            if recolor then b[1].Transparency=fade[64-math.round(level*b[10])] end
        end
        for _,h in self.halos do
            h[1].Size=UDim2.fromScale(h[4]*scale,h[4]*scale)
            h[2].Position=h[3]*scale
            h[5].ImageTransparency=1-level*h[6]/64
        end
        for _,l in self.lights do l[1].Brightness=l[2]*level/64 end
        if self.sphere then
            self.p.Size=V(1,1,1)*self.sphere*scale
            self.p.Transparency=1-level*self.cover/64
        end
        self.size,self.opacity=scale,level
    end
end

function Ink:setRate(rate)
    if self.rate==rate then return end
    self.rate=math.clamp(rate,0,1)
    for _,l in self.layers do
        for _,b in l.particles do b[1].TimeScale=self.rate end
    end
end

function Ink:seek(t)
    assert(not self.dead,"Cast was destroyed")
    if not self.folder.Parent then self.folder.Parent=self.parent end
    for _,l in self.layers do
        local u=t-l.start
        -- A short flash that fell between adjacent frames still gets one sample.
        local crossed=self.time>=0 and self.time<l.start and t>=l.finish
            and l.finish-l.start<.08 and t-self.time<=.25
        if (u>=0 and t<l.finish) or crossed then
            local cf,size,opacity=l.pose(t,u)
            l.p.CFrame=self.origin*cf
            local fadeIn=l.attack>0 and smooth(u/l.attack) or 1
            local fadeOut=l.tail>0 and smooth((l.finish-t)/l.tail) or 1
            l:paint(size or 1,fadeIn*fadeOut*(opacity or 1))
            if not l.p.Parent or self.time>t then
                l.p.Parent=self.folder
                for _,b in l.particles do
                    b[1]:Clear()
                    -- A hard seek is a pose preview, never re-fire an old burst.
                    if u<.125 or (self.time>=0 and t-self.time<=.25 and t>self.time) then
                        b[1]:Emit(b[2])
                    end
                end
            end
        elseif l.p.Parent then
            for _,b in l.particles do b[1]:Clear() end
            l.p.Parent=nil
        end
    end
    self.time=t
end

function Ink:destroy()
    if self.dead then return end
    self.dead=true
    for _,l in self.layers do l.p:Destroy() end
    self.folder:Destroy()
    table.clear(self.layers)
end

return Ink
