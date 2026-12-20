from pathlib import Path
import json
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties

ROOT = Path(__file__).resolve().parent
FIG = ROOT / '绘图'
FIG.mkdir(exist_ok=True)
font = FontProperties(fname=r'C:\Windows\Fonts\simhei.ttf')
plt.rcParams.update({'font.family': font.get_name(), 'font.size': 11,
                     'axes.unicode_minus': False, 'axes.spines.top': False,
                     'axes.spines.right': False, 'svg.fonttype': 'none'})
H, C, LAMBDA, B0 = 6.62607015e-34, 299792458., 1550e-9, 100e9
Q_UW = H * C / LAMBDA * B0 * 1e6
RAW = {
    5: {'source': '5m_1848记录_20261023.jpg',
        'pin': [1000,313.7,99.82,31.13,9.828,3.167,1.006,.3144,.1005],
        'out': [1357,715.9,312.7,122.1,49.17,24.44,16.36,13.90,13.06],
        'ase': [12.69]*9},
    10: {'source': '10m_1853记录_20261023.jpg',
         'pin': [1000,316.7,97.98,31.26,9.780,3.145,.9797,.3087,.0998],
         'out': [1631,1098,633.2,304.2,137.3,71.37,48.03,40.89,38.43],
         'ase': [37.34,37.34,37.35,37.34,37.37,37.34,37.36,37.34,37.34]},
    15: {'source': '15m_1858记录_20261023.jpg',
         'pin': [1001,315.0,99.12,31.51,10.02,3.166,1.006,.3173,.1001],
         'out': [1453,1017,638.0,341.0,164.0,85.09,62.91,54.03,51.12],
         'ase': [49.80,49.78,49.79,49.81,49.80,49.81,49.80,49.79,49.79]},
}
PUMP = {'source': '微信图片_20261023170502_6346_11.png', 'pin_fixed':1.046,
        'current':[62,82,102,122,142,162,182,202,222,242,262,282,302,322,342,350],
        'out':[1.122,14.52,39.91,63.75,85.43,103.9,120.0,134.0,146.8,158.0,168.4,177.6,186.0,193.9,201.3,203.9],
        'ase':[1.068,13.64,37.30,59.59,79.81,97.09,112.0,125.1,137.0,147.4,157.1,165.6,173.5,180.9,187.8,190.3]}

def derive(pin, out, ase):
    pin, out, ase = map(lambda v: np.asarray(v, dtype=float), (pin, out, ase))
    signal = out - ase
    assert np.all(signal > 0) and np.all(pin > 0)
    ratio = signal / pin
    gain = 10*np.log10(ratio)
    nf = 10*np.log10((ase/Q_UW + 1)/ratio)
    # Independent algebraic evaluation in watts checks the unit conversion.
    nf_w = 10*np.log10((ase*1e-6 + H*C/LAMBDA*B0) * (pin*1e-6)
                      / (H*C/LAMBDA*B0 * (signal*1e-6)))
    assert np.allclose(nf, nf_w, atol=1e-12)
    return {'pin':pin.tolist(), 'out':out.tolist(), 'ase':ase.tolist(),
            'signal':signal.tolist(), 'gain_linear':ratio.tolist(),
            'gain_db':gain.tolist(), 'nf_db':nf.tolist(),
            'pin_dbm':(10*np.log10(pin/1000)).tolist()}

DATA = {}
for length, raw in RAW.items():
    DATA[length] = derive(raw['pin'], raw['out'], raw['ase'])
    DATA[length]['attenuation_db'] = raw.get('attenuation_db',list(range(0,45,5)))
    DATA[length]['source'] = raw['source']
PD = derive([PUMP['pin_fixed']]*16, PUMP['out'], PUMP['ase'])
PD['current_ma'] = PUMP['current']
PD['wp_db_per_ma'] = (np.array(PD['gain_db'])/PUMP['current']).tolist()
PD['source'] = PUMP['source']

