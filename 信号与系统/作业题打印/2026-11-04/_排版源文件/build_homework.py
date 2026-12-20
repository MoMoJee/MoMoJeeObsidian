from pathlib import Path
import re,json,hashlib,subprocess,shutil,copy,math,concurrent.futures,unicodedata,sys
from pypdf import PdfReader,PdfWriter,PageObject,Transformation
from pypdf.generic import NameObject,DictionaryObject,DecodedStreamObject
ROOT=Path(r'D:/PROJECTS/MoMoJeeObsidian/MoMoJeeOsidian')
BASE=Path(__file__).resolve().parent.parent
WORK=BASE/'_排版源文件'; QA=BASE/'_排版检查'; ASSETS=WORK/'images'
ASSETS.mkdir(exist_ok=True)
SUB=ROOT/'信号与系统'
chapters=[next(p for p in SUB.iterdir() if p.is_dir() and p.name.startswith(c)) for c in ['第一章 ','第二章 ','第三章 ','第四章 ']]
PANDOC=shutil.which('pandoc');XELATEX=shutil.which('xelatex')
HASHES={};ASSET_MAP={};REMOVED=[];EMBEDDED=[];BOOKS=[];HEADERS={}
BYNAME={}
for d in [SUB,ROOT/'others']:
 for p in d.rglob('*'):
  if BASE in p.parents or not p.is_file():continue
  if p.suffix.lower() not in ['.md','.png','.jpg','.jpeg','.svg','.webp','.pdf']:continue
  BYNAME.setdefault(p.name,[]).append(p);BYNAME.setdefault(p.stem,[]).append(p)

def read(p):
 raw=p.read_bytes();HASHES[str(p)]=hashlib.sha256(raw).hexdigest()
 return raw.decode('utf-8-sig')

def resolve(target,p):
 target=target.split('#',1)[0].replace('\\','/').strip()
 for candidate in [p.parent/target,ROOT/target,SUB/target,ROOT/'others'/target]:
  if candidate.is_file():return candidate.resolve()
  if candidate.with_suffix(candidate.suffix+'.md').is_file():return candidate.with_suffix(candidate.suffix+'.md').resolve()
 hits=list(dict.fromkeys(BYNAME.get(Path(target).name,[])))
 if len(hits)==1:return hits[0]
 if hits:
  hits.sort(key=lambda x:(x.parent!=p.parent,len(x.parts)));return hits[0]
 raise ValueError('找不到嵌入 '+target+' in '+str(p))

def asset(p):
 digest=hashlib.sha256(p.read_bytes()).hexdigest()
 ASSET_MAP[str(p)]={'sha256':digest,'print_path':'images/'+digest[:18]+p.suffix.lower()}
 dest=WORK/ASSET_MAP[str(p)]['print_path']
 if not dest.exists():shutil.copy2(p,dest)
 return ASSET_MAP[str(p)]['print_path']

def plain(s):
 s=re.sub(r'\[\[([^]|]+)\|([^]]+)\]\]',r'\2',s);s=re.sub(r'\[\[([^]]+)\]\]',r'\1',s)
 return re.sub(r'[*\x60=]','',s).strip()

def section(t,name):
 lines=t.splitlines();start=None;level=0
 for i,line in enumerate(lines):
  m=re.match(r'^(#{1,6})\s+(.+)',line)
  if m and plain(m[2])==plain(name):start=i+1;level=len(m[1]);break
 if start is None:raise ValueError('缺少嵌入小节 '+name)
 end=len(lines)
 for i in range(start,len(lines)):
  m=re.match(r'^(#{1,6})\s+',lines[i])
  if m and len(m[1])<=level:end=i;break
 return '\n'.join(lines[start:end])

