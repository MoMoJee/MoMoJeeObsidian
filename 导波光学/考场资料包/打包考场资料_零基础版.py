from pathlib import Path
import json,zipfile,hashlib,re,html,math,datetime,sys,posixpath,io
sys.stdout.reconfigure(encoding="utf-8")
from urllib.parse import quote,unquote
from html.parser import HTMLParser
from pypdf import PdfReader
ROOT=Path(r'D:/PROJECTS/MoMoJeeObsidian/MoMoJeeOsidian')
SUB=ROOT/'导波光学';SRC=SUB/'考场打印/2026-11-04';OUT=Path(__file__).resolve().parent
STEM='导波光学_阶段考试离线全套_2026-11-04_含零基础套用指南_v2';TOP=STEM
DEST=OUT/(STEM+'.zip')
if DEST.exists():raise FileExistsError('目标ZIP已存在，未覆盖 '+str(DEST))
entries={};records=[];topics=[];books=[];catalog=[]

def add_file(p,rel,category):
 data=p.read_bytes()
 if rel in entries:raise ValueError('重复包内路径 '+rel)
 entries[rel]=data
 records.append({'path':rel,'category':category,'source':p.relative_to(ROOT).as_posix(),'size':len(data),'sha256':hashlib.sha256(data).hexdigest()})
 return rel

def generated(rel,text):
 if rel in entries:raise ValueError(rel)
 entries[rel]=text.encode('utf-8')

def flatten_outlines(reader,items,book,parent=''):
 for x in items:
  if isinstance(x,list):flatten_outlines(reader,x,book,parent)
  else:
   page=reader.get_destination_page_number(x)
   if page is not None:topics.append({'title':x.title,'book':book['id'],'bookTitle':book['title'],'path':book['screen'],'page':page+1})

stats=json.loads((SRC/'_排版检查/精简打印版/最终打印统计.json').read_text(encoding='utf-8'))
manifest=json.loads((SRC/'_排版源文件/manifest.json').read_text(encoding='utf-8'))
for r in stats:
 bid=r['id'];p=Path(r['path']);rd=PdfReader(p)
 assert len(rd.pages)==r['print_sides']
 assert all((float(pg.mediabox.width)>float(pg.mediabox.height))==(bid!='01') for pg in rd.pages)
 print_path=add_file(p,'01_最终打印版/'+p.name,'最终打印版')
 screen_source=SRC/(bid+'_'+r['title']+'.pdf');screen=add_file(screen_source,'02_屏幕阅读版/'+screen_source.name,'屏幕阅读版');reader=PdfReader(screen_source)
 assert len(reader.pages)==r['original_pages']
 b={'id':bid,'title':r['title'],'print':print_path,'screen':screen,'sides':len(rd.pages),'sheets':math.ceil(len(rd.pages)/2),'pages':len(reader.pages),'flip':r['flip']};books.append(b)
 flatten_outlines(reader,reader.outline,b)
 # Expanded Markdown is included with its actual referenced images and printable PDF links.
 md=(SRC/'_排版源文件'/(bid+'_展开稿.md')).read_text(encoding='utf-8')
 generated('05_展开Markdown/'+bid+'_'+r['title']+'.md',md)


# Ninth book explains when and how to reuse the 21 original problems.
G=OUT/'零基础补充';gr=json.loads((G/'排版检查/指南统计.json').read_text(encoding='utf-8'))
gprint=add_file(Path(gr['print']),'01_最终打印版/'+Path(gr['print']).name,'零基础指南打印版')
gscreen=add_file(Path(gr['screen']),'02_屏幕阅读版/'+Path(gr['screen']).name,'零基础指南屏幕版')
gb={'id':'09','title':'零基础原题识别与公式套用指南','print':gprint,'screen':gscreen,'sides':gr['print_sides'],'sheets':gr['sheets_duplex'],'pages':gr['source_pages'],'flip':'短边翻页'}
books.append(gb);guide_reader=PdfReader(Path(gr['screen']));flatten_outlines(guide_reader,guide_reader.outline,gb)
add_file(G/'09_零基础原题识别与公式套用指南.md','05_展开Markdown/09_零基础原题识别与公式套用指南.md','零基础指南Markdown')

