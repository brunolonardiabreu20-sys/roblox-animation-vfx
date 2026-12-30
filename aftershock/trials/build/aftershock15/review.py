from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,sys
r=Path(__file__).resolve().parent
out=r.parents[1]/'outputs'/'Aftershock15'
def font(n,bold=True):
    for face in ('segoeuib.ttf' if bold else 'seguisb.ttf','DejaVuSans-Bold.ttf','Arial Bold.ttf'):
        try:
            return ImageFont.truetype(face,n)
        except OSError:
            continue
    return ImageFont.load_default(size=n)
def sheet():
    img=Image.new('RGB',(1504,5*303+110),'#090f1f')
    d=ImageDraw.Draw(img)
    d.text((19,15),'AFTERSHOCK',font=font(37),fill='#F0F4FF')
    d.text((21,62),'BLENDER     /     THREE-DIMENSIONAL EFFECTS     +     MOTION STUDIES',font=font(16),fill='#96BFDA')
    d.text((1479,32),'15   /   CHALLENGES',font=font(22),anchor='ra',fill='#7DEADA')
    for j in range(15):
        meta=json.loads((r/'cache'/f'{j+1}.json').read_text())
        p=r/'peaks'/('%02d_%03d.png'%(j+1,meta['peak']))
        final=r/'reel'/('%02d_%03d.png'%(j+1,meta['peak']+1))
        if final.exists():p=final
        if not p.exists():raise FileNotFoundError(f'Render the preview for shot {j+1} before making the sheet')
        x,y=16+(j%3)*496,105+j//3*303
        img.paste(Image.open(p).resize((480,270),Image.Resampling.LANCZOS),(x,y))
        d.text((x+3,y+271),'%02d'%(j+1),font=font(16),fill='#'+meta['accent'])
        d.text((x+38,y+270),meta['title'],font=font(17),fill='#F1F4FF')
    img.save(out/'Contact-Sheet.jpg',quality=95,subsampling=0)
if __name__=='__main__':sheet()