def preprocess(t,p,depth=0):
 if depth>5:raise ValueError('递归嵌入超过5层')
 t=re.sub(r'^---\s*\n.*?\n---\s*\n','',t,flags=re.S);t=re.sub(r'%%.*?%%','',t,flags=re.S)
 def emb(m):
  val=m[1];target=val.split('|',1)[0]
  if '.excalidraw' in target.lower() or re.search(r'手写|手绘解答',target):
   REMOVED.append({'source':p.relative_to(ROOT).as_posix(),'embed':val});return ''
  f=resolve(target,p)
  if f.suffix.lower() in ['.png','.jpg','.jpeg','.svg','.webp']:return '\n\n![]('+asset(f)+'){width=85%}\n\n'
  if f.suffix.lower()=='.md':
   text=read(f)
   if '#' in target:text=section(text,target.split('#',1)[1])
   EMBEDDED.append({'source':p.relative_to(ROOT).as_posix(),'target':target})
   return '\n\n'+preprocess(text,f,depth+1)+'\n\n'
  raise ValueError('未知嵌入 '+val)
 t=re.sub(r'!\[\[([^]]+)\]\]',emb,t)
 def mdimage(m):
  label,target=m[1],m[2]
  if re.search(r'手写|手绘解答|\.excalidraw',label+' '+target):
   REMOVED.append({'source':p.relative_to(ROOT).as_posix(),'embed':m[0]});return ''
  if target.startswith('images/'):return m[0]
  if target.startswith('http'):raise ValueError('外部图片尚未本地化 '+target)
  f=resolve(target,p);return '!['+label+']('+asset(f)+')'
 t=re.sub(r'!\[([^]]*)\]\(([^)]+)\)',mdimage,t)
 def wiki(m):
  parts=m[1].split('|',1);return parts[1] if len(parts)>1 else parts[0].replace('#',' · ')
 t=re.sub(r'(?<!!)\[\[([^]]+)\]\]',wiki,t)
 lines=[]
 for line in t.splitlines():
  m=re.match(r'^\s*>\s*\[!([^]]+)\][+-]?\s*(.*)',line)
  if m:
   title=m[2] or {'success':'参考答案','answer':'参考答案','note':'说明','tip':'提示','warning':'注意'}.get(m[1],'说明')
   lines+=['','**'+title+'**',''];continue
  line=re.sub(r'^\s*>\s?','',line);line=re.sub(r'==([^=\n]+)==',r'**\1**',line);lines.append(line)
 t='\n'.join(lines)
 t=re.sub(r'(?<!\$)\$([^$\n]+)\$(?!\$)',lambda m:'$'+m[1].replace('|',r'\vert{}')+'$',t)
 return t