# Keep every original course PDF available, including later chapters labelled as backup.
for category,folder in [('教学讲义','教学讲义'),('习题答案','习题答案'),('教材','教材')]:
 for p in sorted((SUB/folder).rglob('*.pdf')):
  rel='03_课程原件备查/'+category+'/'+p.relative_to(SUB/folder).as_posix()
  add_file(p,rel,'课程原件备查')
  rd=PdfReader(p)
  stem=p.stem
  earlier=any(x in stem for x in ['第一章','第二章','第三章','第四章','第2章']) or category=='教材'
  label=('全书备查' if category=='教材' else '范围内原件，完整文件可能含后续小节' if earlier else '后续章节或补充材料备查')
  catalog.append({'title':p.name,'category':category,'path':rel,'pages':len(rd.pages),'scope':label})

# Make expanded Markdown self-contained; link printref targets back to local screen PDFs.
page_map=json.loads((SRC/'_排版源文件/page_map.json').read_text(encoding='utf-8'))
by_id={b['id']:b for b in books}
used_assets=set();unresolved=[]
for rel in list(entries):
 if not rel.startswith('05_展开Markdown/') or not rel.endswith('.md'):continue
 text=entries[rel].decode('utf-8')
 for image in re.findall(r'!\[[^]]*\]\((images/[^)]+)\)',text):used_assets.add(image)
 def convert_ref(m):
  label,bid,key=m.groups();pg=page_map.get(key)
  if pg is None:unresolved.append((bid,key));raise ValueError('页码无法解析 '+key)
  return '['+label+'](../'+quote(by_id[bid]['screen'],safe='/')+'#page='+str(pg)+')'
 text=re.sub(r'\[([^]]+)\]\(printref:([^:]+):([^)]+)\)',convert_ref,text)
 entries[rel]=text.encode('utf-8')
for image in sorted(used_assets):add_file(SRC/'_排版源文件'/image,'05_展开Markdown/'+image,'Markdown配图')

# Include the exact audit and scope notes for consultation and known source corrections.
for p in [SRC/'精简打印版/打印说明.md',SRC/'_排版检查/公式覆盖核查/第二章覆盖核查.md',SRC/'_排版检查/公式覆盖核查/第三章_公式覆盖审计.md',SUB/'不考的.md']:
 add_file(p,'04_范围与公式核对/'+p.name,'范围与核对记录')
for p in sorted((SUB/'阶段复习').glob('*.md')):
 add_file(p,'06_复习原稿备查/'+p.name,'复习Markdown原稿')
# Original review drafts contain Obsidian links; direct-use routes are the self-contained PDFs.

lines=['导波光学考场离线资料包','2026年11月4日整理','','【解压后先打开】00_考场入口.html','入口可离线按题名或知识点搜索，点击即可打开单页PDF并跳至对应页。若PDF阅读器未自动跳页，按入口显示的页码手动输入即可。','纸质考试请提前打印01_最终打印版；电子考试可直接打开02_屏幕阅读版中的PDF。','','【快速找文件】','公式、符号、背诵与路线 → 01册','五道大题训练与四章模拟题 → 02册','第一、二章正文与补充推导 → 03册','第三章正文至3.3 → 04册','第四章正文 → 05册','第二章详细大题 → 06册','第三章详细大题 → 07册','第四章详细大题 → 08册','','【打印设置】','01册：A4竖向、双面长边翻页、每张1页、100%实际大小。','02—08册：A4横向、双面短边翻页、每张1页、100%实际大小。文件已经左右合版，不要再次选每张2页。','目录与交叉引用使用半页下方的原页码；每面先左后右。',f"最终8册共{sum(b['sides'] for b in books)}面，分别双面打印共{sum(b['sheets'] for b in books)}张A4纸。",'','【本次阶段考范围】','主资料依已确定范围整理：第一章作为相关概念；第二章；第三章3.0—3.3；第四章。第一章不单独出题，考试为5道计算或推导大题。','不考完整WKB方法；3.3内的相位积分条件仍在资料中。','03_课程原件备查收录现有全部课程PDF，包含第五至八章及完整第三章讲义，供备查；不要据此扩大本次考试范围。','','【已知原件勘误】','第二章公式推导原PDF末尾程函推导存在错误。应以06册正确叉乘消元为准，正确结论为 |∇φ|²=n²，正折射率时 |∇φ|=n。','推导原件的逐行中间式可在03_课程原件备查/教学讲义/第二章公式推导.pdf、第三章公式推导.pdf查询；04_范围与公式核对记录了主册对应位置和差异。','','【各目录用途】','01_最终打印版：唯一一套最终8册，07和08使用横向新版。','02_屏幕阅读版：同内容竖向单页，适合电子阅读、书签定位和放大。','03_课程原件备查：讲义、公式推导、习题答案及教材原PDF。','04_范围与公式核对：打印说明、范围和公式覆盖记录。','05_展开Markdown：8册展开正文及所需图片；公式需支持LaTeX的Markdown阅读器。','06_复习原稿备查：原始复习Markdown，使用Obsidian内部链接，直接查阅优先用PDF。','','【使用方式】','完整解压压缩包后再打开入口，保持目录结构。直接使用PDF无需网络、Obsidian、LaTeX或Python。','入口与所有资料均在压缩包内，未依赖原电脑的D盘路径。','资料清单_SHA256.json记录文件列表和校验值；打包时已逐项核对压缩包中的文件字节。']
generated('00_先读我_使用与打印说明.txt','\r\n'.join(lines))

