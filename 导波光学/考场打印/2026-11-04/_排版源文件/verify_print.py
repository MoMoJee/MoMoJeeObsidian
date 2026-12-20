from pathlib import Path
import subprocess,concurrent.futures,json,math,re,xml.etree.ElementTree as ET,hashlib
from PIL import Image,ImageOps,ImageDraw,ImageFont
from pypdf import PdfReader
BASE=Path(__file__).resolve().parent.parent;WORK=BASE/'_排版源文件';QA=BASE/'_排版检查';REND=QA/'页面预览';REND.mkdir(exist_ok=True)
books=json.loads((WORK/'manifest.json').read_text(encoding='utf-8'))
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',22)

def render(b):
 bid=b['id'];p=BASE/(bid+'_'+b['title']+'.pdf');d=REND/bid;d.mkdir(exist_ok=True)
 subprocess.run(['pdftoppm','-scale-to','850','-png',str(p),str(d/'page')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
 subprocess.run(['pdftotext','-bbox-layout',str(p),'bbox.html'],cwd=d,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
 files=sorted(d.glob('page-*.png'));sheets=[]
 for batch in range(0,len(files),12):
  selected=files[batch:batch+12];canvas=Image.new('RGB',(1280,1880),'#d7d7d7');draw=ImageDraw.Draw(canvas)
  for i,impath in enumerate(selected):
   im=Image.open(impath).convert('RGB');im.thumbnail((310,433))
   x=(i%4)*320+(320-im.width)//2;y=(i//4)*625+32
   canvas.paste(im,(x,y));draw.text(((i%4)*320+12,(i//4)*625+5),bid+' / '+str(batch+i+1),font=font,fill='black')
  dst=QA/(bid+'_总览_'+str(batch//12+1).zfill(2)+'.jpg');canvas.save(dst,quality=88);sheets.append(str(dst))
 tree=ET.parse(d/'bbox.html');ns={'x':'http://www.w3.org/1999/xhtml'};bad=[]
 pages=tree.findall('.//x:page',ns)
 for n,page in enumerate(pages,1):
  width=float(page.attrib['width']);height=float(page.attrib['height'])
  for word in page.findall('.//x:word',ns):
   x1,y1,x2,y2=[float(word.attrib[k]) for k in ['xMin','yMin','xMax','yMax']]
   if x1<-1 or y1<-1 or x2>width+1 or y2>height+1:bad.append({'page':n,'text':word.text,'bbox':[x1,y1,x2,y2]})
 reader=PdfReader(p)
 return {'id':bid,'pages':len(files),'images_rendered':len(files),'page_edge_violations':bad,'pdf_bookmarks':len(reader.outline),'contact_sheets':sheets}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 results=list(pool.map(render,books))
for row in results:print(json.dumps(row,ensure_ascii=False),flush=True)
(QA/'render_audit.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
# Check no source note changed while compiling, including files user may still edit.
hashes=json.loads((QA/'source_hashes.json').read_text(encoding='utf-8'));changed=[]
for p,h in hashes.items():
 if hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h:changed.append(p)
(QA/'source_stability.json').write_text(json.dumps({'changed_since_snapshot':changed},ensure_ascii=False,indent=2),encoding='utf-8')
print('CHANGED',changed)
