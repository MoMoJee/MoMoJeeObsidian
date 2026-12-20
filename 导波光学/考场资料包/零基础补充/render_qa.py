from pathlib import Path
import subprocess,json
from PIL import Image,ImageOps,ImageDraw
G=Path(__file__).resolve().parent;Q=G/'排版检查';Q.mkdir(exist_ok=True)
r=json.loads((Q/'指南统计.json').read_text(encoding='utf-8'))
for key in ['screen','print']:
 dest=Q/key;dest.mkdir(exist_ok=True)
 subprocess.run(['pdftoppm','-png','-scale-to','1450',r[key],str(dest/'page')],check=True,capture_output=True)
 pages=sorted(dest.glob('page-*.png'))
 for start in range(0,len(pages),6):
  cellw,cellh=(520,760) if key=='screen' else (760,565)
  out=Image.new('RGB',(cellw*3,cellh*2),'#dfe4ea');draw=ImageDraw.Draw(out)
  for j,p in enumerate(pages[start:start+6]):
   im=Image.open(p).convert('RGB');im.thumbnail((cellw-20,cellh-35))
   x=(j%3)*cellw+(cellw-im.width)//2;y=(j//3)*cellh+25
   out.paste(im,(x,y));draw.text(((j%3)*cellw+12,(j//3)*cellh+6),p.stem,fill='black')
  out.save(Q/(key+'_contact_'+str(start//6+1)+'.jpg'),quality=90)
print('Rendered all pages and contact sheets.')
