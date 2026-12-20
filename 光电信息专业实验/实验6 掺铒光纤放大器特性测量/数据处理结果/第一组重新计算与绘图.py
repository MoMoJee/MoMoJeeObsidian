"""重算第一组（5/10/15 m输入扫描），调用同目录共享原始数据和计算公式。"""
from pathlib import Path
import runpy
import json
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
ns = runpy.run_path(str(ROOT/'数据计算与绘图.py'))
DATA, SAT = ns['DATA'], ns['SAT']
COLORS, MARKERS = ns['COLORS'], ns['MARKERS']
OUT = ROOT/'第一组重绘'
FIG = OUT/'绘图'
FIG.mkdir(parents=True,exist_ok=True)

def style(ax):
    ax.grid(True,alpha=.22)
    ax.tick_params(direction='out')

def save(fig,name):
    fig.savefig(FIG/(name+'.png'),dpi=240,bbox_inches='tight')
    fig.savefig(FIG/(name+'.svg'),bbox_inches='tight')
    plt.close(fig)

for key,ylabel,title,name in [
        ('gain_db','增益 G / dB','三种纤长：增益与输入功率','01_三种纤长增益比较'),
        ('nf_db','噪声系数 NF / dB','三种纤长：噪声系数与输入功率','02_三种纤长噪声系数比较')]:
    fig,ax=plt.subplots(figsize=(8.6,4.4),layout='constrained')
    for length,d in DATA.items():
        ix=np.argsort(d['pin'])
        ax.plot(np.array(d['pin_dbm'])[ix],np.array(d[key])[ix],
                marker=MARKERS[length],color=COLORS[length],label=f'{length} m')
    ax.set(xlabel='输入功率 $P_{in}$ / dBm',ylabel=ylabel,title=title)
    ax.legend(title='掺铒光纤长度',framealpha=1)
    style(ax);save(fig,name)

def gain_panel(ax,length,annotate=True):
    d,s=DATA[length],SAT[length]
    ix=np.argsort(d['pin'])
    ax.plot(np.array(d['pin_dbm'])[ix],np.array(d['gain_db'])[ix],
            marker=MARKERS[length],color=COLORS[length],label='实测增益')
    ax.axhline(s['g0_db'],ls='--',color='#888888',lw=1,
               label=f"平台均值 {s['g0_db']:.2f} dB")
    ax.axhline(s['target_db'],ls=':',color='#B23A32',lw=1.4,
               label=f"3 dB目标 {s['target_db']:.2f} dB")
    ax.axvline(s['pin_dbm'],ls=':',color='#B23A32',lw=1.1)
    ax.scatter([s['pin_dbm']],[s['target_db']],color='#B23A32',zorder=5)
    ax.set(title=f'{length} m：增益与3 dB压缩点',
           xlabel='输入功率 $P_{in}$ / dBm',ylabel='增益 G / dB')
    if annotate:
        ax.text(.03,.11,f"交点输入≈{s['pin_uw']:.0f} μW；混合输出≈{s['out_uw']:.0f} μW",
                transform=ax.transAxes,fontsize=9,
                bbox={'facecolor':'white','edgecolor':'none','alpha':.9})
    ax.legend(loc='lower left',bbox_to_anchor=(.01,.24),fontsize=8,framealpha=1)
    style(ax)

def noise_panel(ax,length):
    d=DATA[length];ix=np.argsort(d['pin'])
    ax.plot(np.array(d['pin_dbm'])[ix],np.array(d['nf_db'])[ix],
            marker=MARKERS[length],color=COLORS[length])
    ax.set(title=f'{length} m：噪声系数',xlabel='输入功率 $P_{in}$ / dBm',ylabel='NF / dB')
    style(ax)

fig,axs=plt.subplots(3,1,figsize=(8.3,10),layout='constrained')
for ax,length in zip(axs,DATA):
    gain_panel(ax,length)
save(fig,'03_三种纤长3dB压缩点')

for length in DATA:
    fig,axs=plt.subplots(2,1,figsize=(8.3,7),layout='constrained')
    gain_panel(axs[0],length)
    noise_panel(axs[1],length)
    fig.suptitle(f'{length} m 掺铒光纤（1550 nm，100 GHz；已扣ASE）',fontsize=13)
    save(fig,f'0{length//5+3}_{length}m独立曲线')

fig,axs=plt.subplots(3,2,figsize=(11.4,10),layout='constrained')
for row,length in enumerate(DATA):
    gain_panel(axs[row,0],length)
    noise_panel(axs[row,1],length)
save(fig,'07_三种纤长独立曲线总览')

