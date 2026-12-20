from pathlib import Path
import re,json,hashlib,subprocess,shutil,sys,collections,concurrent.futures,time,unicodedata
ROOT=Path(__file__).resolve().parents[4]
BASE=Path(__file__).resolve().parent.parent
WORK=BASE/'_排版源文件'; QA=BASE/'_排版检查'; QA.mkdir(exist_ok=True)
ASSETS=WORK/'images';ASSETS.mkdir(exist_ok=True)
PANDOC=shutil.which('pandoc'); XELATEX=shutil.which('xelatex')
WARN=[];HASHES={};SNAPSHOTS={};EMBEDS=[];IMAGE_RECORDS={};CROSS=[]
BOOKS=[];FILE_BOOK={};FILE_ID={};HEADER_INFO={};PAGE_MAP={}; BYNAME=collections.defaultdict(list)
# Scope inventory excludes app settings and generated print assets.
for subject in ['导波光学','电磁场与电磁波','others']:
 d=ROOT/subject
 if not d.exists():continue
 for p in d.rglob('*'):
  if not p.is_file() or BASE in p.parents:continue
  if p.suffix.lower() not in ['.md','.png','.jpg','.jpeg','.svg','.pdf','.excalidraw']:continue
  BYNAME[p.name].append(p);BYNAME[p.stem].append(p)
  if p.name.endswith('.excalidraw.md'):BYNAME[p.name[:-3]].append(p)
def read(p):
 key=p.as_posix()
 if key not in SNAPSHOTS:
  data=p.read_bytes();HASHES[key]=hashlib.sha256(data).hexdigest();SNAPSHOTS[key]=data.decode('utf-8-sig')
 return SNAPSHOTS[key]
def resolve(target,source=None):
 target=target.replace('\\','/').strip();target=target.split('#')[0]
 if not target:return source
 for p in [ROOT/target,ROOT/(target+'.md'),source.parent/target if source else ROOT/target,source.parent/(target+'.md') if source else ROOT/target]:
  if p.is_file():return p.resolve()
 hits=list(dict.fromkeys(BYNAME.get(Path(target).name,[])))
 if len(hits)==1:return hits[0].resolve()
 if hits:
  ranked=sorted(hits,key=lambda p:(not(str(p).startswith(str(ROOT/'导波光学'))),len(p.parts)))
  return ranked[0].resolve()
 return None
def plain(s):
 s=re.sub(r'\[\[([^\]|]+)\|([^\]]+)\]\]',r'\2',s);s=re.sub(r'\[\[([^\]]+)\]\]',r'\1',s)
 return re.sub(r'[*`=$]','',s).strip()
def sect_content(t,heading):
 ls=t.splitlines();wanted=plain(heading)
 start=None;level=0
 for i,l in enumerate(ls):
  m=re.match(r'^(#{1,6})\s+(.+)',l)
  if m and plain(m[2])==wanted:start=i+1;level=len(m[1]);break
 if start is None:raise ValueError('找不到嵌入标题 '+heading)
 end=len(ls)
 for i in range(start,len(ls)):
  m=re.match(r'^(#{1,6})\s+',ls[i])
  if m and len(m[1])<=level:end=i;break
 return '\n'.join(ls[start:end])
def asset(p):
 h=hashlib.sha256(p.read_bytes()).hexdigest()[:20];ext=p.suffix.lower();dest=ASSETS/(h+ext)
 if not dest.exists():shutil.copy2(p,dest)
 IMAGE_RECORDS[p.as_posix()]=dest.relative_to(WORK).as_posix()
 return dest.relative_to(WORK).as_posix()
