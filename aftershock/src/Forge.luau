-- Additional tools shared by the four casts. Ink handles strokes and lifetimes.
local Ink=require(script.Parent:WaitForChild("Ink"))
local F={new=Ink.new, smooth=Ink.smooth}
local V,C,A=Vector3.new,CFrame.new,CFrame.Angles
local Y,Z=Vector3.yAxis,Vector3.zAxis
F.tau=2*math.pi
F.flat=A(-math.pi/2,0,0)
F.hot=Color3.fromRGB(255,247,208)
F.ink=Color3.fromRGB(14,16,35)
function F.rot(a) return A(0,a,0) end
function F.roll(a) return A(0,0,a) end
function F.ease(t) return 1-(1-math.clamp(t,0,1))^3 end
function F.rad(a,d,y) return V(math.cos(a)*d,y or 0,math.sin(a)*d) end
function F.at(cf) return function() return cf end end
-- Each physical-looking piece is its own anchored, noninteractive cast layer.
function F.solid(fx,name,pose,start,finish,size,col,mat,shape,attack,tail,alpha)
    local layer=fx:layer(name,pose,start,finish,attack or .07,tail or .44)
    local p=layer.p
    p.Size,p.Color,p.Material=size,col,mat or Enum.Material.SmoothPlastic
    p.Shape=shape or Enum.PartType.Block
    local paint=layer.paint
    function layer:paint(scale,opacity)
        paint(self,scale,opacity)
        self.p.Transparency=1-math.clamp(opacity*(alpha or 1),0,1)
        self.p.Size=size*math.max(.001,scale)
    end
    return layer
end
function F.wave(fx,point,r,color,start,duration,tilt)
    local w=fx:layer("Pressure front",function(_,u)
        return C(point)*(tilt or F.flat)*F.roll(u*1.8),.02+F.ease(u/duration)
    end,start,start+duration,.022,duration*.64)
    w:ring(C(),r,.062,F.hot,2.6)
    for i=1,9 do
        local a=i*F.tau/9
        w:arc(C(),r*.98,a,.6,.26,0,color,1.9,.84,0,-.25)
        w:arc(C(),r*.925,a+.04,.46,.069,0,color,2.4)
    end
    return w
end
function F.spark(fx,pos,color,start,life,r,y,n)
    local rng=Random.new(fx.rng:NextInteger(1,1000000000))
    for j=1,3 do
        local l=fx:layer("Splinters",function(_,u)
            local t=u/life
            return C(pos-Y*3.8*t*t),.07+.63*F.ease(2.6*t)+.47*t
        end,start+.052*j,start+life,.024,life*.61)
        for i=1,fx.lite and math.ceil(n*.36) or n do
            local v=F.rad(rng:NextNumber(0,F.tau),rng:NextNumber(.28,1.14)*r,rng:NextNumber(.11,1)*y)
            local len=rng:NextNumber(.18,1.28)
            local w=rng:NextNumber(.022,.109)
            l:stroke(v-v.Unit*len,v,0,w,i%3==0 and F.hot or color,2.42)
            l:stroke(v,v+v.Unit*len*.17,w,0,F.hot,2.8)
        end
    end
end
function F.fork(l,a,b,c,rng,w)
    local p=a
    for j=1,9 do
        local q=a:Lerp(b,j/9)
        if j<9 then q+=V(rng:NextNumber(-.55,.55),rng:NextNumber(-.42,.42),rng:NextNumber(-.56,.56)) end
        l:stroke(p,q,w*2,w*1.6,c,1.9,.73)
        l:stroke(p,q,w*.58,w*.4,F.hot,2.45)
        if j%3==1 then l:stroke(p,q+V(1.04,-.6,0),w*.5,0,c,1.82) end
        p=q
    end
end
return F
