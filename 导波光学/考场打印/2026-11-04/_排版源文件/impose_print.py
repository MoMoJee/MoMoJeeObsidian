from pathlib import Path
import json,copy,math,concurrent.futures,subprocess,xml.etree.ElementTree as ET
from pypdf import PdfReader,PdfWriter,PageObject,Transformation
from pypdf.generic import NameObject,DictionaryObject,DecodedStreamObject
from PIL import Image,ImageDraw,ImageFont
BASE=Path(__file__).resolve().parent.parent
FINAL=BASE/'精简打印版';FINAL.mkdir(exist_ok=True)
QA=BASE/'_排版检查'/'精简打印版';QA.mkdir(exist_ok=True)
BOOKS=json.loads((BASE/'_排版源文件'/'manifest.json').read_text(encoding='utf-8'))
SMALL={'02','03','04','05','06','07','08'}
W,H=841.889764,595.275591

def outlines(reader,writer,items,small,parent=None):
 last=None
 for item in items:
  if isinstance(item,list):outlines(reader,writer,item,small,last or parent)
  else:
   try:
    n=reader.get_destination_page_number(item)
    if n is not None:last=writer.add_outline_item(item.title,n//2 if small else n,parent=parent)
   except (KeyError,ValueError):pass

def build(b):
 bid=b['id'];small=bid in SMALL;src=BASE/(bid+'_'+b['title']+'.pdf');reader=PdfReader(src);writer=PdfWriter()
 if small:
  for first in range(0,len(reader.pages),2):
   page=PageObject.create_blank_page(width=W,height=H)
   for j in range(2):
    if first+j>=len(reader.pages):break
    pg=copy.copy(reader.pages[first+j]);pg.pop(NameObject('/Annots'),None)
    pw,ph=float(pg.mediabox.width),float(pg.mediabox.height)
    scale=min(W/2/pw,H/ph);tx=j*W/2+(W/2-pw*scale)/2;ty=(H-ph*scale)/2
    page.merge_transformed_page(pg,Transformation().scale(scale).translate(tx,ty),expand=False)
   stream=DecodedStreamObject();stream.set_data(('q 0.80 G 0.25 w %.4f 14 m %.4f %.4f l S Q'%(W/2,W/2,H-14)).encode('ascii'))
   page.merge_page(PageObject.create_blank_page(width=W,height=H)) if False else None
   existing=page.get_contents();combined=DecodedStreamObject();combined.set_data((existing.get_data() if existing is not None else b'')+b'\n'+stream.get_data());page[NameObject('/Contents')]=combined
   writer.add_page(page)
  outlines(reader,writer,reader.outline,True)
 else:writer.clone_document_from_reader(reader)
 flip='/DuplexFlipShortEdge' if small else '/DuplexFlipLongEdge'
 writer.root_object[NameObject('/ViewerPreferences')]=DictionaryObject({NameObject('/Duplex'):NameObject(flip),NameObject('/PrintScaling'):NameObject('/None')})
 writer.add_metadata({'/Title':'导波光学 · '+bid+' · '+b['title']+('（横向双页，短边翻页）' if small else '（竖向单页，长边翻页）'),'/Subject':'A4；每张1页；实际大小；'+('横向、双面短边翻页' if small else '竖向、双面长边翻页')})
 suffix='_横向双页_短边翻页' if small else '_竖向单页_长边翻页'
 dest=FINAL/(bid+'_'+b['title']+suffix+'.pdf')
 with dest.open('wb') as f:writer.write(f)
 check=PdfReader(dest);sizes=set((round(float(p.mediabox.width),2),round(float(p.mediabox.height),2),p.get('/Rotate',0)) for p in check.pages)
 assert len(check.pages)==(math.ceil(len(reader.pages)/2) if small else len(reader.pages))
 assert all((w>h)==small for w,h,rot in sizes)
 assert check.trailer['/Root']['/ViewerPreferences']['/Duplex']==flip
 return {'id':bid,'title':b['title'],'path':str(dest),'original_pages':len(reader.pages),'print_sides':len(check.pages),'sheets_duplex':math.ceil(len(check.pages)/2),'layout':'横向双页' if small else '竖向单页','flip':'短边翻页' if small else '长边翻页','sizes':list(sizes),'bookmarks':len(check.outline)}

previous={r['id']:r for r in json.loads((QA/'最终打印统计.json').read_text(encoding='utf-8'))} if (QA/'最终打印统计.json').exists() else {}
results=[build(b) if b['id'] in {'07','08'} or b['id'] not in previous else previous[b['id']] for b in BOOKS]
(QA/'最终打印统计.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
lines=['# 导波光学考场资料打印说明','','按下表选取8个PDF打印，每册单独装订。07、08使用文件名含“横向双页_短边翻页”的新版；同目录旧竖向版保留备查，不重复打印。','','**统一选择A4、双面、每张1页、实际大小（100%）。02—08册已经把原来的两页合在一面，不要再次选择每张2页。**','','|册号|内容|PDF面数|双面纸张|方向与版式|翻页方式|','|---|---|---:|---:|---|---|']
for r in results:lines.append(f"|{r['id']}|{r['title']}|{r['print_sides']}|{r['sheets_duplex']}|{r['layout']}|{r['flip']}|")
lines+=['',f"合计 **{sum(r['print_sides'] for r in results)}面，按8册分别双面打印共{sum(r['sheets_duplex'] for r in results)}张A4纸**。",'','- 横向双页册按正常顺序从左页读到右页；最后一面若只有左页，右页留空。','- 页眉第一行标笔记编号、题号或资料名称，第二行标该页的小节；同页有多节时显示该页后部小节。','- 页脚、目录及跨册引用沿用合版前的原页码。缩印版一面上会有两个原页码，可按页码直接找左半页或右半页。','- 02—08册均为横向短边翻页；01册为竖向长边翻页。PDF内已写入翻页建议，打印窗口仍需核对。','- 第三章正文范围为3.0—3.3，范围外内容未编入。','- 原始笔记、图片与原版PDF均保留。']
(FINAL/'打印说明.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps(results,ensure_ascii=False,indent=2),flush=True)