# Latest three data sets show their common small-signal region at 30,35,40 dB.
# In particular, the 15 m 20/25 dB points are below the weaker-input plateau.
SAT = {}
for length, d in DATA.items():
    plateau_ids=[d['attenuation_db'].index(a) for a in [30,35,40]]
    g0 = float(np.mean(np.array(d['gain_db'])[plateau_ids]))
    target = g0-3
    s = {'g0_db':g0, 'target_db':target, 'plateau_attenuation_db':[30,35,40]}
    # Find the crossing towards increasing input. Do not extrapolate beyond data.
    ids = np.argsort(d['pin'])
    for a,b in zip(ids[:-1], ids[1:]):
        ga,gb = d['gain_db'][a],d['gain_db'][b]
        if ga >= target and gb <= target:
            t = (target-ga)/(gb-ga)
            x = (1-t)*d['pin_dbm'][a]+t*d['pin_dbm'][b]
            pin = 1000*10**(x/10)
            signal = pin*10**(target/10)
            ase = (1-t)*d['ase'][a]+t*d['ase'][b]
            s.update({'pin_uw':pin,'pin_dbm':x,'signal_uw':signal,
                      'ase_uw':ase,'out_uw':signal+ase,
                      'bracket_attenuation_db':[d['attenuation_db'][a],d['attenuation_db'][b]],
                      'interpolation_fraction':float(t)})
            break
    SAT[length] = s

SAT5_SUMMARY=(f"5 m取30、35、40 dB衰减三点的小信号增益均值为{SAT[5]['g0_db']:.3f} dB，"
              f"3 dB压缩目标为{SAT[5]['target_db']:.3f} dB。最大输入{DATA[5]['pin'][0]:g} μW处"
              f"增益为{DATA[5]['gain_db'][0]:.3f} dB，相对平台下降{SAT[5]['g0_db']-DATA[5]['gain_db'][0]:.3f} dB。"
              f"交点位于313.7～1000 μW之间，按增益对输入dBm的折线插值，输入约{SAT[5]['pin_uw']:.2f} μW，"
              f"混合输出约{SAT[5]['out_uw']:.2f} μW，净信号输出约{SAT[5]['signal_uw']:.2f} μW。")

ga,gb = PD['gain_db'][1:3]
ITH = 82 + (0-ga)/(gb-ga)*20
ITH_POWER = 82 + (PUMP['pin_fixed']-PD['signal'][1])/(PD['signal'][2]-PD['signal'][1])*20
COLORS = {5:'#2874A6',10:'#D87914',15:'#26815C'}
MARKERS = {5:'o',10:'s',15:'^'}

def style(ax):
    ax.grid(True, alpha=.23)
    ax.tick_params(direction='out')

def save(fig, name):
    fig.savefig(FIG/(name+'.png'), dpi=220, bbox_inches='tight')
    fig.savefig(FIG/(name+'.svg'), bbox_inches='tight')
    plt.close(fig)

fig,ax=plt.subplots(figsize=(8.2,4.8),layout='constrained')
for length,d in DATA.items():
    ix=np.argsort(d['pin'])
    ax.plot(np.array(d['pin_dbm'])[ix],np.array(d['gain_db'])[ix],
            color=COLORS[length],marker=MARKERS[length],label=f'{length} m')
ax.axhline(0,color='#666666',lw=.8)
ax.set(xlabel='输入功率 $P_{in}$ / dBm',ylabel='增益 G / dB',
       title='不同纤长的增益与输入功率关系')
ax.legend(title='掺铒光纤长度');style(ax);save(fig,'01_增益与输入功率')

fig,ax=plt.subplots(figsize=(8.2,4.8),layout='constrained')
for length,d in DATA.items():
    ix=np.argsort(d['pin'])
    ax.plot(np.array(d['pin_dbm'])[ix],np.array(d['nf_db'])[ix],
            color=COLORS[length],marker=MARKERS[length],label=f'{length} m')
ax.set(xlabel='输入功率 $P_{in}$ / dBm',ylabel='噪声系数 NF / dB',
       title='噪声系数与输入功率关系（1550 nm，100 GHz）')