rows = ns['gain_rows']
md_table=ns['md_table']
headers=['衰减/dB','输入/μW','混合输出/μW','ASE/μW','净输出/μW','G/dB','NF/dB']
summary=[]
for length,s in SAT.items():
    summary.append([str(length),f"{s['g0_db']:.3f}",f"{s['target_db']:.3f}",
                    f"{s['pin_uw']:.2f}",f"{s['out_uw']:.2f}",f"{s['signal_uw']:.2f}"])
summary_headers=['纤长/m','平台G0/dB','目标G/dB','压缩点输入/μW','混合饱和输出/μW','净饱和输出/μW']

intro='采用2026-10-23最新记录：5 m为18:48图、10 m为18:53图、15 m为18:58图，每组9点，共27点。功率均为μW；信号波长1550 nm，有效带宽按老师指定取100 GHz。各图未注明固定泵浦电流。'
method='三组统一取30、35、40 dB衰减点（输入约0.1～1 μW）的分贝增益算术平均作为小信号平台。15 m的20、25 dB点低于弱输入平台，因此本版改用三个更弱输入点；5 m平台由先前约5.67 dB调整为约5.71 dB。'
interpolation='在增益对输入功率dBm的图中，用相邻实测点作直线插值，求G=G0−3的交点。交点净输出按Ps=Pin×10^[(G0−3)/10]计算，再加按同一比例插值的ASE得到混合输出。采用同一增益模型计算交点输入和输出；稀疏采样限制精度。'
notes='最弱输入处三组净输出分别为0.37、1.09、1.33 μW，功率相减使这些点对读数波动和ASE误差敏感。三组泵浦工作点未记录，纤长比较只适用于各自实际测量条件。大恒讲义使用断开输入时的ASE，接入信号后实际ASE可能变化；所得增益和NF包含这一近似的影响。'
md=['# 实验6 第一组：5 m、10 m、15 m表格与曲线重绘',intro,
    '## 公式与取值',
    r'$$P_s=P_{out}-P_{ASE},\quad G_1=\frac{P_s}{P_{in}},\quad G=10\log_{10}G_1.$$',
    r'$$NF=10\log_{10}\left(\frac{P_{ASE}}{h\nu G_1B_0}+\frac1{G_1}\right),\quad \nu=c/\lambda.$$',
    f"$h\\nu B_0={ns['Q_UW']:.9f}\\,\\mu\\mathrm W$。G与NF显示两位小数；完整数值见JSON。显示位数不代表测量精度。",
    '## 三种纤长完整表格']
for length,d in DATA.items():
    md.extend([f'### {length} m',md_table(headers,rows(d)),
               f"原始记录：[图片](../../实验数据/{d['source']})。"])
md.extend(['## 3 dB压缩点与饱和输出',method,interpolation,
           md_table(summary_headers,summary),
           '三组均已覆盖3 dB压缩点。5 m交点位于5～0 dB衰减之间，10 m位于10～5 dB之间，15 m位于15～10 dB之间。',
           '## 比较图','![增益比较](绘图/01_三种纤长增益比较.png)',
           '![NF比较](绘图/02_三种纤长噪声系数比较.png)',
           '![3 dB压缩点](绘图/03_三种纤长3dB压缩点.png)',
           '## 各纤长独立曲线'] )
for length in DATA:
    md.append(f'![{length} m独立曲线](绘图/0{length//5+3}_{length}m独立曲线.png)')
md.extend(['## 结果说明',notes,
           'NF按100 GHz计算仍高于讲义的一般参考范围，建议复核ASE是否为同一滤波带宽内的功率，以及输入输出的测量参考面。保留原始读数的计算结果。',
           '本结果由上一级目录的“第一组重新计算与绘图.py”生成；共享原始数据及公式在“数据计算与绘图.py”。'])
(OUT/'第一组_表格与曲线.md').write_text('\n\n'.join(md)+'\n',encoding='utf-8')
(OUT/'第一组_计算数据.json').write_text(json.dumps({
    'conditions':{'lambda_nm':1550,'bandwidth_ghz':100,'power_unit':'μW',
                  'plateau_attenuation_db':[30,35,40],
                  'fixed_pump_current_ma':None,
                  'gain_interpolation_axis':'input dBm'},
    'length_scan':DATA,'saturation':SAT},ensure_ascii=False,indent=2),encoding='utf-8')

def table(head,body):
    return '\n'.join([r'\begin{center}\small\renewcommand{\arraystretch}{1.10}',
        r'\begin{adjustbox}{max width=\textwidth}\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}'+'c'*len(head)+r'@{}}',
        r'\toprule',' & '.join(head)+r'\\\midrule']+
        [' & '.join(map(str,row))+r'\\' for row in body]+
        [r'\bottomrule\end{tabular*}\end{adjustbox}\end{center}'])

