"""以已确认的第一组JSON与最初泵浦记录生成报告数据、图和表。"""
from pathlib import Path
import json
import shutil
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch

ROOT=Path(__file__).resolve().parent
EXP=ROOT.parent
FIG=ROOT/'figures'
FIG.mkdir(exist_ok=True)
first=json.loads((EXP/'数据处理结果/第一组重绘/第一组_计算数据.json').read_text(encoding='utf-8'))
prior=json.loads((EXP/'数据处理结果/计算数据.json').read_text(encoding='utf-8'))
DATA=first['length_scan']
SAT=first['saturation']
P=prior['pump_scan']
H,C,LAM,B0=6.62607015e-34,299792458.,1550e-9,100e9
Q=H*C/LAM*B0*1e6

for length,d in DATA.items():
    p,o,a=map(np.array,[d['pin'],d['out'],d['ase']])
    g=10*np.log10((o-a)/p)
    nf=10*np.log10((a/Q+1)/((o-a)/p))
    assert len(p)==9 and np.allclose(g,d['gain_db']) and np.allclose(nf,d['nf_db'])
    s=SAT[length]
    assert np.isclose(s['signal_uw']/s['pin_uw'],10**(s['target_db']/10))

i=np.array(P['current_ma'],float)
pin=np.array(P['pin'])
out=np.array(P['out'])
ase=np.array(P['ase'])
signal=out-ase
gain=10*np.log10(signal/pin)
nf=10*np.log10((ase/Q+1)/(signal/pin))
wp=gain/i
assert len(i)==16 and np.all(signal>0)
assert np.allclose(gain,P['gain_db']) and np.allclose(nf,P['nf_db'])
assert np.allclose(wp,P['wp_db_per_ma'])
itr_gain=i[1]-gain[1]*(i[2]-i[1])/(gain[2]-gain[1])
itr_power=i[1]+(pin[1]-signal[1])*(i[2]-i[1])/(signal[2]-signal[1])
peak=int(np.argmax(wp))
facts={'first_group_pump_ma':100,'second_group_edf_m':10,
       'second_group_pin_uw':1.046,'itr_gain_ma':float(itr_gain),
       'itr_power_ma':float(itr_power),'wp_peak_current_ma':float(i[peak]),
       'wp_peak_db_per_ma':float(wp[peak]),'hnu_b0_uw':Q}
(ROOT/'报告计算数据.json').write_text(json.dumps({
    'conditions':{'lambda_nm':1550,'bandwidth_ghz':100,'experiment_date':'2026-10-23',
                  'first_group_pump_ma':100,'second_group_edf_m':10,
                  'second_group_pin_uw':1.046,'plateau_attenuation_db':[30,35,40]},
    'first_group':DATA,'saturation':SAT,'second_group':P,'derived':facts},
    ensure_ascii=False,indent=2),encoding='utf-8')

first_fig=EXP/'数据处理结果/第一组重绘/绘图'
copies={'01_三种纤长增益比较':'01_gain_input',
        '02_三种纤长噪声系数比较':'02_nf_input',
        '03_三种纤长3dB压缩点':'03_compression',
        '04_5m独立曲线':'04_edf5',
        '05_10m独立曲线':'05_edf10',
        '06_15m独立曲线':'06_edf15'}
for src,dest in copies.items():
    for ext in ['png','svg']:
        shutil.copy2(first_fig/(src+'.'+ext),FIG/(dest+'.'+ext))

font=FontProperties(fname=r'C:\Windows\Fonts\simhei.ttf')
plt.rcParams.update({'font.family':font.get_name(),'font.size':11,
                     'axes.unicode_minus':False,'axes.spines.top':False,
                     'axes.spines.right':False,'svg.fonttype':'none'})
colors={'5':'#2874A6','10':'#D87914','15':'#26815C'}
markers={'5':'o','10':'s','15':'^'}

def style(ax):
    ax.grid(True,alpha=.22)
    ax.tick_params(direction='out')

def save(fig,name):
    fig.savefig(FIG/(name+'.png'),dpi=240,bbox_inches='tight')
    fig.savefig(FIG/(name+'.svg'),bbox_inches='tight')
    plt.close(fig)

fig,ax=plt.subplots(figsize=(8.4,4.6),layout='constrained')
ax.plot(i,gain,'o-',color='#73539D',ms=5)
ax.axhline(0,color='#888888',ls='--',lw=1)
ax.axvline(itr_gain,color='#B23A32',ls=':',lw=1.2)
ax.scatter([itr_gain],[0],color='#B23A32',zorder=5)
ax.annotate(f'净增益过零：约{itr_gain:.1f} mA',xy=(itr_gain,0),xytext=(130,-5),
            arrowprops={'arrowstyle':'->','color':'#666666'},fontsize=10)