def scope_filter(t,p):
 # Intro contains a survey of methods beyond this exam. Strip only those subsections.
 if p.name=='3.0_平面光波导的分类与分析方法.md':
  ls=t.splitlines();out=[];skip=False;lev=0
  for l in ls:
   m=re.match(r'^(#{1,6})\s+(.+)',l)
   if m and skip and len(m[1])<=lev:skip=False
   if m and any(x in m[2] for x in ['WKB','变分','有限元','多层分割','数值法']):skip=True;lev=len(m[1])
   if not skip:out.append(l)
  t='\n'.join(out)
  t='\n'.join(l for l in t.splitlines() if not any(x in l for x in ['[[3.4','[[3.5','[[3.6','[[3.7','[[3.8','WKB','变分法','有限元','多层分割','平方律折射率分布可化为']))
 if p.name=='3.3.2_非均匀平面波导的相位量子化条件.md':
  t=t.replace('转折点附近的场形状需要 WKB 连接公式或精确波动解描述。','转折点附近的场形状需要另作处理。')
 # Historical source inventories must not reintroduce out-of-scope note rows.
 t='\n'.join(l for l in t.splitlines() if not (l.lstrip().startswith('|') and '3-D10' not in l and re.search(r'(?:3\.[4-8](?:[._（(])|3\.[4-8][^|]*WKB)',l)))
 return t

def expand(t,p,book,depth=0):
 if depth>6:raise ValueError('嵌入递归过深 '+str(p))
 t=re.sub(r'^---\s*\n.*?\n---\s*\n','',t,flags=re.S)
 t=re.sub(r'%%.*?%%','',t,flags=re.S)
 t=scope_filter(t,p)
 def emb(m):
  val=m[1];target=val.split('|')[0];f=resolve(target,p)
  if f is None:raise ValueError('嵌入不存在 '+val+' in '+str(p))
  if f.suffix.lower() in ['.png','.jpg','.jpeg','.svg']:
   return '\n\n![]('+asset(f)+'){width=85%}\n\n'
  if f.suffix.lower()=='.md' and '.excalidraw' not in f.name:
   txt=read(f)
   if '#' in target:txt=sect_content(txt,target.split('#',1)[1])
   EMBEDS.append({'source':p.relative_to(ROOT).as_posix(),'target':target})
   return '\n\n'+expand(txt,f,book,depth+1)+'\n\n'
  raise ValueError('未经处理的非正文嵌入 '+val)
 t=re.sub(r'!\[\[([^\]]+)\]\]',emb,t)
 # All callout bodies stay expanded. Labels convey intent without Obsidian syntax.
 labels={'answer':'答案与关键过程','tip':'提示','note':'说明','warning':'注意','important':'重点','success':'核验记录','info':'说明','abstract':'内容提示','question':'问题','example':'例题','quote':'摘录','failure':'注意','danger':'注意','bug':'核对'}
 def callout(m):
  typ=m[2].lower();title=m[3].strip();label=labels.get(typ,'说明')
  if title and title!=label:label+=' · '+title
  return m[1]+'**'+label+'**\n'+m[1]
 t=re.sub(r'^(\s*>\s*)\[!([a-zA-Z]+)\][+-]?\s*(.*)$',callout,t,flags=re.M)
 t=re.sub(r'==([^=\n]+)==',r'**\1**',t)
 t=re.sub(r'^\s*<div[^>]*page-break[^>]*>\s*</div>\s*$','',t,flags=re.M)
 t=re.sub(r'^\s*<br\s*/?>\s*$','\n',t,flags=re.M)
 t=re.sub(r'^(\s*[-*]\s+)\[[ xX]\]\s*',r'\1',t,flags=re.M)
 def wiki(m):
  raw=m[1];target,sep,alias=raw.partition('|');f=resolve(target,p)
  label=alias if sep else target.split('#')[-1] if '#' in target else Path(target).name
  label=re.sub(r'\.md$','',label);label=label.replace('\\|','|')
  if f and f.as_posix() in FILE_BOOK:
   k=FILE_ID[f.as_posix()];destbook=FILE_BOOK[f.as_posix()]
   return '['+label+'](printref:'+destbook+':'+k+')'
  return label
 t=re.sub(r'(?<!!)\[\[([^\]]+)\]\]',wiki,t)
 # Prevent unescaped absolute-value bars in pipe-table formulas from splitting cells.
 def mathbars(m):return '$'+m[1].strip().replace('|',r'\vert{}')+'$'
 t=re.sub(r'(?<!\$)\$([^$\n]+)\$(?!\$)',mathbars,t)
 # Common source Unicode characters normalized only outside TeX formulas.
 return t

