"""Copy the playback module and shot 09 from a Koa Lab place into an insertable model."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent


def named(node, name):
    return next(item for item in node.findall('Item')
                if item.findtext('Properties/string[@name="Name"]') == name)


def new(parent, kind, name):
    item = ET.SubElement(parent, 'Item', {'class': kind, 'referent': 'Hatch' + name})
    props = ET.SubElement(item, 'Properties')
    ET.SubElement(props, 'string', name='Name').text = name
    return item


def extract(place, target):
    if target.suffix != '.rbxmx':
        raise ValueError('Choose a fresh .rbxmx file')
    storage = named(ET.parse(place).getroot(), 'ReplicatedStorage')
    root = ET.Element('roblox', version='4')
    for value in ('null', 'nil'):
        ET.SubElement(root, 'External').text = value
    kit = new(root, 'Folder', 'KoaHatch')
    kit.append(named(storage, 'MotionPlayer'))
    bank = new(kit, 'Folder', 'KoaBank')
    bank.append(named(named(storage, 'KoaBank'), '09'))
    module = new(kit, 'ModuleScript', 'PlayHatch')
    source = (HERE / 'PlayHatch.luau').read_text(encoding='utf-8')
    ET.SubElement(module.find('Properties'), 'ProtectedString', name='Source').text = source
    with target.open('xb') as f:
        ET.ElementTree(root).write(f, encoding='utf-8', xml_declaration=False)
    print('Packed', target.name, target.stat().st_size, 'bytes')


if __name__ == '__main__':
    extract(*map(Path, sys.argv[1:]))