# Offline single-file navigation, with a searchable index of all book outline entries.
def link(p,label,page=None):return '<a href="'+html.escape(quote(p,safe='/')+('#page='+str(page) if page else ''),quote=True)+'">'+html.escape(label)+'</a>'
book_cards=[]
for b in books:
 book_cards.append('<article class="book"><h3>'+b['id']+' · '+html.escape(b['title'])+'</h3><p>'+link(b['screen'],'屏幕阅读版')+'　'+link(b['print'],'最终打印版')+'</p><small>单页版 '+str(b['pages'])+' 页 · 打印 '+str(b['sides'])+' 面 / '+str(b['sheets'])+' 张 · '+b['flip']+'</small></article>')
topic_rows=[]
for t in topics:
 search=html.escape(t['title']+' '+t['book']+' '+t['bookTitle'],quote=True)
 topic_rows.append('<li class="topic" data-search="'+search+'">'+link(t['path'],t['title'],t['page'])+'<span>'+t['book']+'册 · 第'+str(t['page'])+'页</span></li>')
original_rows=[]
for c in catalog:
 original_rows.append('<li class="topic" data-search="'+html.escape(c['title']+' '+c['category']+' '+c['scope'],quote=True)+'">'+link(c['path'],c['title'])+'<span>'+html.escape(c['category']+' · '+str(c['pages'])+'页 · '+c['scope'])+'</span></li>')
HTML='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>导波光学 · 考场离线入口</title><style>*{box-sizing:border-box}body{margin:0;background:#f2f5f7;color:#20313f;font:16px/1.65 "Microsoft YaHei",sans-serif}main{max-width:1180px;margin:auto;padding:30px 24px}h1{margin:0 0 6px;font-size:30px}h2{margin:28px 0 12px}p{margin:8px 0}a{color:#155787;text-decoration:none}a:hover{text-decoration:underline}.muted,small{color:#566977}.note{background:#fff4d9;border-left:4px solid #b98415;padding:12px 16px;margin:16px 0}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}.book{background:white;border:1px solid #d7dfe6;border-radius:8px;padding:16px}.book h3{font-size:17px;margin:0 0 10px}input{width:100%;padding:14px;border:1px solid #9dafbd;border-radius:7px;font-size:17px}ul{padding:0;list-style:none}.topic{background:#fff;margin:5px 0;padding:10px 14px;border-radius:5px;break-inside:avoid}.topic span{display:block;font-size:13px;color:#60717e}.search{position:sticky;top:0;background:#f2f5f7;padding:10px 0;z-index:2}.count{font-size:14px;color:#566977}footer{margin:25px 0;font-size:13px;color:#60717e}[hidden]{display:none!important}</style><main><h1>导波光学 · 考场离线入口</h1><p class="muted">2026年11月4日 · 完整解压后使用 · PDF可直接打开，无需联网</p><div class="note"><strong>考试范围</strong>：第二章、第三章至3.3、第四章；第一章提供相关概念。完整WKB方法不考。下方原件备查包含后续章节，请按范围使用。<br><strong>原件勘误</strong>：第二章公式推导末尾程函推导有误，以06册为准，正确式为 |∇φ|²=n²。</div><p>查公式优先01册；查推导或计算题优先06—08册。目录搜索结果直达<strong>屏幕阅读版</strong>对应页。</p><h2>8册主资料</h2><section class="cards">@CARDS@</section><div class="search"><input id="q" type="search" placeholder="搜索知识点、公式名称、题号，例如 TE、截止、色散、3-D02" aria-label="搜索资料"><div id="count" class="count"></div></div><h2>知识点与题目目录</h2><ul>@TOPICS@</ul><h2>讲义、习题答案和教材原件</h2><ul>@ORIGINALS@</ul><h2>使用与打印说明</h2><p>01册：A4竖向、双面长边翻页。02—08册：A4横向、双面短边翻页。全部选择每张1页、100%实际大小。8册共291面，分册双面打印148张。</p><p>@README@</p><footer>如果PDF阅读器未按链接跳页，请按搜索结果显示的页码手动输入。资料均在本目录，入口不加载网络资源。</footer></main><script>const input=document.getElementById('q');const rows=[...document.querySelectorAll('.topic')];function update(){const terms=input.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);let n=0;rows.forEach(row=>{const show=terms.every(t=>row.dataset.search.toLocaleLowerCase().includes(t));row.hidden=!show;if(show)n++});document.getElementById('count').textContent='显示 '+n+' / '+rows.length+' 个条目'}input.addEventListener('input',update);update();</script></html>'''
HTML=HTML.replace('@CARDS@',''.join(book_cards)).replace('@TOPICS@',''.join(topic_rows)).replace('@ORIGINALS@',''.join(original_rows)).replace('@README@',link('00_先读我_使用与打印说明.txt','打开完整使用说明'))
generated('00_考场入口.html',HTML)