ax.set(xlabel='泵浦电流 $I_{980}$ / mA',ylabel='增益 G / dB',
       title='10 m泵浦扫描：增益（输入1.046 μW）')
style(ax);save(fig,'07_pump_gain')

fig,axs=plt.subplots(2,1,figsize=(8.4,7.2),sharex=True,layout='constrained')
axs[0].plot(i,out,'o-',label='混合输出 $P_{out}$',color='#73539D',ms=4)
axs[0].plot(i,ase,'s--',label='ASE功率 $P_{ASE}$',color='#A37B36',ms=4)
axs[0].set(ylabel='功率 / μW',title='泵浦电流与混合输出、ASE功率')
axs[0].legend(framealpha=1)
axs[1].plot(i,signal,'o-',color='#2874A6',ms=4)
axs[1].axhline(1.046,color='#888888',ls=':',label='输入1.046 μW')
axs[1].set(xlabel='泵浦电流 $I_{980}$ / mA',ylabel='净信号输出 $P_s$ / μW',
           title='扣除ASE后的信号输出')
axs[1].legend(framealpha=1)
for ax in axs:style(ax)
save(fig,'08_pump_power')

fig,axs=plt.subplots(2,1,figsize=(8.4,7.2),sharex=True,layout='constrained')
axs[0].plot(i,nf,'o-',color='#26815C',ms=4)
axs[0].set(ylabel='噪声系数 NF / dB',title='噪声系数与泵浦电流（1550 nm，100 GHz）')
axs[1].plot(i,wp,'o-',color='#D87914',ms=4)
axs[1].scatter([i[peak]],[wp[peak]],color='#B23A32',zorder=5)
axs[1].annotate(f'采样点最大值：{i[peak]:.0f} mA，{wp[peak]:.4f} dB/mA',
                xy=(i[peak],wp[peak]),xytext=(145,-.10),fontsize=9,
                arrowprops={'arrowstyle':'->','color':'#666666'})
axs[1].axhline(0,color='#888888',lw=.8)
axs[1].set(xlabel='泵浦电流 $I_{980}$ / mA',ylabel='$W_p$ / (dB/mA)',
           title='讲义泵浦指标 $W_p=G/I_{980}$')
for ax in axs:style(ax)
save(fig,'09_pump_nf_wp')

fig,axs=plt.subplots(2,2,figsize=(11.2,8.0),layout='constrained')
for length,d in DATA.items():
    ix=np.argsort(d['pin'])
    for ax,key in [(axs[0,0],'gain_db'),(axs[0,1],'nf_db')]:
        ax.plot(np.array(d['pin_dbm'])[ix],np.array(d[key])[ix],
                marker=markers[length],color=colors[length],ms=4,label=f'{length} m')
for ax in axs[0]:
    ax.set_xlabel('输入功率 / dBm');ax.legend(fontsize=9,framealpha=1)
axs[0,0].set(title='第一组：100 mA增益曲线',ylabel='G / dB')
axs[0,1].set(title='第一组：噪声系数曲线',ylabel='NF / dB')
axs[1,0].plot(i,gain,'o-',color='#73539D',ms=4)
axs[1,0].axhline(0,ls='--',color='#888888',lw=.8)
axs[1,0].axvline(itr_gain,ls=':',color='#B23A32')
axs[1,0].set(title='第二组：10 m泵浦增益',ylabel='G / dB',xlabel='泵浦电流 / mA')
axs[1,1].plot(i,wp,'o-',color='#D87914',ms=4)
axs[1,1].set(title='第二组：泵浦指标',ylabel='$W_p$ / (dB/mA)',xlabel='泵浦电流 / mA')
for ax in axs.ravel():style(ax)
save(fig,'10_overview')

# Schematic measurement chain, avoiding conflicting splitter port labels in the handout.
fig,ax=plt.subplots(figsize=(10.2,3.6),layout='constrained')
ax.set_xlim(0,10);ax.set_ylim(0,3.7);ax.axis('off')
def box(x,y,w,h,label,fc='#F3F6F9'):
    patch=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.04',fc=fc,ec='#374151',lw=1.2)
    ax.add_patch(patch);ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=10)
def arrow(a,b):
    ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'->','lw':1.4,'color':'#374151'})
box(.1,1.2,1.1,.6,'1550 nm\nDFB光源')
box(1.65,1.2,1.3,.6,'可调衰减器')
box(3.4,1.2,1.1,.6,'输入监测\n支路')
box(5.0,1.2,1.6,.6,'EDFA模块\nWDM＋EDF＋隔离器')
box(7.1,1.2,1.1,.6,'带通滤波器')
box(8.7,1.2,1.1,.6,'输出功率计')
for a,b in [((1.2,1.5),(1.65,1.5)),((2.95,1.5),(3.4,1.5)),
            ((4.5,1.5),(5,1.5)),((6.6,1.5),(7.1,1.5)),((8.2,1.5),(8.7,1.5))]:arrow(a,b)
