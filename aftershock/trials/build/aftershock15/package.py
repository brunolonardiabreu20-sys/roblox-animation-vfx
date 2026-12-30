"""Add trials to a copy of the previously built Atlas place, preserving existing sources."""
from pathlib import Path
import sys,json,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
work=root.parents[1]
out=work/'outputs'/'Aftershock15'
src=work.parent/'Aftershock.rbxlx'
out.mkdir(parents=True,exist_ok=True)
xml=ET.parse(src)
def service(kind):
    return xml.find(".//Item[@class='%s']"%kind)
def prop(p,typ,key,value):
    v=ET.SubElement(p,typ,name=key)
    v.text=value
    return v
def item(parent,typ,n):
    el=ET.SubElement(parent,'Item',{'class':typ,'referent':'Trial_%04d'%len(list(xml.iter('Item')))})
    props=ET.SubElement(el,'Properties')
    prop(props,'string','Name',n)
    return el
def string(parent,name,value):prop(item(parent,'StringValue',name)[0],'string','Value',value)
def patch(name,pairs):
    v=next(item.find("Properties/ProtectedString") for item in xml.iter("Item") if item.findtext("Properties/string")==name)
    for a,b in pairs:
        if v.text.count(a)!=1:
            raise ValueError(f"Expected exactly one patch location in {name}: {a!r}")
        v.text=v.text.replace(a,b,1)
shared=service('ReplicatedStorage')
for n in ['MotionDeck','Trials']:
    prop(item(shared,'ModuleScript',n)[0],'ProtectedString','Source',(root/(n+'.luau')).read_text('utf8'))
bank=item(shared,'Folder','MotionBank')
cache=root/'cache'
tests=['Seven spray crowns','Blade meets glass','Follow the corner','Trace the shoreline','One hit + three echoes','Five moving targets','Orbit to release','Wall to ceiling','Reverse the order','Four reflections','Orbit a frozen blast','Watch the wings fold','Fire meets sand','45 slabs return','Follow the safe lane']
listing=[]
for i in range(1,16):
    m=json.loads((cache/f'{i}.json').read_text())
    folder=item(bank,'Folder',f'Clip{i}')
    code=(cache/f'{i}.b64').read_text()
    for k,pos in enumerate(range(0,len(code),96000),1):string(folder,str(k),code[pos:pos+96000])
    m.update(chunks=k,test=tests[i-1]);listing.append(m)
string(bank,'Index',json.dumps(listing))
string(bank,'Solids',(cache/'geometry.json').read_text())
patch('Library',[
    ('if index>19 then f,s,m,p=Atlas.decode(index-19)','if index>1219 then f,s,m,p=1,1,1,1\n            elseif index>19 then f,s,m,p=Atlas.decode(index-19)'),
    ('"Quick",.638,.041,.334,.078','"Quick",.54,.041,.43,.078'),
    ('Vector2.new(420,41)','Vector2.new(528,41)'),
    ('"Effects",0,0,.32,1','"Effects",.25,0,.24,1'),
    ('active(index,true)','local trials=button(strip,"Trials","Trials",0,0,.24,1,function() action("Trials") end)\n    active(trials,true)'),
    ('"Presets",.338,0,.32,1','"Presets",.5,0,.24,1'),
    ('"Shuffle",.677,0,.323,1','"Shuffle",.75,0,.25,1')
])
patch('Arena',[
    ('local selected,shot,cast,previous,menu','local Deck=require(rs:WaitForChild("MotionDeck"))\nlocal selected,shot,cast,previous,menu,trialMenu\nlocal duration=5'),
    ('local function neighbor(d)','local function neighbor(d)\n    if selected>1219 then return (selected-1220+d)%15+1220 end'),
    ('if index>19 and (not selected or selected<=19) then cycle=false end','if index>1219 and (not selected or selected<=1219) then cycle=true\n    elseif index>19 and index<=1219 and (not selected or selected<=19 or selected>1219) then cycle=false end'),
    ('''selected=(index-1)%1219+1
    shot=Atlas.get(selected)
    cast=F.new(shot.title,CFrame.identity,workspace,1227,lite)
    shot.build(cast)''','''selected=(index-1)%1234+1
    duration=selected>1219 and 5.05 or 4.62
    if selected>1219 then
        shot=Deck.get(selected-1219)
        cast=Deck.new(shot.trial,lite)
    else
        shot=Atlas.get(selected)
        cast=F.new(shot.title,CFrame.identity,workspace,1227,lite)
        shot.build(cast)
    end'''),
    ('else sub.Text=string.format("PRESET','elseif selected>1219 then sub.Text=string.format("BLENDER   /   TRIAL   %02d   OF   15",shot.trial)\n    else sub.Text=string.format("PRESET'),
    ('math.max(0,selected-19)','selected>1219 and 0 or math.max(0,selected-19)'),
    ('if cmd=="Browse" then','if cmd=="Trials" then trialMenu:toggle() return\n    elseif cmd=="Browse" then'),
    ('math.clamp(value,0,4.58)','math.clamp(value,0,duration-.04)'),
    ('local keys={B=', '''trialMenu=require(rs:WaitForChild("Trials"))(gui,hud,function(i) control("Shot",i) end,function() return selected end)
local keys={T="Trials",B='''),
    ('    if menu:isOpen() then','    if trialMenu:open() then if action=="Trials" then trialMenu:toggle() end return end\n    if menu:isOpen() then'),
    ('control("Shot",5)','control("Shot",1220)'),
    ('if menu:board(workspace.CurrentCamera)','if trialMenu:open() or menu:board(workspace.CurrentCamera)'),
    ('time>4.62','time>duration'),
    ('time/4.62','time/duration'),
    ('local d=V(math.sin(yaw),','''if shot.trial and view==1 then
        yaw=shot.trial==15 and .08 or .15
        if shot.trial==11 then
            local u=math.clamp((time*24-34)/44,0,1)
            yaw=.12+2.75*u*u*(3-2*u)
        end
    end
    local d=V(math.sin(yaw),'''),
    ('cam.CameraType,cam.FieldOfView','if shot.trial then dist=math.min(56,2.55*height) end\n    cam.CameraType,cam.FieldOfView'),
    ('bloom.Intensity=shot.bloom','''bloom.Intensity=shot.bloom
    bloom.Size=shot.trial and 24 or 43
    light.Ambient=shot.trial and rgb(128,140,155) or rgb(76,81,108)
    light.OutdoorAmbient=shot.trial and rgb(150,157,188) or rgb(96,109,148)
    gui:SetAttribute("Trial",shot.trial or 0)'''),
    ('(hud.Visible and .4 or 0)','(hud.Visible and (shot.trial and -.24 or .4) or 0)')
])
p=out/'Aftershock-Trials.rbxlx'
if len(xml.findall('.//ProtectedString'))!=19:
    raise ValueError('Unexpected number of embedded scripts')
payload=ET.tostring(xml.getroot(),encoding='utf-8',xml_declaration=False)
if sys.argv[1:]==['--check']:
    if payload!=p.read_bytes().replace(b'\r\n',b'\n'):
        raise SystemExit('Trials place is out of date. Rebuild with package.py')
    print('Matched',p.name,len(payload),'bytes')
elif not sys.argv[1:]:
    p.write_bytes(payload)
    print('Built',p,p.stat().st_size)
else:
    raise SystemExit('Usage: python package.py [--check]')
