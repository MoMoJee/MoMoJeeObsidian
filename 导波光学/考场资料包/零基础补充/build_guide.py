from pathlib import Path
import sys
sys.stdout.reconfigure(encoding="utf-8")
import re,json,subprocess,copy,math,sys
from pypdf import PdfReader,PdfWriter,PageObject,Transformation
from pypdf.generic import NameObject,DictionaryObject,DecodedStreamObject
ROOT=Path(r'D:/PROJECTS/MoMoJeeObsidian/MoMoJeeOsidian');G=Path(__file__).resolve().parent;T=G/'排版';QA=G/'排版检查';QA.mkdir(exist_ok=True)
S=ROOT/'导波光学/考场打印/2026-11-04'
FILES=['00_零基础总入口.md','第二章_原题识别与套用.md','第三章_原题识别与套用.md','第四章_原题识别与套用.md']
for f in FILES:assert (G/f).exists(),f+'尚未完成'
page_map={}
for bid in ['06','07','08']:
 r=PdfReader(next(S.glob(bid+'_*.pdf')))
 for x in r.outline:
  if not isinstance(x,list):
   m=re.match(r'([234]-[DCM]\d{2})\b',x.title)
   if m:page_map[m[1]]={'book':bid,'page':r.get_destination_page_number(x)+1,'title':x.title}
parts=[]
for f in FILES:
 text=(G/f).read_text(encoding='utf-8')
 text=text.translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉','0123456789'))
 text=re.sub(r'==(.+?)==',r'**\1**',text)
 text=re.sub(r'(?<!!)\[\[([^]|]+)\|([^]]+)\]\]',r'\2',text);text=re.sub(r'(?<!!)\[\[([^]]+)\]\]',r'\1',text)
 def add_page(m):
  code=m[0]
  if code not in page_map:raise ValueError('题号不存在 '+code+' in '+f)
  rec=page_map[code];return code+'（'+rec['book']+'册原第'+str(rec['page'])+'页）'
 # Every example identifier receives the actual original page number, preserving usability on paper.
 text=re.sub(r'(?<![A-Za-z0-9])[234]-[DCM]\d{2}(?![A-Za-z0-9])',add_page,text)
 parts.append(text)
