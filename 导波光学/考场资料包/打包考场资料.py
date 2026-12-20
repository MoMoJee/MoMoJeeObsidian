from pathlib import Path
import json,zipfile,hashlib,re,html,math,datetime,sys
from urllib.parse import quote,unquote
from html.parser import HTMLParser
from pypdf import PdfReader
ROOT=Path(r'D:/PROJECTS/MoMoJeeObsidian/MoMoJeeOsidian')
SUB=ROOT/'导波光学';SRC=SUB/'考场打印/2026-11-04';OUT=Path(__file__).resolve().parent
STEM='导波光学_阶段考试离线全套_2026-11-04';TOP=STEM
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

# Manifest uses relative archive paths only.
checks=[{'path':rel,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()} for rel,data in sorted(entries.items())]
generated('资料清单_SHA256.json',json.dumps({'date':'2026-11-04','print_books':8,'screen_books':8,'topic_index_entries':len(topics),'original_pdfs':len(catalog),'print_sides':sum(b['sides'] for b in books),'print_sheets_separate_books':sum(b['sheets'] for b in books),'files':checks},ensure_ascii=False,indent=2))
with zipfile.ZipFile(DEST,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for rel,data in sorted(entries.items()):z.writestr(TOP+'/'+rel,data)
with zipfile.ZipFile(DEST,'r') as z:
 assert z.testzip() is None,'CRC校验失败'
 assert len(z.namelist())==len(entries)
 for rel,data in entries.items():assert hashlib.sha256(z.read(TOP+'/'+rel)).digest()==hashlib.sha256(data).digest(),rel+'字节校验失败'
 assert all(not n.startswith('/') and '..' not in Path(n).parts for n in z.namelist())
# Verify original inputs stayed byte-for-byte identical during packaging.
for r in records:assert hashlib.sha256((ROOT/r['source']).read_bytes()).hexdigest()==r['sha256'],r['source']+'源文件发生变化'
result={'archive':str(DEST),'size_MB':round(DEST.stat().st_size/1024**2,2),'files':len(entries),'main_print_pdfs':8,'screen_pdfs':8,'reference_pdfs':len(catalog),'indexed_topics':len(topics),'validated_local_links':len(parser.links),'images_for_markdown':len(used_assets),'print_sides':sum(b['sides'] for b in books),'paper_sheets':sum(b['sheets'] for b in books),'crc_ok':True,'every_file_sha256_verified':True,'sources_unchanged':True,'sha256':hashlib.sha256(DEST.read_bytes()).hexdigest()}
(OUT/(STEM+'_校验报告.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