ax.legend();style(ax);save(fig,'02_噪声系数与输入功率')

fig,axs=plt.subplots(3,1,figsize=(8,9.4),layout='constrained')
for ax,(length,d) in zip(axs,DATA.items()):
    ix=np.argsort(d['pin']);s=SAT[length]
    ax.plot(np.array(d['pin_dbm'])[ix],np.array(d['gain_db'])[ix],
            color=COLORS[length],marker=MARKERS[length],label='实测增益')
    ax.axhline(s['g0_db'],ls=':',color='#666666',label=f"小信号均值 {s['g0_db']:.2f} dB")
    ax.axhline(s['target_db'],ls='--',color='#B23A32',label=f"3 dB下降线 {s['target_db']:.2f} dB")
    if 'pin_uw' in s:
        ax.axvline(s['pin_dbm'],ls='--',color='#B23A32')
        ax.scatter([s['pin_dbm']],[s['target_db']],color='#B23A32',zorder=5)
        ax.text(.03,.10,f"交点输入≈{s['pin_uw']:.1f} μW；混合输出≈{s['out_uw']:.1f} μW",
                transform=ax.transAxes,fontsize=9)
    else:
        ax.text(.03,.10,'测量范围未达到3 dB压缩点',transform=ax.transAxes,fontsize=10)
    ax.set(title=f'{length} m 掺铒光纤',xlabel='输入功率 $P_{in}$ / dBm',ylabel='增益 G / dB')
    ax.legend(fontsize=8,loc='lower left',bbox_to_anchor=(.01,.21),framealpha=1);style(ax)
save(fig,'03_三分贝压缩点作图')

fig,axs=plt.subplots(3,1,figsize=(8,9.4),layout='constrained')
i=np.array(PUMP['current'])
for ax,values,ylabel,title in zip(axs,[PD['gain_db'],PD['nf_db'],PD['wp_db_per_ma']],
        ['增益 G / dB','噪声系数 NF / dB','泵浦指标 $W_p$ / (dB/mA)'],
        ['增益与泵浦电流关系','噪声系数与泵浦电流关系','讲义定义的泵浦指标与电流关系']):
    ax.plot(i,values,'o-',color='#73539D',ms=4)
    ax.set(xlabel='泵浦电流 $I_{980}$ / mA',ylabel=ylabel,title=title)
    style(ax)
axs[0].axhline(0,color='#666666',ls='--',lw=.9)
axs[0].axvline(ITH,color='#B23A32',ls=':',lw=1)
axs[0].text(.32,.12,f'增益跨零插值：约 {ITH:.1f} mA',transform=axs[0].transAxes,fontsize=10)
fig.suptitle('泵浦扫描：输入1.046 μW；1550 nm；100 GHz；纤长未记录',fontsize=12)
save(fig,'04_泵浦特性')

fig,axs=plt.subplots(2,1,figsize=(8.2,7.1),sharex=True,layout='constrained')
d=DATA[5]
ix=np.argsort(d['pin'])
for ax,values,label,title in zip(axs,[d['gain_db'],d['nf_db']],
        ['增益 G / dB','噪声系数 NF / dB'],['5 m：增益与输入功率','5 m：噪声系数与输入功率']):
    ax.plot(np.array(d['pin_dbm'])[ix],np.array(values)[ix],
            'o-',color=COLORS[5],ms=5)
    ax.set(ylabel=label,title=title)
    style(ax)
axs[0].axhline(SAT[5]['g0_db'],ls='--',color='#D87914',
               label=f"小信号均值 {SAT[5]['g0_db']:.2f} dB")
axs[0].axhline(SAT[5]['target_db'],ls=':',color='#B23A32',
               label=f"3 dB压缩目标 {SAT[5]['target_db']:.2f} dB")