box(5.0,2.5,1.6,.55,'980 nm泵浦源',fc='#FFF3E2');arrow((5.8,2.5),(5.8,1.8))
box(3.3,2.5,1.3,.55,'输入功率计',fc='#EAF5ED');arrow((3.95,1.8),(3.95,2.5))
ax.text(.1,3.38,'测量原理示意（端口及内部连接以实机为准）',fontsize=11)
ax.text(.1,.34,'测ASE：保持泵浦，断开EDFA信号输入；在同一输出参考面读取噪声。',fontsize=9)
save(fig,'00_system')

def fmt(v):
    return f'{v:.6f}'.rstrip('0').rstrip('.')

def latex_table(caption,label,headers,rows):
    return '\n'.join([r'\begin{table}[H]',r'\centering',
        '\\caption{'+caption+'}\\label{'+label+'}',
        r'{\small\setstretch{1.0}\renewcommand{\arraystretch}{1.16}',
        r'\begin{adjustbox}{max width=\textwidth}\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}'+'c'*len(headers)+r'@{}}',
        r'\toprule',' & '.join(headers)+r'\\\midrule']+
        [' & '.join(map(str,row))+r'\\' for row in rows]+
        [r'\bottomrule\end{tabular*}\end{adjustbox}}',r'\end{table}'])

gain_head=[r'$A$/dB',r'$P_{in}$/μW',r'$P_{out}$/μW',r'$P_{ASE}$/μW',r'$P_s$/μW',r'$G$/dB',r'$NF$/dB']
for length,d in DATA.items():
    table_rows=[[a,fmt(p),fmt(o),fmt(n),fmt(s),f'{g:.2f}',f'{f:.2f}']
         for a,p,o,n,s,g,f in zip(d['attenuation_db'],d['pin'],d['out'],d['ase'],d['signal'],d['gain_db'],d['nf_db'])]
    (ROOT/f'table_gain_{length}.tex').write_text(latex_table(f'{length} m掺铒光纤的增益与噪声数据',f'tab:gain{length}',gain_head,table_rows),encoding='utf-8')

sum_rows=[[l,f"{s['g0_db']:.3f}",f"{s['target_db']:.3f}",f"{s['pin_uw']:.2f}",f"{s['out_uw']:.2f}",f"{s['signal_uw']:.2f}"] for l,s in SAT.items()]
(ROOT/'table_saturation.tex').write_text(latex_table('1550 nm、100 mA下的3 dB压缩点图解结果','tab:saturation',
    [r'纤长/m',r'$G_0$/dB',r'目标/dB',r'\makecell{输入\\μW}',r'\makecell{混合输出\\μW}',r'\makecell{净输出\\μW}'],sum_rows),encoding='utf-8')
p_rows=[[f'{current:.0f}',fmt(o),fmt(a),fmt(s),f'{g:.2f}',f'{f:.2f}',f'{w:.4f}'] for current,o,a,s,g,f,w in zip(i,out,ase,signal,gain,nf,wp)]
(ROOT/'table_pump.tex').write_text(latex_table('10 m掺铒光纤的泵浦扫描数据（输入1.046 μW）','tab:pump',
    [r'$I$/mA',r'$P_{out}$/μW',r'$P_{ASE}$/μW',r'$P_s$/μW',r'$G$/dB',r'$NF$/dB',r'\makecell{$W_p$\\dB/mA}'],p_rows),encoding='utf-8')

(ROOT/'数据来源与复算说明.md').write_text('''# 数据来源与复算说明

- 第一组固定采用用户确认的 `../数据处理结果/第一组重绘/第一组_计算数据.json`，27个点与图均保持一致；最终泵浦电流由用户补充确认为100 mA。
- 第二组使用最初 `../实验数据/微信图片_20261023170502_6346_11.png` 对应的16个点。输入1.046 μW，纤长由用户确认为10 m。
- ASE、混合输出及输入均按μW运算，NF带宽100 GHz，信号波长1550 nm。
- 第一组曲线从已确认结果复制，报告新增第二组曲线、总览与原理示意图。
- `生成报告数据与图.py`复算全部公式并生成JSON、表格和图；随后在本目录运行两遍 `xelatex -interaction=nonstopmode main.tex`。
- 固定插损未提供标定数值，报告保留测量参考面间的净增益，不另作数值补偿。
''',encoding='utf-8')
print(json.dumps(facts,ensure_ascii=False,indent=2))
