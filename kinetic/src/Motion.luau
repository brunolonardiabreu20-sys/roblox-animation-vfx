local M={}
local V=Vector3.new
function M.ease(x)
    x=math.clamp(x,0,1)
    return x*x*(3-2*x)
end
function M.beat(t,a,b) return M.ease((t-a)/(b-a)) end
function M.keys(t,keys)
    if t<=keys[1][1] then return keys[1][2] end
    for i=2,#keys do
        local l,r=keys[i-1],keys[i]
        if t<=r[1] then
            return l[2]+(r[2]-l[2])*M.beat(t,l[1],r[1])
        end
    end
    return keys[#keys][2]
end
function M.stance(f,x,yaw)
    return {f=f,x=x,yaw=yaw or 0,h=2.12,lean=-8,
        R=V(.63,0,.46),L=V(-.69,0,-.46),
        RH=V(.87,-.94,.19),LH=V(1.32,.12,-.05)}
end
return M
