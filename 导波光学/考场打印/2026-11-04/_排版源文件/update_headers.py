from pathlib import Path
p=Path(r'D:/PROJECTS/MoMoJeeObsidian/MoMoJeeOsidian/导波光学/考场打印/2026-11-04/_排版源文件/build_print.py')
s=p.read_text(encoding='utf-8')
s=s.replace('BOOKS=[];FILE_BOOK={};FILE_ID={};PAGE_MAP={};','BOOKS=[];FILE_BOOK={};FILE_ID={};HEADER_INFO={};PAGE_MAP={};')
s=s.replace("r'\\clearpage\\section{'+texesc(title)+r'}\\label{'+key+'}'", "r'\\clearpage\\section{'+texesc(title)+r'}\\label{'+key+r'}\\markboth{'+texesc(HEADER_INFO.get(key,title))+r'}{篇首}'")
s=s.replace("  return {'t':'Header','c':c}\n if typ=='Table':", "  if c[0] in [2,3]:\n   heading=texesc(inlines_text(c[2]))\n   return {'t':'Div','c':[['',[],[]],[{'t':'Header','c':c},{'t':'RawBlock','c':['latex',r'\\markright{'+heading+'}']}]]}\n  return {'t':'Header','c':c}\n if typ=='Table':")
old=r'''\setlength{\headheight}{15pt}
\fancyhead[LE,RO]{\small 导波光学 · 考场资料}
\fancyhead[LO,RE]{\small @SHORT@}'''
new=r'''\setlength{\headheight}{29pt}
\makeatletter
\newcommand{\PrintLocation}{\expandafter\@secondoftwo\botmark}
\makeatother
\fancyhead[L]{\parbox[b]{\textwidth}{\fontsize{9}{11}\selectfont\begin{adjustbox}{max width=\textwidth}\strut\nouppercase{\leftmark}\end{adjustbox}\\[-1pt]\fontsize{8}{10}\selectfont\begin{adjustbox}{max width=\textwidth}\strut\nouppercase{\PrintLocation}\end{adjustbox}}}'''
assert old in s
s=s.replace(old,new)
s=s.replace('\\tableofcontents\n\\clearpage','\\markboth{@ID@册 · @SHORT@}{目录}\n\\tableofcontents\n\\clearpage')
s=s.replace("  key=FILE_ID[p.as_posix()]\n  if f.get('appendix')", "  key=FILE_ID[p.as_posix()]\n  HEADER_INFO[key]=p.stem.replace('_',' ')\n  if f.get('appendix')")
p.write_text(s,encoding='utf-8')
