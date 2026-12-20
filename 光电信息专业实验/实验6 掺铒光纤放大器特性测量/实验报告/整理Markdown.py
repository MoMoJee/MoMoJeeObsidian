"""导出适合Obsidian阅读的Markdown，保留原始读数精度与KaTeX公式。"""
from pathlib import Path
import subprocess
import json
import re

ROOT=Path(__file__).resolve().parent
r=subprocess.run(['pandoc','--from=latex','--to=gfm+tex_math_dollars','--wrap=none','main.tex'],
                 cwd=ROOT,capture_output=True,text=True,encoding='utf-8',check=True)
text=r.stdout
data=json.loads((ROOT/'报告计算数据.json').read_text(encoding='utf-8'))

def fmt(v):
    return f'{v:.6f}'.rstrip('0').rstrip('.')

def table(headers,rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+
                     ['| '+' | '.join(map(str,row))+' |' for row in rows])

tables={}
head=['衰减/dB','输入/μW','混合输出/μW','ASE/μW','净输出/μW','G/dB','NF/dB']
for length,d in data['first_group'].items():
    rows=[[a,fmt(p),fmt(o),fmt(n),fmt(s),f'{g:.2f}',f'{nf:.2f}'] for a,p,o,n,s,g,nf in
          zip(d['attenuation_db'],d['pin'],d['out'],d['ase'],d['signal'],d['gain_db'],d['nf_db'])]
    tables['tab:gain'+length]=f'**{length} m掺铒光纤的增益与噪声数据**\n\n'+table(head,rows)

rows=[[l,f"{s['g0_db']:.3f}",f"{s['target_db']:.3f}",f"{s['pin_uw']:.2f}",
       f"{s['out_uw']:.2f}",f"{s['signal_uw']:.2f}"] for l,s in data['saturation'].items()]
tables['tab:saturation']='**1550 nm、100 mA下的3 dB压缩点图解结果**\n\n'+table(
    ['纤长/m','G0/dB','目标/dB','输入/μW','混合饱和输出/μW','净饱和输出/μW'],rows)
p=data['second_group']
rows=[[i,fmt(o),fmt(n),fmt(s),f'{g:.2f}',f'{nf:.2f}',f'{w:.4f}'] for i,o,n,s,g,nf,w in
      zip(p['current_ma'],p['out'],p['ase'],p['signal'],p['gain_db'],p['nf_db'],p['wp_db_per_ma'])]
tables['tab:pump']='**10 m泵浦扫描（输入1.046 μW）**\n\n'+table(
    ['电流/mA','混合输出/μW','ASE/μW','净输出/μW','G/dB','NF/dB','Wp/(dB/mA)'],rows)

def replace_table(m):
    key=re.search(r'<div id="([^"]+)"',m.group(0)).group(1)
    return tables[key]
text,count=re.subn(r'<div class="adjustbox">.*?</div>\s*</div>',replace_table,text,flags=re.S)
assert count==5,count
text=re.sub(r'<figure[^>]*>\s*<img src="([^"]+)"\s*/>\s*<figcaption>(.*?)</figcaption>\s*</figure>',
            lambda m:'!['+re.sub('<[^>]+>','',m.group(2))+']('+m.group(1)+')',text,flags=re.S)
text=re.sub(r'\$`(.*?)`\$',lambda m:'$'+m.group(1)+'$',text)

def math_block(m):
    formula=m.group(1).strip()
    formula=re.sub(r'\\label\{[^}]+\}','',formula)
    formula=re.sub(r'\\(?:begin|end)\{equation\*?\}','',formula).strip()
    formula=re.sub(r'\\(begin|end)\{align\*?\}',r'\\\1{aligned}',formula)
    return '\n$$\n'+formula+'\n$$\n'
text=re.sub(r'```\s*math\s*\n(.*?)\n```',math_block,text,flags=re.S)
text=re.sub(r'<div class="center">.*?</div>','',text,count=1,flags=re.S)
text=re.sub(r'^# (.+)$',r'## \1',text,flags=re.M)
text=re.sub(r'^## (.+)$',lambda m:m.group(0) if m.group(1) in [
    '实验目的','实验仪器与测量条件','实验原理','实验步骤','实验数据与处理',
    '实验结果与分析','误差分析','实验结论','思考题','实验心得'] else '### '+m.group(1),text,flags=re.M)
text=text.replace('[\[eq:nf\]](#eq:nf)','噪声系数公式')
text=re.sub(r'\n{3,}','\n\n',text).strip()
title='''# 实验六 掺铒光纤放大器特性测量

大恒实验系统

姓名：叶哲昊　学号：24012561　班级：24光电二班　协作者：王章蕴

实验日期：2026年10月23日

'''
text=re.sub(r'式<a href="#eq:nf"[^>]*>.*?</a>','噪声系数公式',text)
result=title+text+'\n'
assert '0.3144' in result and '0.1005' in result and '0.9797' in result
assert 'adjustbox' not in result and '``` math' not in result
(ROOT/'实验6_掺铒光纤放大器特性测量_实验报告.md').write_text(result,encoding='utf-8')
print('Markdown导出完成：5张表格，公式与图片均已转换。')
