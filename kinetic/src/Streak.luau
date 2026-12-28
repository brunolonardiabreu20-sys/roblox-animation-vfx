-- A deterministic shutter trail. Re-sampling the last few frames works even when seeking backwards.
local V,C=Vector3.new,CFrame.new
return function(world,part,t0,t1,span,width,color,point)
    local pieces={}
    for j=1,12 do
        local p=part(world,C(),V(.05,.05,.05),j<=3 and "fff7ce" or color,true)
        p.Transparency=1
        pieces[j]=p
    end
    return function(f)
        local prev
        for j,p in pieces do
            p.Transparency=1
            if f>=t0 and f<t1+span then
                prev=prev or point(math.min(t1,f))
                local t=math.clamp(f-j*span/12,t0,t1)
                local to=point(t)
                local d=(prev-to).Magnitude
                if d>.008 then
                    local w=width*(1-j/13)
                    p.Size=V(w,w*.75,d+w*.24)
                    p.CFrame=CFrame.lookAt((prev+to)*.5,to)
                    p.Transparency=.08+.72*(j/12)^2
                end
                prev=to
            end
        end
    end
end