# Dedicated original-question entry pages show the teacher's actual screenshot.
question_specs=[
 ('2.1','第二章/1.md',['2-D01']),('2.2','第二章/2.md',['2-D02']),('2.3','第二章/3.md',['2-D03']),('2.4','第二章/4.md',['2-D04']),('2.5','第二章/5.md',['2-D19','2-C02']),('2.6','第二章/6.md',['2-D16','2-C04']),('2.7','第二章/7.md',['2-D05']),('2.8','第二章/8.md',['2-D06']),
 ('3.1','第三章/习题 3.1.md',['3-D01']),('3.2','第三章/习题 3.2.md',['3-D02']),('3.3','第三章/习题 3.3.md',['3-C01']),('3.4','第三章/习题 3.4.md',['3-C02']),('3.5','第三章/习题 3.5.md',['3-C03']),('3.6','第三章/习题 3.6.md',['3-D07']),('3.7','第三章/习题 3.7.md',['3-D10']),
 ('4.1','第四章/习题 4.1.md',['4-D01']),('4.2','第四章/习题 4.2.md',['4-D04','4-D05','4-D06']),('4.3','第四章/习题 4.3.md',['4-D07','4-D08']),('4.4','第四章/习题 4.4.md',['4-D09']),('4.5','第四章/习题 4.5.md',['4-D10','4-D11']),('4.6','第四章/习题 4.6.md',['4-D12','4-D13'])]