tex=[r'''\documentclass[UTF8,a4paper,11pt,fontset=windows]{ctexart}
\usepackage[left=18mm,right=18mm,top=18mm,bottom=18mm]{geometry}
\usepackage{amsmath,booktabs,makecell,adjustbox,graphicx,fontspec,setspace,fancyhdr}
\setmainfont{Times New Roman}
\setstretch{1.25}
\setlength{\parskip}{4pt}
\pagestyle{fancy}\fancyhf{}\setlength{\headheight}{15pt}
\fancyhead[L]{\small 实验6\quad 掺铒光纤放大器特性测量}
\fancyhead[R]{\small 第一组：三种纤长}
\fancyfoot[C]{\thepage}
\begin{document}
\begin{center}{\LARGE\bfseries 第一组表格与曲线重绘}\par\vspace{2mm}
5 m、10 m、15 m\quad 增益、噪声系数与3 dB压缩点\end{center}
\section*{数据与公式}
''',intro,r'''
\begin{align*}
P_s&=P_{out}-P_{ASE},&G_1&=P_s/P_{in},\\
G&=10\log_{10}G_1,&NF&=10\log_{10}\left(\frac{P_{ASE}}{h\nu G_1B_0}+\frac1{G_1}\right).
\end{align*}
''',f"取 $\\nu=c/\\lambda$，$h=6.62607015\\times10^{{-34}}$ J·s，$c=299792458$ m/s，则 $h\\nu B_0={ns['Q_UW']:.9f}$ μW。",
    r'\section*{小信号平台与3 dB压缩结果}',method,
    table([r'纤长/m',r'$G_0$/dB',r'目标/dB',r'\makecell{输入\\μW}',
           r'\makecell{混合输出\\μW}',r'\makecell{净输出\\μW}'],summary),
    r'在增益对输入功率dBm的图中，用相邻实测点作直线插值，求 $G=G_0-3$ 的交点。交点净输出按 $P_s=P_{in}10^{(G_0-3)/10}$ 计算，再加按同一比例插值的ASE得到混合输出。稀疏采样限制精度。',
    '三组均已覆盖3 dB压缩点。5 m交点位于5～0 dB衰减之间；10 m位于10～5 dB之间，15 m位于15～10 dB之间。',
    r'\section*{结果使用范围}',notes,
    r'NF按100 GHz带宽计算；若结果高于讲义参考范围，应复核ASE测量带宽、滤波器与输入输出参考面。',
    r'\newpage\section*{表1：完整数据与计算结果}']
thead=[r'衰减/dB',r'$P_{in}$/μW',r'$P_{out}$/μW',r'$P_{ASE}$/μW',r'$P_s$/μW',r'$G$/dB',r'$NF$/dB']
for length,d in DATA.items():
    tex.extend([f'\\subsection*{{{length} m掺铒光纤}}',table(thead,rows(d))])
tex.extend([
    r'\small 注：输入、混合输出与ASE为原图读数，净输出、G与NF为计算值。\normalsize',
    r'\newpage\section*{图1：三种纤长的增益与噪声比较}',
    r'\begin{center}\includegraphics[width=.98\textwidth]{绘图/01_三种纤长增益比较.png}\end{center}',
    r'\begin{center}\includegraphics[width=.98\textwidth]{绘图/02_三种纤长噪声系数比较.png}\end{center}',
    r'\small 横轴为实测输入功率换算的dBm：$P_{in}(\mathrm{dBm})=10\log_{10}[P_{in}(\mu\mathrm W)/1000]$。折线只连接测量点。\normalsize',
    r'\newpage\section*{图2：3 dB压缩点作图}',
    r'\begin{center}\includegraphics[width=.97\textwidth,height=.79\textheight,keepaspectratio]{绘图/03_三种纤长3dB压缩点.png}\end{center}',
    r'虚线为小信号平台均值，红色点线为平台减3 dB的目标与交点输入。饱和输出由同一增益插值模型计算，属于图解估计。',
    r'\newpage\section*{图3：各纤长的独立曲线}',
    r'\begin{center}\includegraphics[width=\textwidth,height=.79\textheight,keepaspectratio]{绘图/07_三种纤长独立曲线总览.png}\end{center}',
    r'左列为增益及3 dB交点，右列为噪声系数。各纤长的单独高清PNG与SVG均保存在“绘图”文件夹中。',
    r'\end{document}'])
(OUT/'第一组_表格与曲线.tex').write_text('\n\n'.join(tex),encoding='utf-8')
print('第一组汇总：')
for row in summary:
    print(' | '.join(row))
