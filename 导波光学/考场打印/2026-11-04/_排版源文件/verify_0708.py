from pathlib import Path
import json,re,subprocess,concurrent.futures
from pypdf import PdfReader
from PIL import Image,ImageDraw
B=Path(__file__).resolve().parent.parent;Q=B/'_排版检查'/'07_08双页复核';Q.mkdir(exist_ok=True)
rows=[r for r in json.loads((B/'_排版检查'/'精简打印版'/'最终打印统计.json').read_text(encoding='utf-8')) if r['id'] in ['07','08']]
def verify(r):
 bid=r['id'];p=Path(r['path']);orig=PdfReader(B/(bid+'_'+r['title']+'.pdf'));final=PdfReader(p)
 norm=lambda reader:re.sub(r'\s+','',''.join(pg.extract_text() or '' for pg in reader.pages))
 assert norm(orig)==norm(final)
 d=Q/bid;d.mkdir(exist_ok=True)
 subprocess.run(['pdftoppm','-scale-to','1100','-png',str(p),str(d/'p')],check=True,capture_output=True)
 subprocess.run(['pdftoppm','-f','30' if bid=='07' else '21','-l','30' if bid=='07' else '21','-scale-to','2400','-singlefile','-png',str(p),str(Q/(bid+'_样张'))],check=True,capture_output=True)
 files=sorted(d.glob('p-*.png'))
 for first in range(0,len(files),9):
  canvas=Image.new('RGB',(2100,1620),'#dddddd');draw=ImageDraw.Draw(canvas)
  for j,path in enumerate(files[first:first+9]):
   im=Image.open(path).convert('RGB');im.thumbnail((690,500));x=j%3*700+(700-im.width)//2;y=j//3*540+35;canvas.paste(im,(x,y));draw.text((j%3*700+10,j//3*540+8),bid+' / '+str(first+j+1),fill='black')
  canvas.save(Q/(bid+'_总览_'+str(first//9+1)+'.jpg'),quality=88)
 assert len(files)==r['print_sides']
 return {'id':bid,'pages':len(final.pages),'all_pages_rendered':len(files),'text_identical':True,'bookmarks':len(final.outline)}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(verify,rows))
(Q/'检查结果.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(results,ensure_ascii=False))