def texesc(s):
 m={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
 return ''.join(m.get(c,c) for c in s)
def inlines_text(items):
 out=''
 for x in items:
  if x['t'] in ['Str','Code']:out+= x['c'] if x['t']=='Str' else x['c'][1]
  elif x['t'] in ['Space','SoftBreak','LineBreak']:out+=' '
  elif x['t']=='Math':out+=x['c'][1]
  elif isinstance(x.get('c'),list):
   try:out+=inlines_text(x['c'])
   except:pass
 return out

def transform(x,book):
 if isinstance(x,list):return [transform(y,book) for y in x]
 if not isinstance(x,dict):return x
 typ=x.get('t');c=x.get('c')
 if typ=='Str':
  s=c
  s=''.join(unicodedata.normalize('NFKC',ch) if 0x1d400<=ord(ch)<=0x1d7ff else ch for ch in s)
  for i,ch in enumerate('①②③④⑤⑥⑦⑧⑨⑩',1):s=s.replace(ch,'('+str(i)+')')
  s=s.replace('≫','>>').replace('⋅','·')
  s=s.translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789'))
  special={'∇':r'\(\nabla\)','∝':r'\(\propto\)','↑':r'\(\uparrow\)','↓':r'\(\downarrow\)'}
  if any(ch in s for ch in special):
   return {'t':'RawInline','c':['latex',''.join(special.get(ch,texesc(ch)) for ch in s)]}
  return {'t':'Str','c':s}
 if typ=='Code':
  s=c[1]
  value=''.join(texesc(ch)+(r'\allowbreak{}' if ch in '/_.- ' else '') for ch in s)
  return {'t':'RawInline','c':['latex','{\\small '+value+'}']}
 if typ=='Math':
  style,math=c
  # Renderer-only aliases; retain source maths and formula labels.
  math=math.replace(r'\xRightarrow',r'\xRightarrow')
  math=re.sub(r'\\tag\*?\{([^}]+)\}',lambda m:r'\qquad\text{('+m[1]+')}',math)
  math=math.replace('−','-').replace(r'\mathrm{\mu',r'\mu\mathrm{')
  math=re.sub(r'[\u3400-\u9fff、，。；：]+',lambda m:r'\text{'+m[0]+'}',math)
  if style['t']=='DisplayMath':return {'t':'RawInline','c':['latex',r'\PrintMath{'+math+'}']}
  return {'t':'Math','c':[style,math]}
 if typ=='Link' and c[2][0].startswith('printref:'):
  _,dest,key=c[2][0].split(':');label=transform(c[1],book)
  if dest==book:
   suffix=r'\allowbreak{}\textsuperscript{〔第\pageref*{'+key+r'}页〕}'
  else:
   pg=PAGE_MAP.get(key);suffix=r'\allowbreak{}\textsuperscript{〔'+dest+'册'+('·第'+str(pg)+'页' if pg else '')+'〕}'
  CROSS.append({'from':book,'to':dest,'key':key})
  return {'t':'Span','c':[['',[],[]],label+[{'t':'RawInline','c':['latex',suffix+r'\allowbreak{}']}]]}
 if typ=='Image':
  c=transform(c,book);c[0][2]=[['width','85%'],['height','110mm']]
  return {'t':'Image','c':c}
 if typ=='Header':
  c=transform(c,book)
  if c[0]==1:
   key=c[1][0];title=inlines_text(c[2])
   return {'t':'RawBlock','c':['latex',r'\clearpage\section{'+texesc(title)+r'}\label{'+key+r'}\markboth{'+texesc(HEADER_INFO.get(key,title))+r'}{篇首}']}
  # Keep section headings compact; only source-file titles enter print TOC.
  if c[0]==2 and '答案' in inlines_text(c[2]) and book=='02':
   return {'t':'Div','c':[['',[],[]],[{'t':'RawBlock','c':['latex',r'\clearpage']},{'t':'Header','c':c}]]}
  if c[0] in [2,3]:
   heading=texesc(inlines_text(c[2]))
   return {'t':'Div','c':[['',[],[]],[{'t':'Header','c':c},{'t':'RawBlock','c':['latex',r'\markright{'+heading+'}']}]]}
  return {'t':'Header','c':c}
 if typ=='Table':
  def cell_inlines(cell):
   ins=[]
   for block in cell[4]:
    if block['t'] in ['Para','Plain']:
     if ins:ins.append({'t':'Space'})
     ins.extend(block['c'])
   return ins
  heads=c[3][1][0][1] if c[3][1] else []
  rows=[]
  for body in c[4]:rows.extend(body[2]+body[3])
  descriptive=len(c[2])>=6 and (any(len(inlines_text(cell_inlines(v)))>22 for row in rows for v in row[1]) or any(len(inlines_text(cell_inlines(v)))>6 for v in heads))
  if descriptive:
   blocks=[{'t':'RawBlock','c':['latex',r'\begingroup\small']}]
   for row in rows:
    blocks.append({'t':'RawBlock','c':['latex',r'\Needspace{3\baselineskip}']})
    cells=row[1]
    for indices in [[0,1],[2,3,4],[5,6],list(range(7,len(cells)))]:
     ins=[]
     for j in indices:
      if j>=len(cells):continue
      if ins:ins.append({'t':'Str','c':'；'})
      if j<len(heads):ins.extend([{'t':'Strong','c':cell_inlines(heads[j])},{'t':'Str','c':'：'}])
      ins.extend(cell_inlines(cells[j]))
     if ins:blocks.append({'t':'Para','c':ins})
    blocks.append({'t':'RawBlock','c':['latex',r'\vspace{3pt}\hrule height .15pt\vspace{3pt}']})
   blocks.append({'t':'RawBlock','c':['latex',r'\endgroup']})
   return transform({'t':'Div','c':[['',[],[]],blocks]},book)
  transformed={k:transform(v,book) for k,v in x.items()}
  return {'t':'Div','c':[['',['printtable'],[]],[{'t':'RawBlock','c':['latex',r'\begingroup\small\setlength{\tabcolsep}{3pt}']},transformed,{'t':'RawBlock','c':['latex',r'\endgroup']}]]}
 return {k:transform(v,book) for k,v in x.items()}

PREAMBLE=r"""\documentclass[11pt,a4paper,twoside,openany]{ctexart}
\usepackage[inner=24mm,outer=18mm,top=21mm,bottom=21mm,headsep=6mm,footskip=10mm]{geometry}
\usepackage{fontspec}
\setmainfont{Times New Roman}
\setsansfont{Arial}
\setmonofont{Consolas}[Scale=0.88]
\usepackage{amsmath,amssymb,mathtools}
\usepackage{unicode-math}
\setmathfont{Cambria Math}
\usepackage{graphicx,adjustbox,booktabs,longtable,array,multirow,calc,caption}
\setkeys{Gin}{keepaspectratio}
\usepackage{enumitem,setspace,titlesec,fancyhdr,xcolor,needspace}
\usepackage[normalem]{ulem}
\usepackage{fvextra}
\DefineVerbatimEnvironment{Highlighting}{Verbatim}{breaklines,commandchars=\\\{\}}
\usepackage{xurl}
\usepackage{framed}
\definecolor{shadecolor}{gray}{0.96}
\newenvironment{Shaded}{\begin{snugshade}}{\end{snugshade}}
\newcommand{\passthrough}[1]{#1}
\newcommand{\tightlist}{\setlength{\itemsep}{1pt}\setlength{\parskip}{0pt}}
\newcommand{\pandocbounded}[1]{\begin{adjustbox}{max width=\linewidth,max totalheight=.60\textheight,keepaspectratio}#1\end{adjustbox}}
\newcommand{\PrintMath}[1]{\par\nobreak\vspace{3pt}\noindent\makebox[\linewidth][c]{\begin{adjustbox}{max width=\linewidth}$\displaystyle #1$\end{adjustbox}}\par\vspace{3pt}}
\providecommand{\xRightarrow}[2][]{\mathrel{\mathop{\Rightarrow}\limits^{#2}_{#1}}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt plus 1pt minus 1pt}
\setstretch{1.16}
\setlength{\emergencystretch}{3em}
\setlist{nosep,leftmargin=1.7em,topsep=3pt}
\newcounter{none}
\setcounter{secnumdepth}{0}
\setcounter{tocdepth}{1}
\titleformat{\section}{\Large\bfseries\sffamily}{}{0pt}{}
\titleformat{\subsection}{\large\bfseries\sffamily}{}{0pt}{}
\titleformat{\subsubsection}{\normalsize\bfseries\sffamily}{}{0pt}{}
\titlespacing*{\section}{0pt}{2pt}{10pt}
\titlespacing*{\subsection}{0pt}{12pt}{5pt}
\titlespacing*{\subsubsection}{0pt}{9pt}{3pt}
\titleformat{\paragraph}[block]{\normalsize\bfseries}{}{0pt}{}
\titlespacing*{\paragraph}{0pt}{8pt}{4pt}
\titleformat{\subparagraph}[block]{\normalsize\bfseries}{}{0pt}{}
\titlespacing*{\subparagraph}{0pt}{8pt}{4pt}
\setlength{\LTpre}{5pt}\setlength{\LTpost}{5pt}
\renewcommand{\arraystretch}{1.13}
\raggedbottom
\pagestyle{fancy}\fancyhf{}
\setlength{\headheight}{29pt}
\makeatletter
\newcommand{\PrintLocation}{\expandafter\@secondoftwo\botmark}
\makeatother
\fancyhead[L]{\parbox[b]{\textwidth}{\fontsize{9}{11}\selectfont\begin{adjustbox}{max width=\textwidth}\strut\nouppercase{\leftmark}\end{adjustbox}\\[-1pt]\fontsize{8}{10}\selectfont\begin{adjustbox}{max width=\textwidth}\strut\nouppercase{\PrintLocation}\end{adjustbox}}}
\fancyfoot[C]{\small @ID@册\quad·\quad\thepage}
\renewcommand{\headrulewidth}{.35pt}
\renewcommand{\footrulewidth}{0pt}
\usepackage[hidelinks,unicode,bookmarksopen=false,pdfencoding=auto]{hyperref}
\hypersetup{pdftitle={导波光学 · @TITLE@},pdfauthor={MoMoJee},pdfsubject={开卷考试打印资料，2026年11月4日}}
\pdfstringdefDisableCommands{\def\PrintMath#1{#1}}
\begin{document}
\thispagestyle{empty}
\vspace*{16mm}
{\sffamily\large 导波光学\par}
\vspace{5mm}\hrule height .8pt\vspace{10mm}
{\sffamily\bfseries\Huge @ID@\par}
\vspace{7mm}
{\sffamily\bfseries\LARGE @TITLE@\par}
\vspace{7mm}
{\large @SUBTITLE@\par}
\vspace{15mm}
{\normalsize @DESCRIPTION@\par}
\vfill
{\small 现有资料汇编\quad·\quad2026年11月4日\par}
\vspace{3mm}
{\small A4双面打印\quad 左侧装订\quad 每册独立页码\par}
\clearpage
\markboth{@ID@册 · @SHORT@}{目录}
\tableofcontents
\clearpage
"""

def load():
 global BOOKS
 BOOKS=json.loads((WORK/'manifest.json').read_text(encoding='utf-8-sig'))
 for b in BOOKS:
  for f in b['files']:
   p=(ROOT/f['path']).resolve();k='src'+hashlib.sha1(f['path'].encode()).hexdigest()[:12]
   FILE_ID[p.as_posix()]=k;FILE_BOOK.setdefault(p.as_posix(),b['id'])
 for b in BOOKS:
  for f in b['files']:read((ROOT/f['path']).resolve())

def prepare(b):
 bid=b['id'];combined=[];source_stats=[]
 for f in b['files']:
  p=(ROOT/f['path']).resolve();t=expand(read(p),p,bid)
  # Each document has exactly one top-level source heading; original subheading content remains.
  ls=t.splitlines();first=next((i for i,l in enumerate(ls) if l.startswith('# ')),None)
  title=plain(ls[first][2:]) if first is not None else p.stem
  if first is not None:ls.pop(first)
  t='\n'.join(ls)
  if p.name.startswith('待补充事项与修订核对'):t='> **历史记录阅读提示**：下文记录修订时的旧状态。当前考试形式为开卷、五道计算与推导大题；公式与材料判断以本册当前背诵清单及其他册现行题解为准。\n\n'+t
  t=re.sub(r'^(#{1,6})\s+',lambda m:'#'*min(6,len(m[1])+1)+' ' if len(m[1])==1 else m[1]+' ',t,flags=re.M)
  key=FILE_ID[p.as_posix()]
  HEADER_INFO[key]=p.stem.replace('_',' ')
  if f.get('appendix'):title='附录 · '+title
  combined.append('# '+title+' {#'+key+'}\n\n'+t+'\n')
  source_stats.append({'path':f['path'],'title':title,'label':key,'characters':len(read(p)),'appendix':f.get('appendix',False)})
 md='\n\n'.join(combined);(WORK/(bid+'_展开稿.md')).write_text(md,encoding='utf-8')
 res=subprocess.run([PANDOC,'--from=markdown+tex_math_dollars+tex_math_single_backslash+raw_tex+pipe_tables+fenced_divs','--to=json'],input=md,text=True,encoding='utf-8',capture_output=True,check=True)
 ast=json.loads(res.stdout)
 (WORK/(bid+'_ast.json')).write_text(json.dumps(ast,ensure_ascii=False),encoding='utf-8')
 b['stats']=source_stats
 return ast

def write_tex(b,ast):
 bid=b['id'];doc=transform(ast,bid)
 res=subprocess.run([PANDOC,'--from=json','--to=latex','--wrap=none','--top-level-division=section','--syntax-highlighting=none'],input=json.dumps(doc,ensure_ascii=False),text=True,encoding='utf-8',capture_output=True,check=True)
 body=res.stdout
 # Longtable columns have wrap widths in Pandoc; no floating figures or hidden answers.
 body=body.replace('\\begin{figure}','\\begin{figure}[htbp]')
 head=PREAMBLE
 values={'ID':bid,'TITLE':b['title'],'SHORT':b['short_title'],'SUBTITLE':b.get('subtitle',''),'DESCRIPTION':b.get('description','按现有笔记与复习资料编排，公式、图表和答案完整展开。第三章范围至3.3；范围外方法不纳入。')}
 for k,v in values.items():head=head.replace('@'+k+'@',texesc(v))
 (WORK/(bid+'.tex')).write_text(head+'\n'+body+'\n\\end{document}\n',encoding='utf-8')

def compile_one(b,passes=2):
 bid=b['id'];results=[]
 for i in range(passes):
  proc=subprocess.run([XELATEX,'-interaction=nonstopmode','-halt-on-error','-file-line-error',bid+'.tex'],cwd=WORK,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  log=proc.stdout.decode('utf-8',errors='replace');(QA/(bid+'_compile_'+str(i+1)+'.txt')).write_text(log,encoding='utf-8')
  results.append(proc.returncode)
  if proc.returncode: return {'id':bid,'ok':False,'tail':log[-2600:]}
 # Keep final deliverables out of work directory.
 dest=BASE/(bid+'_'+b['title']+'.pdf');shutil.copy2(WORK/(bid+'.pdf'),dest)
 return {'id':bid,'ok':True,'path':str(dest),'log_bytes':len(log)}

def update_pages():
 for b in BOOKS:
  aux=WORK/(b['id']+'.aux')
  if aux.exists():
   for k,p in re.findall(r'\\newlabel\{(src[0-9a-f]+)\}\{\{[^}]*\}\{([^}]+)\}',aux.read_text(encoding='utf-8',errors='replace')):PAGE_MAP[k]=p

def audit():
 from pypdf import PdfReader
 results=[]
 for b in BOOKS:
  p=BASE/(b['id']+'_'+b['title']+'.pdf')
  if not p.exists():continue
  r=PdfReader(p);texts=[pg.extract_text() or '' for pg in r.pages]
  log=(WORK/(b['id']+'.log')).read_text(encoding='utf-8',errors='replace')
  row={'id':b['id'],'path':str(p),'pages':len(r.pages),'bytes':p.stat().st_size,'source_files':len(b['files']),'display_math':sum(1 for x in re.findall(r'\\PrintMath\{', (WORK/(b['id']+'.tex')).read_text(encoding='utf-8'))),'missing_characters':list(dict.fromkeys(re.findall(r'Missing character:.*',log))),'overfull_hboxes':re.findall(r'Overfull \\hbox \(([^)]+)\).*',log),'overfull_vboxes':re.findall(r'Overfull \\vbox \(([^)]+)\).*',log),'undefined_references':'There were undefined references' in log,'raw_markers':{s:sum(t.count(s) for t in texts) for s in ['[[','[!answer]','printref:','�']},'blank_pages':[i+1 for i,t in enumerate(texts) if len(t.strip())<12]}
  results.append(row)
  (QA/(b['id']+'_text.txt')).write_text('\n\n'.join('PAGE '+str(i+1)+'\n'+t for i,t in enumerate(texts)),encoding='utf-8')
 (QA/'pdf_audit.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
 oldcoverage=json.loads((QA/'source_coverage.json').read_text(encoding='utf-8')) if (QA/'source_coverage.json').exists() else {}
 (QA/'source_coverage.json').write_text(json.dumps({b['id']:b.get('stats',oldcoverage.get(b['id'],[])) for b in BOOKS},ensure_ascii=False,indent=2),encoding='utf-8')
 (QA/'source_hashes.json').write_text(json.dumps(HASHES,ensure_ascii=False,indent=2),encoding='utf-8')
 (QA/'dependencies.json').write_text(json.dumps({'images':IMAGE_RECORDS,'embeds':EMBEDS,'cross_references':len(CROSS),'page_map':PAGE_MAP},ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps(results,ensure_ascii=False,indent=2))

def main():
 load();ids=sys.argv[1:];selected=[b for b in BOOKS if not ids or b['id'] in ids]
 update_pages()
 asts={}
 for b in selected:
  asts[b['id']]=prepare(b);write_tex(b,asts[b['id']])
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
  for res in ex.map(compile_one,selected):print(json.dumps(res,ensure_ascii=False),flush=True)
 update_pages()
 (WORK/'page_map.json').write_text(json.dumps(PAGE_MAP,ensure_ascii=False,indent=2),encoding='utf-8')
 audit()
if __name__=='__main__':main()