s=SAT[5]
axs[0].axvline(s['pin_dbm'],ls=':',color='#B23A32')
axs[0].scatter([s['pin_dbm']],[s['target_db']],color='#B23A32',zorder=5)
axs[0].annotate(f"3 dB交点：输入约{s['pin_uw']:.0f} μW\n混合输出约{s['out_uw']:.0f} μW",
                xy=(s['pin_dbm'],s['target_db']),xytext=(-22,3.35),fontsize=10,
                arrowprops={'arrowstyle':'->','color':'#666666'})
axs[0].legend(loc='lower left',fontsize=9,framealpha=1)
axs[1].set_xlabel('输入功率 $P_{in}$ / dBm')
fig.suptitle('5 m 更新数据（1550 nm，100 GHz；已扣除ASE）',fontsize=13)
save(fig,'05_5m更新后独立曲线')

payload={'conditions':{'lambda_nm':1550,'bandwidth_ghz':100,
          'bandwidth_source':'用户确认按老师指定100 GHz计算',
          'power_unit':'μW','pump_scan_length':'原图未注明，不默认10m',
          'fixed_pump_for_length_scan':'原图未注明'},
         'hnu_b0_uw':Q_UW,'length_scan':DATA,'pump_scan':PD,
         'saturation':SAT,'transparency_current_gain_interpolation_ma':ITH,
         'transparency_current_power_interpolation_ma':ITH_POWER}