qrecords=[]
for qid,relpath,codes in question_specs:
 p=SUB/'作业'/relpath;text=p.read_text(encoding='utf-8-sig')
 match=re.search(r'^##?\s*题目(?:文字|（文字版）)?\s*\n(.*?)(?=\n##?\s*(?:解题|解答)|\Z)',text,re.S|re.M)
 assert match,'没有题目文字 '+str(p)
 question=match[1].strip()
 ordinary=[x.split('|')[0] for x in re.findall(r'!\[\[([^]]+)\]\]',text) if re.search(r'\.(?:png|jpg|jpeg)$',x.split('|')[0],re.I)]
 assert ordinary,'没有原题截图 '+qid
 image=ordinary[0];candidates=[p.parent/image,ROOT/'others'/image,SUB/image]
 picture=next((x for x in candidates if x.is_file()),None)
 if picture is None:
  hits=[x for x in (SUB).rglob(Path(image).name) if OUT not in x.parents]+[x for x in (ROOT/'others').rglob(Path(image).name)]
  assert hits,'找不到题图 '+image
  picture=hits[0]
 imgrel='07_原作业21题/images/'+hashlib.sha256(picture.read_bytes()).hexdigest()[:18]+picture.suffix.lower()
 if imgrel not in entries:add_file(picture,imgrel,'原题截图')
 answers=[]
 for code in codes:
  found=[t for t in topics if t['title'].startswith(code+' ') or t['title']==code]
  assert len(found)==1,(qid,code,len(found))
  answers.append(found[0])
 guides=[t for t in topics if re.match(r'^原作业\s*'+re.escape(qid)+r'(?:\s|$)',t['title'])]
 assert len(guides)==1,(qid,'指南页码',guides)
 guide=guides[0];qpath='07_原作业21题/原题'+qid+'.html'
 alinks=''.join('<li><a href="../'+quote(a['path'],safe='/')+'#page='+str(a['page'])+'">'+html.escape(a['title'])+' · '+a['book']+'册第'+str(a['page'])+'页</a></li>' for a in answers)
 doc='<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>原作业'+qid+'</title><style>body{max-width:980px;margin:30px auto;padding:0 20px;font:17px/1.75 "Microsoft YaHei",sans-serif;color:#243544}img{max-width:100%;height:auto;border:1px solid #ddd}a{color:#155787}pre{white-space:pre-wrap;font:16px/1.7 "Microsoft YaHei",sans-serif}.box{background:#edf5fa;padding:16px}</style><p><a href="../00_考场入口.html">返回总入口</a> · <a href="../00_原题与答案索引.html">查看全部21题</a></p><h1>原作业'+qid+'</h1><div class="box"><p><strong>先读适用条件与照做步骤：</strong><a href="../'+quote(guide['path'],safe='/')+'#page='+str(guide['page'])+'">09册第'+str(guide['page'])+'页</a></p><strong>完整答案：</strong><ul>'+alinks+'</ul></div><h2>老师原题截图</h2><img src="'+quote(imgrel.split('07_原作业21题/',1)[1],safe='/')+'" alt="原作业'+qid+'题目截图"><h2>题目文字备查</h2><pre>'+html.escape(question)+'</pre><p>题干中的数学符号以原截图及PDF题解为准。新编的解释和换数例不冒充老师原题。</p></html>'
 generated(qpath,doc)
 qrecords.append({'id':qid,'path':qpath,'question_text':question,'screenshot':imgrel,'answers':answers,'guide':guide})
qrows=[]
for qr in qrecords:
 aa='；'.join(link(a['path'],a['book']+'册 '+a['title'],a['page']) for a in qr['answers'])
 qrows.append('<li class="topic" data-search="'+html.escape(qr['id']+' '+qr['guide']['title'],quote=True)+'"><strong>原作业'+qr['id']+'</strong>　'+link(qr['path'],'看老师原题截图')+'　'+link(qr['guide']['path'],'什么时候套用／怎么做',qr['guide']['page'])+'<span>完整答案：'+aa+'</span></li>')
QINDEX='<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>21道原作业与完整答案</title><style>body{max-width:1100px;margin:30px auto;padding:0 20px;font:17px/1.7 "Microsoft YaHei",sans-serif}li{padding:14px;border-bottom:1px solid #ddd;list-style:none}span{display:block;font-size:14px}a{color:#155787}</style><h1>21道原作业、完整答案与套用指南</h1><p><a href="00_考场入口.html">返回总入口</a>。每题都能直接看原截图、适用条件和完整题解。</p><ul>'+''.join(qrows)+'</ul></html>'
generated('00_原题与答案索引.html',QINDEX)
generated('07_原作业21题/原题答案对应清单.json',json.dumps(qrecords,ensure_ascii=False,indent=2))


