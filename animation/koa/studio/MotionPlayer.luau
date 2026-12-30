-- Koa motion player. One record per static object, one per source frame for a moving object.
-- The caller owns timing, optional staging, and the camera. No remote events or uploads.
local Encoding = game:GetService("EncodingService")
local Http = game:GetService("HttpService")
local Motion = {}
Motion.__index = Motion

local function join(folder, key)
    local n = folder:WaitForChild(key).Value
    local blocks = table.create(n)
    for i = 1, n do
        blocks[i] = folder:WaitForChild(key .. tostring(i)).Value
    end
    return table.concat(blocks)
end

local read = buffer.readi16
local u16 = buffer.readu16
local function getPose(bytes, start)
    local cf = CFrame.new(
        read(bytes,start) / 192, read(bytes,start+2) / 192, read(bytes,start+4) / 192,
        read(bytes,start+6) / 32767, read(bytes,start+8) / 32767,
        read(bytes,start+10) / 32767, read(bytes,start+12) / 32767)
    return cf, Vector3.new(u16(bytes,start+14),u16(bytes,start+16),u16(bytes,start+18)) / 512
end

local function sample(bytes, row, current, following, alpha)
    local from = row[6] == 1 and 0 or current-1
    local cf, size = getPose(bytes,row[5]+20*from)
    if row[6] == 1 or alpha <= 0.0001 then return cf,size end
    local cf2, size2 = getPose(bytes,row[5]+20*(following-1))
    return cf:Lerp(cf2,alpha),size:Lerp(size2,alpha)
end

local function makePart(data, piece)
    local p = Instance.new("Part")
    p.Name = data[1]
    p.Anchored = true
    p.CanTouch = false
    p.CanQuery = false
    p.CanCollide = false
    p.CastShadow = false
    p.Color = Color3.fromHex(data[2])
    p.Material = data[3] == 1 and Enum.Material.Neon or Enum.Material.SmoothPlastic
    p.TopSurface = Enum.SurfaceType.Smooth
    p.BottomSurface = Enum.SurfaceType.Smooth
    local spin = CFrame.Angles(0,0,piece[8])
    if piece[1] == "C" then
        p.Shape = Enum.PartType.Cylinder
        spin *= CFrame.Angles(0,-math.pi/2,0)
    elseif piece[1] == "S" then
        p.Shape = Enum.PartType.Ball
    end
    local v = Vector3.new(piece[5],piece[6],piece[7])
    return {part=p, pivot=Vector3.new(piece[2],piece[3],piece[4]), dims=v,
            cylinder=piece[1]=="C", spin=spin}
end

local function transform(item, frame, scale)
    if item.last ~= scale then
        local dims = item.dims*scale
        if item.cylinder then dims = Vector3.new(dims.Z,dims.Y,dims.X) end
        item.part.Transparency = math.max(dims.X,dims.Y,dims.Z)<0.004 and 1 or 0
        item.part.Size = dims:Max(Vector3.new(.003,.003,.003))
        item.last = scale
    end
    return frame*CFrame.new(item.pivot*scale)*item.spin
end

function Motion.load(shot, parent, origin, include)
    local doc = Http:JSONDecode(join(shot,"Meta"))
    local bytes = Encoding:Base64Decode(buffer.fromstring(join(shot,"Data")))
    local model = Instance.new("Model")
    model.Name = "Koa " .. doc.id
    local self = setmetatable({
        model=model, info=doc, bytes=bytes, tracks={}, parts={}, frames={},
        origin=origin or CFrame.identity, count=0,
    },Motion)
    for _,row in doc.tracks do
        if not include or include(row[1],row[4]) then
            local cf,scale = getPose(bytes,row[5])
            local batch = {record=row,items={}}
            for _,piece in row[7] do
                local item = makePart(row,piece)
                item.part.CFrame = transform(item,self.origin*cf,scale)
                item.part.Parent = model
                self.count += 1
                if row[6] > 1 then
                    table.insert(batch.items,item)
                    table.insert(self.parts,item.part)
                end
            end
            if #batch.items>0 then table.insert(self.tracks,batch) end
        end
    end
    doc.tracks = nil
    model.Parent = parent
    return self
end

local function cameraAt(a)
    return CFrame.new(a[1],a[2],a[3],a[4],a[5],a[6],a[7])
end

-- Fractional, one-based frames. For seconds t, call seek(1 + t * info.fps).
function Motion:seek(position)
    local total = self.info.frames
    local f = math.clamp(position,1,total)
    local current = math.floor(f)
    local following = math.min(current+1,total)
    local alpha = f-current
    local index = 0
    for _,batch in self.tracks do
        local pose,size = sample(self.bytes,batch.record,current,following,alpha)
        local world = self.origin*pose
        for _,item in batch.items do
            index += 1
            self.frames[index] = transform(item,world,size)
        end
    end
    if index>0 then workspace:BulkMoveTo(self.parts,self.frames,Enum.BulkMoveMode.FireCFrameChanged) end
    local a,b = self.info.camera[current],self.info.camera[following]
    return self.origin*cameraAt(a):Lerp(cameraAt(b),alpha), a[8]+(b[8]-a[8])*alpha
end

function Motion:destroy()
    self.model:Destroy()
    self.bytes = nil
    table.clear(self.parts)
    table.clear(self.tracks)
    table.clear(self.frames)
end

return Motion