merged='\n\n'.join(parts)
assert len(re.findall(r'^## 原作业[234]\.\d+',merged,re.M))==21
(G/'09_零基础原题识别与公式套用指南.md').write_text(merged,encoding='utf-8')
(T/'题号页码映射.json').write_text(json.dumps(page_map,ensure_ascii=False,indent=2),encoding='utf-8')
res=subprocess.run(['pandoc','-f','markdown+tex_math_dollars','-t','json'],input=merged,text=True,encoding='utf-8',capture_output=True,check=True);ast=json.loads(res.stdout)
def texesc(s):
 special={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
 return ''.join(special.get(c,c) for c in s)
def inline(items):
 out=''
 for x in items:
  if x['t']=='Str':out+=x['c']
  elif x['t'] in ['Space','SoftBreak']:out+=' '
  elif x['t']=='Math':out+='（公式）'
  elif isinstance(x.get('c'),list):
   try:out+=inline(x['c'])
   except:pass
 return out

def transform(x):
 if isinstance(x,list):return [transform(y) for y in x]
 if not isinstance(x,dict):return x
 typ=x.get('t');c=x.get('c')
 if typ=='Math':
  style,expr=c;expr=expr.replace('、',r'\text{、}').replace(r'\rm 全',r'\text{全}');x['c'][1]=expr;expr=re.sub(r'\\tag\*?\{([^}]+)\}',lambda m:r'\qquad\text{('+m[1]+')}',expr)
  if style['t']=='DisplayMath':return {'t':'RawInline','c':['latex',r'\PrintMath{'+expr+'}']}
  return x
 if typ=='Header':
  title=texesc(inline(c[2]));key=c[1][0]
  if c[0]==1:return {'t':'RawBlock','c':['latex',r'\clearpage\section{'+title+r'}\label{'+key+r'}\markboth{'+title+r'}{}']}
  if c[0]==2 and inline(c[2]).startswith('原作业'):
   return {'t':'RawBlock','c':['latex',r'\clearpage\subsection{'+title+r'}\label{'+key+r'}\markboth{'+title+r'}{原题识别与套用}']}
  result={k:transform(v) for k,v in x.items()}
  if c[0] in [2,3]:return {'t':'Div','c':[['',[],[]],[result,{'t':'RawBlock','c':['latex',r'\markright{'+title+'}']}]]}
  return result
 return {k:transform(v) for k,v in x.items()}
ast=transform(ast)
res=subprocess.run(['pandoc','-f','json','-t','latex','--wrap=none'],input=json.dumps(ast,ensure_ascii=False),text=True,encoding='utf-8',capture_output=True,check=True)
preamble=r'''\documentclass[11pt,a4paper,twoside]{ctexart}
\usepackage[inner=22mm,outer=18mm,top=23mm,bottom=21mm,headsep=5mm,footskip=9mm]{geometry}
\usepackage{fontspec}
\setCJKmainfont{SimSun}[BoldFont=SimHei,ItalicFont=KaiTi,BoldItalicFont=KaiTi]
\setmainfont{Times New Roman}
\setsansfont{Arial}
\setmonofont{Consolas}
\usepackage{amsmath,amssymb,mathtools,unicode-math}
\setmathfont{Cambria Math}
\usepackage{graphicx,adjustbox,booktabs,longtable,array,multirow,calc,caption}
\usepackage{enumitem,setspace,titlesec,fancyhdr,xcolor,needspace}
\usepackage[normalem]{ulem}
\newcommand{\tightlist}{\setlength{\itemsep}{2pt}\setlength{\parskip}{0pt}}
\newcommand{\pandocbounded}[1]{\begin{adjustbox}{max width=\linewidth,max totalheight=.65\textheight,keepaspectratio}#1\end{adjustbox}}
\newcommand{\PrintMath}[1]{\par\nobreak\vspace{3pt}\noindent\makebox[\linewidth][c]{\begin{adjustbox}{max width=\linewidth}$\displaystyle #1$\end{adjustbox}}\par\vspace{3pt}}
\setlength{\parindent}{0pt}\setlength{\parskip}{4pt plus 1pt minus 1pt}\setstretch{1.15}
\setlength{\emergencystretch}{3em}\setlist{nosep,leftmargin=1.7em,topsep=4pt}
\newcounter{none}
\setcounter{secnumdepth}{0}\setcounter{tocdepth}{2}
\titleformat{\section}{\Large\bfseries\sffamily}{}{0pt}{}
\titleformat{\subsection}{\large\bfseries\sffamily}{}{0pt}{}
\titleformat{\subsubsection}{\normalsize\bfseries\sffamily}{}{0pt}{}
\titlespacing*{\section}{0pt}{2pt}{10pt}\titlespacing*{\subsection}{0pt}{12pt}{6pt}\titlespacing*{\subsubsection}{0pt}{9pt}{4pt}
\renewcommand{\arraystretch}{1.1}\raggedbottom
\pagestyle{fancy}\fancyhf{}\setlength{\headheight}{29pt}
\makeatletter\newcommand{\PrintLocation}{\expandafter\@secondoftwo\botmark}\makeatother
\fancyhead[L]{\parbox[b]{\textwidth}{\fontsize{9}{11}\selectfont\begin{adjustbox}{max width=\textwidth}\strut\nouppercase{\leftmark}\end{adjustbox}\\[-1pt]\fontsize{8}{10}\selectfont\begin{adjustbox}{max width=\textwidth}\strut\nouppercase{\PrintLocation}\end{adjustbox}}}
\fancyfoot[C]{\small 09册\quad·\quad\thepage}\renewcommand{\headrulewidth}{.35pt}
\usepackage[hidelinks,unicode,bookmarksopen=false,pdfencoding=auto]{hyperref}
\hypersetup{pdftitle={导波光学·零基础原题识别与公式套用指南},pdfauthor={MoMoJee}}
\begin{document}\thispagestyle{empty}\vspace*{18mm}
{\sffamily\large 导波光学\par}\vspace{5mm}\hrule height .8pt\vspace{10mm}
{\sffamily\bfseries\Huge 09\par}\vspace{7mm}
{\sffamily\bfseries\LARGE 零基础原题识别与公式套用指南\par}\vspace{8mm}
{\large 看到什么条件\quad 用哪道原题\quad 公式如何代入\par}\vspace{12mm}
{\normalsize 覆盖第二章8题、第三章7题、第四章6题，共21道原作业。逐题列出适用条件、照做步骤、不能照套的变化，以及06—08册完整答案的实际页码。\par}
\vfill{\small 2026年11月4日\quad·\quad 与考场离线资料包配套\par}
\clearpage\markboth{目录}{21道原作业及读题入口}\tableofcontents\clearpage
'''
(T/'main.tex').write_text(preamble+res.stdout+'\n\\end{document}\n',encoding='utf-8')
for i in range(2):
 proc=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','main.tex'],cwd=T,capture_output=True)
 text=proc.stdout.decode('utf-8',errors='replace');(QA/('compile_'+str(i+1)+'.txt')).write_text(text,encoding='utf-8')
 if proc.returncode:raise RuntimeError(text[-6000:])
log=(T/'main.log').read_text(encoding='utf-8',errors='replace')
warnings=[x for x in log.splitlines() if any(s in x for s in ['Overfull','Missing character','undefined','multiply defined'])]
(QA/'排版警告.txt').write_text('\n'.join(warnings),encoding='utf-8')
screen=G/'09_零基础原题识别与公式套用指南_屏幕单页.pdf';screen.write_bytes((T/'main.pdf').read_bytes())
rd=PdfReader(screen);writer=PdfWriter();W,H=841.889764,595.275591
for first in range(0,len(rd.pages),2):
 target=PageObject.create_blank_page(width=W,height=H)
 for j in range(2):
  if first+j>=len(rd.pages):break
  pg=copy.copy(rd.pages[first+j]);pg.pop(NameObject('/Annots'),None);pw,ph=float(pg.mediabox.width),float(pg.mediabox.height);scale=min(W/2/pw,H/ph)
  target.merge_transformed_page(pg,Transformation().scale(scale).translate(j*W/2+(W/2-pw*scale)/2,(H-ph*scale)/2),expand=False)
 stream=DecodedStreamObject();stream.set_data(target.get_contents().get_data()+f'\nq .8 G .25 w {W/2} 14 m {W/2} {H-14} l S Q'.encode());target[NameObject('/Contents')]=stream;writer.add_page(target)
def outline(items,parent=None):
 last=None
 for x in items:
  if isinstance(x,list):outline(x,last or parent)
  else:
   n=rd.get_destination_page_number(x)
   if n is not None:last=writer.add_outline_item(x.title,n//2,parent=parent)
outline(rd.outline)
writer.root_object[NameObject('/ViewerPreferences')]=DictionaryObject({NameObject('/Duplex'):NameObject('/DuplexFlipShortEdge'),NameObject('/PrintScaling'):NameObject('/None')})
writer.add_metadata({'/Title':'导波光学·09·零基础原题识别与公式套用指南','/Subject':'A4横向双页，双面短边翻页，每张1页，100%实际大小'})
printed=G/'09_零基础原题识别与公式套用指南_横向双页_短边翻页.pdf'
with printed.open('wb') as f:writer.write(f)
final=PdfReader(printed);norm=lambda r:re.sub(r'\s+','',''.join(p.extract_text() or '' for p in r.pages))
assert norm(rd)==norm(final)
result={'screen':str(screen),'print':str(printed),'source_pages':len(rd.pages),'print_sides':len(final.pages),'sheets_duplex':math.ceil(len(final.pages)/2),'original_questions':21,'warnings':warnings,'text_identical':True}
(QA/'指南统计.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
