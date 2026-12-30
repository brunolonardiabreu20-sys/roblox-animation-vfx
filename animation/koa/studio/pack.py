"""Build a local place from the non-executable animation cache and the Luau sources."""
from pathlib import Path
import base64
import json
import sys
import xml.etree.ElementTree as ET

HERE=Path(__file__).resolve().parent

def pack(directory,output):
    if output.exists() or output.suffix!='.rbxlx':
        raise SystemExit('Choose a fresh .rbxlx path')
    root=ET.Element('roblox',version='4')
    for value in ['null','nil']:ET.SubElement(root,'External').text=value
    serial=0
    def item(parent,kind,name,field=None,value=None):
        nonlocal serial
        serial+=1
        assert kind in ('Folder','Workspace','StarterPlayer','StarterPlayerScripts','LocalScript','ModuleScript',
                        'Script','ServerScriptService','ReplicatedStorage','IntValue','StringValue'),kind
        node=ET.SubElement(parent,'Item',{'class':kind,'referent':'Ref'+str(serial)})
        props=ET.SubElement(node,'Properties')
        ET.SubElement(props,'string',name='Name').text=name
        if field:ET.SubElement(props,field,name='Source' if field=='ProtectedString' else 'Value').text=str(value)
        return node
    def script(parent,name,kind,source):
        return item(parent,kind,name,'ProtectedString',(HERE/source).read_text(encoding='utf8') + "\n")
    item(root,'Workspace','Workspace')
    storage=item(root,'ReplicatedStorage','ReplicatedStorage')
    script(storage,'MotionPlayer','ModuleScript','MotionPlayer.luau')
    bank=item(storage,'Folder','KoaBank')
    players=item(root,'StarterPlayer','StarterPlayer')
    client=item(players,'StarterPlayerScripts','StarterPlayerScripts')
    script(client,'KoaViewer','LocalScript','Viewer.client.luau')
    service=item(root,'ServerScriptService','ServerScriptService')
    item(service,'Script','NoSpawn','ProtectedString','game:GetService("Players").CharacterAutoLoads = false')
    for i in range(1,17):
        key=f'{i:02}'
        shot=item(bank,'Folder',key)
        meta=(directory/(key+'.json')).read_text(encoding='utf8')
        data=(directory/(key+'.b64')).read_text(encoding='ascii')
        doc=json.loads(meta)
        assert len(doc['camera'])==doc['frames'] and doc['id']==key
        size=len(base64.b64decode(data,validate=True))
        assert size%20==0
        assert all(row[5] in (1,doc['frames']) and 0<=row[4]<=size-row[5]*20 for row in doc['tracks'])
        for name,content in [('Meta',meta),('Data',data)]:
            chunks=[content[j:j+48000] for j in range(0,len(content),48000)]
            item(shot,'IntValue',name,'int',len(chunks))
            for n,chunk in enumerate(chunks,1):item(shot,'StringValue',name+str(n),'string',chunk)
    with output.open('xb') as f:ET.ElementTree(root).write(f,encoding='utf-8',xml_declaration=False)
    print('Packed',output.name,output.stat().st_size,'bytes')

if __name__=='__main__':
    pack(*map(Path,sys.argv[1:]))
