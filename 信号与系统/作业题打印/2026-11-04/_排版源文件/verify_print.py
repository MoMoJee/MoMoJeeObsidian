from pathlib import Path
import json,subprocess,concurrent.futures,re,hashlib
from pypdf import PdfReader
from PIL import Image,ImageDraw
BASE=Path(__file__).resolve().parent.parent;QA=BASE/'_排版检查';WORK=BASE/'_排版源文件'
rows=json.loads((QA/'最终打印统计.json').read_text(encoding='utf-8'))
def render(r):
 bid=r['id'];folder=QA/('定稿逐页预览_'+bid);folder.mkdir(exist_ok=True)
 subprocess.run(['pdftoppm','-scale-to','1300','-png',r['path'],str(folder/'page')],capture_output=True,check=True)
 files=sorted(folder.glob('page-*.png'))
 assert len(files)==r['print_sides']
 for first in range(0,len(files),6):
  canvas=Image.new('RGB',(2000,2220),'#dddddd');draw=ImageDraw.Draw(canvas)
  for j,p in enumerate(files[first:first+6]):
   im=Image.open(p).convert('RGB');im.thumbnail((985,695));x=j%2*1000+(1000-im.width)//2;y=j//2*740+30;canvas.paste(im,(x,y));draw.text((j%2*1000+15,j//2*740+10),f'{bid} / PDF {first+j+1}',fill='black')
  canvas.save(QA/(bid+'_总览_'+str(first//6+1)+'.jpg'),quality=90)
 # Sharp samples: question/diagram/detailed derivation and last page.
 picks=sorted(set([min(2,r['print_sides']),max(2,r['print_sides']//2),r['print_sides']]))
 for p in picks:
  subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-scale-to','2400','-singlefile','-png',r['path'],str(QA/(bid+'_样张_'+str(p)))],capture_output=True,check=True)
 return {'id':bid,'all_pages_rendered':len(files),'samples':picks}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:results=list(pool.map(render,rows))
manifest=json.loads((WORK/'manifest.json').read_text(encoding='utf-8'))
for book in manifest:
 for item in book['files']:assert item['retained_math_blocks']>=item['source_math_blocks'],item['path']+'数学块丢失'
for r in rows:
 rd=PdfReader(r['path']);text=''.join(p.extract_text() or '' for p in rd.pages)
 assert not any(x in text for x in ['[!success]','![[','.excalidraw']),r['id']+'含未解析嵌入'
 assert rd.trailer['/Root']['/ViewerPreferences']['/Duplex']=='/DuplexFlipShortEdge'
 assert r['bookmarks']==r['questions']
(QA/'页面检查结果.json').write_text(json.dumps({'renders':results,'math_blocks_retained':True,'bookmarks_complete':True,'unresolved_embeds':False},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(results,ensure_ascii=False))