(ROOT/'计算数据.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding='utf-8')

def md_table(headers,rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+
                     ['| '+' | '.join(map(str,row))+' |' for row in rows])

def gain_rows(d):
    return [[a,f'{p:g}',f'{o:g}',f'{n:g}',f'{s:.3f}'.rstrip('0').rstrip('.'),f'{g:.2f}',f'{nf:.2f}']
            for a,p,o,n,s,g,nf in zip(d['attenuation_db'],d['pin'],d['out'],d['ase'],
                                    d['signal'],d['gain_db'],d['nf_db'])]

pump_rows=[[str(i),f'{o:g}',f'{a:g}',f'{s:.4g}',f'{g:.2f}',f'{n:.2f}',f'{w:.4f}']
           for i,o,a,s,g,n,w in zip(PUMP['current'],PD['out'],PD['ase'],PD['signal'],
                                  PD['gain_db'],PD['nf_db'],PD['wp_db_per_ma'])]
sat_rows=[]
for length,s in SAT.items():
    sat_rows.append([str(length),f"{s['g0_db']:.3f}",f"{s['target_db']:.3f}"]+
        ([f"{s['pin_uw']:.2f}",f"{s['out_uw']:.2f}",f"{s['signal_uw']:.2f}"]
         if 'pin_uw' in s else ['未达到','未达到','未达到']))

md=[r'''# 实验6 掺铒光纤放大器特性测量：数据补全与绘图

依据本实验目录中的大恒系统讲义公式（2）、（3）及“实验步骤”处理数据图。表1分为5 m、10 m、15 m，表2为泵浦扫描。表1采用2026-10-23三张最新记录：5 m为18:48、10 m为18:53、15 m为18:58，每组9点。5 m首行输出为1357 μW；10 m的10 dB输出为最新图中的633.2 μW。原图保留在 `../实验数据/`。

## 计算条件与公式

- 用户确认按老师指定的有效带宽 $B_0=100\,\mathrm{GHz}=10^{11}\,\mathrm{Hz}$ 计算 NF；信号波长按讲义取 $\lambda=1550\,\mathrm{nm}$。
- 四图的功率统一按 **μW** 读取；表2输出功率表头已由手写改为 μW，不能按原印刷的 mW 代入。
- 表2实测输入为 $P_{in}=1.046\,\mu\mathrm W$，计算使用这个实测值。
- 三组纤长扫描的固定泵浦电流、表2的纤长在原图中均未注明；长度比较限于这些记录的实际测量状态。

先扣除ASE，再计算线性增益和分贝增益：

$$P_s=P_{out}-P_{ASE},\qquad G_1=\frac{P_s}{P_{in}},\qquad G=10\log_{10}G_1.$$

$$NF=10\log_{10}\left(\frac{P_{ASE}}{h\nu G_1B_0}+\frac1{G_1}\right),\qquad \nu=\frac c\lambda.$$

取 $h=6.62607015\times10^{-34}\,\mathrm{J\,s}$、$c=299792458\,\mathrm{m/s}$，有
''',f'$$h\\nu B_0={Q_UW:.9f}\\,\\mu\\mathrm W.$$',r'''
因此，直接用表中 μW 数值时可以写成

$$NF=10\log_{10}\left[\frac{P_{ASE}/0.012815780+1}{G_1}\right].$$

讲义泵浦指标为 $W_p=G/I_{980}$，单位 dB/mA；它是分贝增益与电流的比值，不能解释成百分数形式的光功率转换效率。

增益与NF保留两位小数，泵浦指标保留四位小数。显示位数仅为便于填写，不代表相应测量精度。曲线按原始数据点连接。
''']
headers=['衰减/dB','输入/μW','混合输出/μW','ASE/μW','净输出/μW','G/dB','NF/dB']
for length,d in DATA.items():
    md.extend([f'## 表1：{length} m 掺铒光纤',md_table(headers,gain_rows(d)),
               f"原始图：`../实验数据/{d['source']}`。"])
md.extend(['## 表2：泵浦特性',
           '输入固定为1.046 μW；本表的纤长未在原图标明。',
           md_table(['电流/mA','混合输出/μW','ASE/μW','净输出/μW','G/dB','NF/dB','Wp/(dB/mA)'],pump_rows),
           '## 按讲义要求绘图',
           '横轴使用实测输入功率换算的 dBm：$P_{in}(\\mathrm{dBm})=10\\log_{10}[P_{in}(\\mu\\mathrm W)/1000]$。',
           '![增益与输入功率](绘图/01_增益与输入功率.png)',
           '![噪声系数与输入功率](绘图/02_噪声系数与输入功率.png)',
           '## 3 dB压缩点与饱和输出功率',
           '三种纤长统一取衰减30、35、40 dB的三个点计算小信号增益均值 $G_0$，输入约0.1～1 μW；15 m的这三个点比20、25 dB点更接近稳定平台。取三个分贝增益的算术平均，保留弱光点对ASE扣除误差的敏感性。',
           '以 $G_0-3$ 为目标，在相邻实测点间对 $G$–$P_{in}(\\mathrm{dBm})$ 作直线插值；不作区间外外推。交点处先由增益定义计算 $P_{s,sat}=P_{in,sat}10^{(G_0-3)/10}$，再加按相同插值比例估计的ASE得到混合输出。',
           md_table(['纤长/m','G0/dB','G0−3/dB','输入/μW','混合饱和输出/μW','净信号饱和输出/μW'],sat_rows),
           '各组交点使用相邻实测点插值，具体区间见计算数据.json。上述结果是1550 nm下、当前未记录泵浦电流工作点的图解估计，稀疏采样限制了精度。',
           '![3 dB压缩点](绘图/03_三分贝压缩点作图.png)',
           '## 泵浦关系曲线',
           '![泵浦特性](绘图/04_泵浦特性.png)',
           f'增益在82～102 mA间跨零。按图中的增益–电流折线插值得到透明电流约 **{ITH:.1f} mA**；若改用净信号功率–电流直线插值，得到约{ITH_POWER:.1f} mA。两种估计的差别来自采样较稀疏，需在82～102 mA间补点才能更准确定位。',
           '## 数据现象与使用说明',
           '1. '+SAT5_SUMMARY,
           '2. 在相近输入约1～10 μW时，10 m与15 m小信号增益高于5 m；三组固定泵浦电流未注明，暂不能把所有差别只归因于纤长。',
           '3. 三组40 dB衰减处的净输出分别为0.37、1.09、1.33 μW，均由较接近的混合输出和ASE相减得到，对读数波动和ASE估计误差较敏感。平台均值采用30、35、40 dB三个点，建议在这一平台重复测量以验证稳定性。',
           '4. 按指定100 GHz带宽与原始ASE记录计算，本组NF约为'+f"{min(min(d['nf_db']) for d in DATA.values()):.2f}～{max(max(d['nf_db']) for d in DATA.values()):.2f} dB（表1），表2约{min(PD['nf_db']):.2f}～{max(PD['nf_db']):.2f} dB。结果高于讲义中的一般参考范围，应核实ASE是否为同一100 GHz带宽内的功率、输出端是否实际经过同一滤波器、以及输入输出测量参考面。不能为符合参考范围修改原始功率。",
           '5. 大恒讲义通过断开输入测ASE；该值不一定等于信号接入时的ASE，尤其在饱和区。这里严格按讲义处理，所得增益、NF和3 dB输出均包含这一测量近似的影响。',
           '6. 表2仅有一条纤长未注明的泵浦扫描，因此只能绘制这一条泵浦曲线；不同纤长的泵浦特性比较需要各自的扫描记录。',
           '## 计算示例',
           f"10 m、衰减0 dB：$P_s=1631-37.34=1593.66\\,\\mu\\mathrm W$，$G_1=1593.66/1000=1.59366$，$G={DATA[10]['gain_db'][0]:.2f}\\,\\mathrm{{dB}}$，$NF={DATA[10]['nf_db'][0]:.2f}\\,\\mathrm{{dB}}$。",
           f"表2、62 mA：$P_s=1.122-1.068=0.054\\,\\mu\\mathrm W$，$G=10\\log_{{10}}(0.054/1.046)={PD['gain_db'][0]:.2f}\\,\\mathrm{{dB}}$，$NF={PD['nf_db'][0]:.2f}\\,\\mathrm{{dB}}$，$W_p={PD['wp_db_per_ma'][0]:.4f}\\,\\mathrm{{dB/mA}}$。",
           '可复算源文件：[数据计算与绘图.py](数据计算与绘图.py)；完整计算数值：[计算数据.json](计算数据.json)。'])
(ROOT/'实验6_数据补全与绘图.md').write_text('\n\n'.join(md)+'\n',encoding='utf-8')

md5=['# 5 m掺铒光纤：更新数据与单独曲线',
     '采用2026-10-23 18:48的5 m截图，共9点。首行输出按图中1357 μW、40 dB行输出按13.06 μW计算；替换此前口述的1377 μW、13.08 μW。本图无表头补测行，先前21.04 μW噪声对应的补测点不并入本组。功率均为μW，波长1550 nm，带宽100 GHz。',
     r'$P_s=P_{out}-P_{ASE}$，$G=10\log_{10}(P_s/P_{in})$，$NF=10\log_{10}[(P_{ASE}/0.012815780+1)/(P_s/P_{in})]$。',
     md_table(headers,gain_rows(DATA[5])),
     '![5 m独立曲线](绘图/05_5m更新后独立曲线.png)',
     SAT5_SUMMARY,
     '最弱输入时，净输出为13.06−12.69=0.37 μW，对功率相减误差较敏感。',
     '原始记录：![更新记录](../实验数据/5m_1848记录_20261023.jpg)']
(ROOT/'5m_更新数据与独立曲线.md').write_text('\n\n'.join(md5)+'\n',encoding='utf-8')

def tex_table(headers, rows):
    return '\n'.join([r'\begin{center}\small\renewcommand{\arraystretch}{1.07}',
        r'\begin{adjustbox}{max width=\textwidth}\begin{tabular}{'+'c'*len(headers)+'}',
        r'\toprule',' & '.join(headers)+r'\\\midrule']+
        [' & '.join(map(str,row))+r'\\' for row in rows]+
        [r'\bottomrule\end{tabular}\end{adjustbox}\end{center}'])

tex=[r'''\documentclass[UTF8,a4paper,11pt,fontset=windows]{ctexart}
\usepackage[left=18mm,right=18mm,top=18mm,bottom=18mm]{geometry}
\usepackage{amsmath,booktabs,adjustbox,graphicx,setspace,fancyhdr,makecell}
\usepackage{fontspec}
\setmainfont{Times New Roman}
\setstretch{1.35}
\setlength{\parindent}{2em}
\setlength{\parskip}{4pt}
\pagestyle{fancy}\fancyhf{}\setlength{\headheight}{15pt}
\fancyhead[L]{\small 实验6\quad 掺铒光纤放大器特性测量}
\fancyhead[R]{\small 大恒系统}
\fancyfoot[C]{\thepage}
\begin{document}
\begin{center}{\LARGE\bfseries 数据补全与绘图}\par\vspace{3mm}
5 m、10 m、15 m增益与噪声特性；泵浦扫描\end{center}
\section*{计算条件与公式}
依据大恒讲义公式（2）、（3）及实验步骤处理数据图。表1采用2026-10-23三张最新记录：5 m为18:48、10 m为18:53、15 m为18:58，每组9点。各表功率均为\textbf{μW}。表2实测输入为\textbf{1.046 μW}。

按用户确认的老师指定值，取 $B_0=100\,\mathrm{GHz}$，信号波长取讲义中的1550 nm。三组增益扫描的固定泵浦电流、表2纤长均未在原图注明。
\begin{align*}
P_s&=P_{out}-P_{ASE}, &G_1&=P_s/P_{in},\\
G&=10\log_{10}G_1, &W_p&=G/I_{980},\\
NF&=10\log_{10}\left[\frac{P_{ASE}}{h\nu G_1B_0}+\frac1{G_1}\right],
&\nu&=c/\lambda.
\end{align*}
取 $h=6.62607015\times10^{-34}\,\mathrm{J\,s}$、$c=299792458\,\mathrm{m/s}$，则
''',f'$$h\\nu B_0={Q_UW:.9f}\\,\\mu\\mathrm W.$$' ,r'''
用μW数值计算时，将ASE除以上式给出的等效功率。$W_p$单位为dB/mA，是讲义定义的电流指标。表中增益和NF保留两位小数，$W_p$保留四位小数；显示位数不代表测量精度。
\section*{主要结果}
小信号平台统一取30、35、40 dB衰减的三个点，输入约0.1～1 μW；15 m的这些点比20、25 dB点更接近稳定平台。交点采用增益对输入功率dBm的分段直线插值。以下饱和输出同时给出混合输出和扣ASE后的净信号输出。
''',tex_table([r'纤长/m',r'$G_0$/dB',r'目标/dB',r'输入/μW',r'混合输出/μW',r'净输出/μW'],sat_rows),
    r'三组交点均由相邻实测点插值得到，数值为图解估计。',
    f'泵浦曲线增益跨零插值得到透明电流约{ITH:.1f} mA，位于82～102 mA间；原图未注明这一条扫描的纤长。',
    r'\newpage\section*{表1：三种纤长的数据补全}']
theads=[r'衰减/dB',r'$P_{in}$/μW',r'$P_{out}$/μW',r'$P_{ASE}$/μW',r'$P_s$/μW',r'$G$/dB',r'$NF$/dB']
for length,d in DATA.items():
    if length==15:
        tex.append(r'\newpage\section*{表1（续）：15 m数据}')
    tex.extend([f'\\subsection*{{{length} m掺铒光纤}}',tex_table(theads,gain_rows(d))])
tex.extend([r'\small 注：输入、混合输出与ASE为原图读数；净输出、G、NF为计算值。\normalsize',
    r'\newpage\section*{表2：泵浦扫描的数据补全}',
    r'输入固定为 $P_{in}=1.046\,\mu\mathrm W$。纤长未记录。',
    tex_table([r'$I$/mA',r'$P_{out}$/μW',r'$P_{ASE}$/μW',r'$P_s$/μW',r'$G$/dB',r'$NF$/dB',r'\makecell{$W_p$\\dB/mA}'],pump_rows),
    r'\subsection*{计算示例}',
    f"10 m、0 dB衰减：$P_s=1631-37.34=1593.66\\,\\mu\\mathrm W$，$G_1=1.59366$，$G={DATA[10]['gain_db'][0]:.2f}$ dB，$NF={DATA[10]['nf_db'][0]:.2f}$ dB。",
    f"62 mA时：$P_s=1.122-1.068=0.054\\,\\mu\\mathrm W$，$G=10\\log_{{10}}(0.054/1.046)={PD['gain_db'][0]:.2f}$ dB，$NF={PD['nf_db'][0]:.2f}$ dB，$W_p={PD['wp_db_per_ma'][0]:.4f}$ dB/mA。",
    r'\newpage\section*{增益与输入功率曲线}',
    r'\begin{center}\includegraphics[width=\textwidth]{绘图/01_增益与输入功率.png}\end{center}',
    r'横轴为实测输入功率换算的dBm：$P_{in}(\mathrm{dBm})=10\log_{10}[P_{in}(\mu\mathrm W)/1000]$。折线仅连接实测点。',
    f"更新后5 m增益约为{min(DATA[5]['gain_db']):.2f}～{max(DATA[5]['gain_db']):.2f} dB，小信号平台约{SAT[5]['g0_db']:.2f} dB。三种纤长在约1～10 μW输入区接近平台，强输入时增益下降。因固定泵浦电流未记录，长度比较限于实际测量状态。",
    r'三组最弱输入点的净输出分别为0.37、1.09、1.33 μW。功率相减放大了读数波动及ASE估计误差；平台均值采用30、35、40 dB点，建议重复测量以验证稳定性。',
    r'\newpage\section*{噪声系数与输入功率曲线}',
    r'\begin{center}\includegraphics[width=\textwidth]{绘图/02_噪声系数与输入功率.png}\end{center}',
    f"按1550 nm、100 GHz及原始读数计算，表1的NF约为{min(min(d['nf_db']) for d in DATA.values()):.2f}～{max(max(d['nf_db']) for d in DATA.values()):.2f} dB，表2约为{min(PD['nf_db']):.2f}～{max(PD['nf_db']):.2f} dB。",
    r'这些结果高于讲义所述的一般参考范围，应核对ASE是否为同一100 GHz带宽内的功率、测量是否经过相同滤波器，以及输入输出的参考面。此处保留原始数据的计算值。',
    r'大恒方法断开输入测ASE，该值不一定等于接入信号时的ASE；饱和区信号消耗反转粒子后，实际ASE可能变化。直接扣除无信号ASE可能低估净信号与增益，并影响NF。',
    r'\newpage\section*{3 dB压缩点与工作区判定}',
    r'\begin{center}\includegraphics[width=.95\textwidth,height=.73\textheight,keepaspectratio]{绘图/03_三分贝压缩点作图.png}\end{center}',
    r'平台附近可视为小信号区；随输入增大、增益明显下降后进入压缩区。竖线标出3 dB下降的约定界限，三种纤长均覆盖该界限。',
    r'交点处净输出按 $P_{s,sat}=P_{in,sat}10^{(G_0-3)/10}$ 计算，再加同插值比例估计的ASE得到混合输出；不把两个不同插值模型混用。',
    r'\newpage\section*{泵浦特性曲线}',
    r'\begin{center}\includegraphics[width=.95\textwidth,height=.73\textheight,keepaspectratio]{绘图/04_泵浦特性.png}\end{center}',
    f'增益对电流折线跨零插值得到{ITH:.1f} mA；净功率对电流线性插值则约为{ITH_POWER:.1f} mA。差别说明82～102 mA间需要补点，当前只能作粗略估计。',
    r'只记录了一条纤长未注明的泵浦扫描，无法据此比较不同纤长的泵浦曲线。',
    r'\end{document}'])
(ROOT/'实验6_数据补全与绘图.tex').write_text('\n\n'.join(tex),encoding='utf-8')
print(json.dumps({'q_uw':Q_UW,'saturation':SAT,'ith_ma':ITH,
                  'nf_length_range':[min(min(d['nf_db']) for d in DATA.values()),max(max(d['nf_db']) for d in DATA.values())],
                  'nf_pump_range':[min(PD['nf_db']),max(PD['nf_db'])]},ensure_ascii=False,indent=2))
