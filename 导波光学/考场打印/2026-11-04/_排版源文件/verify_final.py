from pathlib import Path
import json,hashlib,re,concurrent.futures,subprocess,xml.etree.ElementTree as ET
from pypdf import PdfReader
from PIL import Image,ImageDraw,ImageFont
BASE=Path(__file__).resolve().parent.parent
QA=BASE/'_排版检查'/'精简打印版';QA.mkdir(exist_ok=True)
rows=json.loads((QA/'最终打印统计.json').read_text(encoding='utf-8'))
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',24)
def verify(r):
 bid=r['id'];p=Path(r['path']);d=QA/bid;d.mkdir(exist_ok=True)
 subprocess.run(['pdftoppm','-scale-to','1100','-png',str(p),str(d/'p')],check=True,capture_output=True)
 subprocess.run(['pdftotext','-bbox-layout',str(p),'bbox.html'],cwd=d,check=True,capture_output=True)
 ns={'x':'http://www.w3.org/1999/xhtml'};tree=ET.parse(d/'bbox.html');bad=[]
 for n,pg in enumerate(tree.findall('.//x:page',ns),1):
  w,h=float(pg.attrib['width']),float(pg.attrib['height'])
  for word in pg.findall('.//x:word',ns):
   x1,y1,x2,y2=[float(word.attrib[k]) for k in ['xMin','yMin','xMax','yMax']]
   if x1<-1 or y1<-1 or x2>w+1 or y2>h+1:bad.append({'page':n,'text':word.text,'box':[x1,y1,x2,y2]})
 files=sorted(d.glob('p-*.png'));sheets=[]
 for first in range(0,len(files),9):
  canvas=Image.new('RGB',(2100,1620),'#d0d0d0');draw=ImageDraw.Draw(canvas)
  for j,path in enumerate(files[first:first+9]):
   im=Image.open(path).convert('RGB');im.thumbnail((690,500));x=(j%3)*700+(700-im.width)//2;y=(j//3)*540+35
   canvas.paste(im,(x,y));draw.text(((j%3)*700+8,(j//3)*540+5),bid+' / '+str(first+j+1),font=font,fill='black')
  dest=QA/(bid+'_final_'+str(first//9+1).zfill(2)+'.jpg');canvas.save(dest,quality=88);sheets.append(str(dest))
 reader=PdfReader(p);original=PdfReader(BASE/(bid+'_'+r['title']+'.pdf'))
 orig=''.join(re.sub(r'\s+','',pg.extract_text() or '') for pg in original.pages)
 final=''.join(re.sub(r'\s+','',pg.extract_text() or '') for pg in reader.pages)
 same=orig==final
 if not same:
  # Content-stream merging can change whitespace only; exact normalized text is required here.
  (d/'text_difference.txt').write_text('ORIGINAL\n'+orig+'\nFINAL\n'+final,encoding='utf-8')
 return {'id':bid,'rendered_pages':len(files),'edge_violations':bad,'normalized_text_identical':same,'original_characters':len(orig),'final_characters':len(final),'contact_sheets':sheets}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 results=list(pool.map(verify,rows))
(QA/'最终核验.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
hashes=json.loads((BASE/'_排版检查'/'source_hashes.json').read_text(encoding='utf-8'))
changed=[p for p,h in hashes.items() if hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h]
(QA/'原始笔记稳定性.json').write_text(json.dumps({'changed':changed},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'books':results,'source_files_changed':changed},ensure_ascii=False,indent=2))