HTML=HTML.replace('02—08册','02—09册').replace('<h2>8册主资料</h2>','<h2>9册主资料</h2>').replace('<h1>导波光学 · 考场离线入口</h1>','<h1>导波光学 · 考场离线入口</h1><div class="note"><strong>零基础先打开：</strong>'+link(gscreen,'09册：看到什么题用什么公式')+'<br>'+link('00_原题与答案索引.html','21道老师原题截图＋完整答案＋套用步骤')+'</div>').replace('<h2>知识点与题目目录</h2>','<h2>21道原作业直达</h2><ul>'+''.join(qrows)+'</ul><h2>知识点与题目目录</h2>').replace('8册共291面，分册双面打印148张。',f"原8册共291面、148张；新增09册{gb['sides']}面、{gb['sheets']}张；9册合计{sum(b['sides'] for b in books)}面、{sum(b['sheets'] for b in books)}张。")
entries['00_考场入口.html']=HTML.encode('utf-8')
entries['00_先读我_使用与打印说明.txt']=('零基础新版：请先打开09册，或00_原题与答案索引.html；21题均可直接查原截图、完整答案和适用条件。\r\n\r\n'+entries['00_先读我_使用与打印说明.txt'].decode('utf-8').replace('最终8册','最终9册').replace('02—08册','02—09册').replace('唯一一套最终8册','唯一一套最终9册')).encode('utf-8')
# All local links in entry page must resolve inside the package.
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[]
 def handle_starttag(self,tag,attrs):
  if tag=='a':self.links += [v for k,v in attrs if k=='href']
parser=Links();parser.feed(HTML)
for href in parser.links:
 target=unquote(href.split('#',1)[0]);assert target in entries,'入口链接失效 '+target
 if '#page=' in href:
  pg=int(href.split('#page=')[1]);reader=PdfReader(__import__('io').BytesIO(entries[target]));assert 1<=pg<=len(reader.pages)

# Validate every page and image from its own offline directory.
class AllLocal(HTMLParser):
 def __init__(self):super().__init__();self.links=[]
 def handle_starttag(self,tag,attrs):
  self.links += [v for k,v in attrs if k in ('href','src')]
validated_all_links=0;pdf_pages={}
for rel,data in entries.items():
 if not rel.endswith('.html'):continue
 parsed=AllLocal();parsed.feed(data.decode('utf-8'))
 for href in parsed.links:
  assert not re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',href),'存在外部或本机路径 '+href
  dest=posixpath.normpath(posixpath.join(posixpath.dirname(rel),unquote(href.split('#',1)[0])))
  assert dest in entries,(rel,'离线链接失效',href,dest)
  if '#page=' in href:
   if dest not in pdf_pages:pdf_pages[dest]=len(PdfReader(io.BytesIO(entries[dest])).pages)
   assert 1<=int(href.split('#page=')[1])<=pdf_pages[dest]
  validated_all_links+=1
# Manifest uses relative archive paths only.
checks=[{'path':rel,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()} for rel,data in sorted(entries.items())]
generated('资料清单_SHA256.json',json.dumps({'date':'2026-11-04','print_books':len(books),'screen_books':len(books),'topic_index_entries':len(topics),'original_pdfs':len(catalog),'print_sides':sum(b['sides'] for b in books),'print_sheets_separate_books':sum(b['sheets'] for b in books),'files':checks},ensure_ascii=False,indent=2))
with zipfile.ZipFile(DEST,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for rel,data in sorted(entries.items()):z.writestr(TOP+'/'+rel,data)
with zipfile.ZipFile(DEST,'r') as z:
 assert z.testzip() is None,'CRC校验失败'
 assert len(z.namelist())==len(entries)
 for rel,data in entries.items():assert hashlib.sha256(z.read(TOP+'/'+rel)).digest()==hashlib.sha256(data).digest(),rel+'字节校验失败'
 assert all(not n.startswith('/') and '..' not in Path(n).parts for n in z.namelist())
# Verify original inputs stayed byte-for-byte identical during packaging.
for r in records:assert hashlib.sha256((ROOT/r['source']).read_bytes()).hexdigest()==r['sha256'],r['source']+'源文件发生变化'
result={'archive':str(DEST),'size_MB':round(DEST.stat().st_size/1024**2,2),'files':len(entries),'main_print_pdfs':len(books),'screen_pdfs':len(books),'reference_pdfs':len(catalog),'indexed_topics':len(topics),'validated_local_links':len(parser.links),'all_html_links_and_images_verified':validated_all_links,'original_questions':len(qrecords),'original_screenshots':len({q['screenshot'] for q in qrecords}),'images_for_markdown':len(used_assets),'print_sides':sum(b['sides'] for b in books),'paper_sheets':sum(b['sheets'] for b in books),'crc_ok':True,'every_file_sha256_verified':True,'sources_unchanged':True,'sha256':hashlib.sha256(DEST.read_bytes()).hexdigest()}
(OUT/(STEM+'_校验报告.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