def texesc(s):
 special={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
 return ''.join(special.get(c,c) for c in s)

def inline_text(items,math_label=False):
 out=''
 for x in items:
  if x['t']=='Str':out+=x['c']
  elif x['t']=='Code':out+=x['c'][1]
  elif x['t'] in ['Space','SoftBreak','LineBreak']:out+=' '
  elif x['t']=='Math':out+='（公式）' if math_label else x['c'][1]
  elif isinstance(x.get('c'),list):
   try:out+=inline_text(x['c'],math_label)
   except (TypeError,KeyError):pass
 return out

def transform(x,bid):
 if isinstance(x,list):return [transform(v,bid) for v in x]
 if not isinstance(x,dict):return x
 typ=x.get('t');c=x.get('c')
 if typ=='Math':
  style,formula=c
  formula=re.sub(r'\\tag\*?\{([^}]+)\}',lambda m:r'\qquad\text{('+m[1]+')}',formula);formula=formula.replace('−','-')
  formula=re.sub(r'[\u3400-\u9fff、，。；：]+',lambda m:r'\text{'+m[0]+'}',formula)
  if style['t']=='DisplayMath':return {'t':'RawInline','c':['latex',r'\PrintMath{'+formula+'}']}
  return {'t':'Math','c':[style,formula]}
 if typ=='Str':
  s=''.join(unicodedata.normalize('NFKC',ch) if 0x1d400<=ord(ch)<=0x1d7ff else ch for ch in c)
  for i,ch in enumerate('①②③④⑤⑥⑦⑧⑨⑩',1):s=s.replace(ch,'('+str(i)+')')
  special={'∇':r'\(\nabla\)','∝':r'\(\propto\)','↑':r'\(\uparrow\)','↓':r'\(\downarrow\)','→':r'\(\rightarrow\)','≤':r'\(\le\)','≥':r'\(\ge\)','≠':r'\(\ne\)'}
  if any(ch in s for ch in special):return {'t':'RawInline','c':['latex',''.join(special.get(ch,texesc(ch)) for ch in s)]}
  return {'t':'Str','c':s}
 if typ=='Image':
  c=transform(c,bid);c[0][2]=[['width','85%'],['height','90mm']];return {'t':'Image','c':c}
 if typ=='Header':
  title=texesc(inline_text(c[2],True));key=c[1][0]
  if c[0]==1:return {'t':'RawBlock','c':['latex',r'\clearpage\section{'+title+r'}\label{'+key+r'}\markboth{'+texesc(HEADERS.get(key,title))+r'}{题目与解答}']}
  y={k:transform(v,bid) for k,v in x.items()}
  if c[0] in [2,3]:return {'t':'Div','c':[['',[],[]],[y,{'t':'RawBlock','c':['latex',r'\markright{'+title+'}']}]]}
  return y
 return {k:transform(v,bid) for k,v in x.items()}

def number(p):return int(re.search(r'第0*(\d+)题',p.name)[1])

def files_for(chapter):
 files=[p for p in chapter.rglob('*.md') if not p.name.endswith('.excalidraw.md') and re.search(r'第\d+题',p.name) and any('作业' in q for q in p.relative_to(chapter).parts[:-1])]
 return sorted(files,key=lambda p:(0 if '第一次作业' in p.parts else 1 if '第二次作业' in p.parts else 2,number(p)))

def prepare():
 titles=['第一章 信号与系统的基本概念','第二章 连续时间信号与系统的时域分析','第三章 连续时间信号与系统的频域分析','第四章 连续时间信号与系统的复频域分析']
 for i,ch in enumerate(chapters):
  bid=f'{i+1:02d}';files=files_for(ch) if i<3 else [ch/'本章重点模拟题.md']
  b={'id':bid,'title':titles[i],'kind':'作业题与Markdown解答' if i<3 else '现有模拟题与参考答案（当前无独立作业）','files':[],'questions':len(files) if i<3 else 4};parts=[]
  for j,p in enumerate(files):
   raw=read(p);cooked=preprocess(raw,p)
   if i<3:
    first=re.search(r'^#\s+(.+)',cooked,re.M);title=plain(first[1]) if first else p.stem
    batch=next(s for s in p.parts if s in ['第一次作业','第二次作业','第三次作业']);fulltitle=batch+' · '+title;key=bid+'_q'+str(j+1)
    cooked=re.sub(r'^#\s+.+\n?','',cooked,count=1,flags=re.M);cooked='# '+fulltitle+' {#'+key+'}\n\n'+cooked;HEADERS[key]=bid+'册 · '+fulltitle
   else:
    cooked=re.sub(r'^#\s+.+\n?','',cooked,count=1,flags=re.M)
    intro,cooked=cooked.split('## ',1);cooked='## '+cooked
    cooked=re.sub(r'^##\s+(第(\d+)题[^\n]*)',lambda m:'# '+m[1]+' {#04_q'+m[2]+'}',cooked,flags=re.M)
    cooked=re.sub(r'^(# 第1题[^\n]*\n)',lambda m:m[1]+'\n'+intro.strip()+'\n\n',cooked,count=1)
    for q in range(1,5):HEADERS['04_q'+str(q)]='04册 · 第四章现有模拟题 · 第'+str(q)+'题'
   parts.append(cooked);b['files'].append({'path':p.relative_to(ROOT).as_posix(),'sha256':HASHES[str(p)],'source_math_blocks':raw.count('$$')//2,'retained_math_blocks':cooked.count('$$')//2})
  merged='\n\n'.join(parts);(WORK/(bid+'_汇编.md')).write_text(merged,encoding='utf-8')
  process=subprocess.run([PANDOC,'-f','markdown+tex_math_dollars+raw_tex','-t','json'],input=merged,text=True,encoding='utf-8',capture_output=True,check=True);ast=transform(json.loads(process.stdout),bid)
  (WORK/(bid+'_ast.json')).write_text(json.dumps(ast,ensure_ascii=False),encoding='utf-8')
  process=subprocess.run([PANDOC,'-f','json','-t','latex','--wrap=none'],input=json.dumps(ast,ensure_ascii=False),text=True,encoding='utf-8',capture_output=True,check=True)
  description=(f'收录现有逐题作业{len(files)}题。保留原始题目截图、文字题目、Markdown解答及普通配图，展开所有参考答案。仅剔除Excalidraw手写嵌入与明确标记的手写图片。' if i<3 else '当前第四章没有独立作业。本册收录现有《本章重点模拟题》的4组题目和全部参考答案，内容涉及加权、双边拉普拉斯变换、收敛域与复频率；题目来源标记沿用原文。')
  replacements={'@ID@':bid,'@TITLE@':texesc(titles[i]),'@SHORT@':texesc(titles[i]),'@SUBTITLE@':texesc(b['kind']),'@DESCRIPTION@':texesc(description)};preamble=(WORK/'preamble.tex').read_text(encoding='utf-8')
  for a,v in replacements.items():preamble=preamble.replace(a,v)
  (WORK/(bid+'.tex')).write_text(preamble+process.stdout+'\n\\end{document}\n',encoding='utf-8');BOOKS.append(b)
 (WORK/'manifest.json').write_text(json.dumps(BOOKS,ensure_ascii=False,indent=2),encoding='utf-8')
 (QA/'来源与手写剔除记录.json').write_text(json.dumps({'sources':HASHES,'removed_handwriting':REMOVED,'expanded_sections':EMBEDDED,'retained_images':ASSET_MAP},ensure_ascii=False,indent=2),encoding='utf-8')
 print('PREPARED',[(b['id'],b['questions']) for b in BOOKS], 'IMAGES',len(ASSET_MAP),'HANDWRITING_REMOVED',len(REMOVED),flush=True)

def compile_one(bid):
 for repeat in range(2):
  run=subprocess.run([XELATEX,'-interaction=nonstopmode','-halt-on-error','-file-line-error',bid+'.tex'],cwd=WORK,capture_output=True);text=run.stdout.decode('utf-8',errors='replace');(QA/(bid+'_compile_'+str(repeat+1)+'.txt')).write_text(text,encoding='utf-8')
  if run.returncode:raise RuntimeError('编译失败 '+bid+'\n'+text[-5500:])
 log=(WORK/(bid+'.log')).read_text(encoding='utf-8',errors='replace');warnings=[line for line in log.splitlines() if any(x in line for x in ['Overfull','Missing character','undefined','multiply defined'])]
 (QA/(bid+'_排版警告.txt')).write_text('\n'.join(warnings),encoding='utf-8')
 return {'id':bid,'source_pages':len(PdfReader(WORK/(bid+'.pdf')).pages),'warnings':warnings}

def outlines(reader,writer,items,parent=None):
 last=None
 for item in items:
  if isinstance(item,list):outlines(reader,writer,item,last or parent)
  else:
   n=reader.get_destination_page_number(item)
   if n is not None:last=writer.add_outline_item(item.title,n//2,parent=parent)

def impose(b):
 reader=PdfReader(WORK/(b['id']+'.pdf'));writer=PdfWriter();W,H=841.889764,595.275591
 for first in range(0,len(reader.pages),2):
  target=PageObject.create_blank_page(width=W,height=H)
  for j in range(2):
   if first+j>=len(reader.pages):break
   pg=copy.copy(reader.pages[first+j]);pg.pop(NameObject('/Annots'),None);pw,ph=float(pg.mediabox.width),float(pg.mediabox.height);scale=min(W/2/pw,H/ph);tx=j*W/2+(W/2-pw*scale)/2;ty=(H-ph*scale)/2
   target.merge_transformed_page(pg,Transformation().scale(scale).translate(tx,ty),expand=False)
  stream=DecodedStreamObject();stream.set_data((target.get_contents().get_data() if target.get_contents() is not None else b'')+f'\nq 0.80 G 0.25 w {W/2:.4f} 14 m {W/2:.4f} {H-14:.4f} l S Q'.encode());target[NameObject('/Contents')]=stream;writer.add_page(target)
 outlines(reader,writer,reader.outline)
 writer.root_object[NameObject('/ViewerPreferences')]=DictionaryObject({NameObject('/Duplex'):NameObject('/DuplexFlipShortEdge'),NameObject('/PrintScaling'):NameObject('/None')})
 filename=b['id']+'_'+b['title']+('_作业题与MD解答' if b['id']!='04' else '_现有模拟题与参考答案')+'_横向双页_短边翻页.pdf';dest=BASE/filename
 writer.add_metadata({'/Title':'信号与系统 · '+b['title']+' · '+b['kind'],'/Subject':'A4横向左右双页；双面短边翻页；每张1页；实际大小100%','/Author':'MoMoJee'})
 with dest.open('wb') as f:writer.write(f)
 final=PdfReader(dest);norm=lambda r:re.sub(r'\s+','',''.join(p.extract_text() or '' for p in r.pages))
 assert norm(reader)==norm(final),b['id']+'合版前后文字不一致'
 assert all(abs(float(p.mediabox.width)-W)<0.1 and abs(float(p.mediabox.height)-H)<0.1 for p in final.pages)
 assert len(final.pages)==math.ceil(len(reader.pages)/2)
 for p,h in HASHES.items():assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,'源笔记改动 '+p
 for p,record in ASSET_MAP.items():assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==record['sha256'],'源图片改动 '+p
 return {'id':b['id'],'title':b['title'],'questions':b['questions'],'content':b['kind'],'path':str(dest),'original_pages':len(reader.pages),'print_sides':len(final.pages),'sheets_duplex':math.ceil(len(final.pages)/2),'text_identical_after_imposition':True,'bookmarks':len(final.outline)}

if __name__=='__main__':
 mode=sys.argv[1] if len(sys.argv)>1 else 'all'
 if mode in ['all','prepare']:prepare()
 else:BOOKS=json.loads((WORK/'manifest.json').read_text(encoding='utf-8'))
 if mode in ['all','compile']:
  with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
   for r in pool.map(compile_one,[b['id'] for b in BOOKS]):print(json.dumps(r,ensure_ascii=False),flush=True)
 if mode in ['all','impose']:
  if not HASHES:
   records=json.loads((QA/'来源与手写剔除记录.json').read_text(encoding='utf-8'));HASHES=records['sources'];ASSET_MAP=records['retained_images']
  results=[impose(b) for b in BOOKS];(QA/'最终打印统计.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
  lines=['# 信号与系统作业题打印说明','','四册均为A4横向、左右双页排版。请设置：**双面打印、短边翻页、每张1页、实际大小（100%）**。文件已合版，请勿再次选择每张2页。','','第一至三册收录全部50篇现有逐题作业MD。第四章当前无独立作业，第四册收录已有4组模拟题及参考答案，封面已注明来源。','','|册号|内容|题数|PDF面数|双面用纸|','|---|---|---:|---:|---:|']
  for r in results:lines.append(f"|{r['id']}|{r['title']}|{r['questions']}|{r['print_sides']}|{r['sheets_duplex']}张|")
  lines+=['',f"共{sum(r['print_sides'] for r in results)}面，分四册双面打印共{sum(r['sheets_duplex'] for r in results)}张A4纸。",'','每面先读左半页，再读右半页。目录使用各半页原页码；每题独立起页，页眉标注作业批次、题号及解答小节，电子版保留题目书签。','', '保留题目截图、文字题目、完整Markdown解答、公式和普通配图；Excalidraw手写嵌入与明确标记的手写图片不进入打印稿。原笔记及图片未经修改。','', '排版源稿、逐题来源清单和检查记录分别保存在“_排版源文件”“_排版检查”子目录中。']
  (BASE/'打印说明.md').write_text('\n'.join(lines),encoding='utf-8');print(json.dumps(results,ensure_ascii=False),flush=True)
