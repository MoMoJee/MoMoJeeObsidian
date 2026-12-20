from pathlib import Path
import json, csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
R=Path(r'D:/PROJECTS/MoMoJeeObsidian/MoMoJeeOsidian/光谱实训/实验报告')
I=np.array([0,2,4,6,8,10,12,14,16,18,20,30,40,50,60,80,100,120,140,160,180,200,220,240,300,360,420,480],float)
U=np.array([0,3.71,3.80,3.84,3.88,3.91,3.93,3.95,3.97,3.98,3.99,4.05,4.09,4.13,4.16,4.20,4.25,4.28,4.32,4.35,4.37,4.39,4.39,4.42,4.50,4.56,4.63,4.69])
E=np.array([.6,.7,.9,1.2,1.5,2.0,2.5,2.9,3.4,3.9,4.4,7.8,11.1,14.7,18.3,25.7,33.3,40.9,48.8,56.7,64.3,72.1,79.8,87.4,110.4,132.6,154.5,174.8])*100
T30=np.array([.3,1.0,1.5,2.2,2.9,3.5,4.2,4.6,5.2,6.0,6.4,9.2,11.7,14.2,16.5,21.0,25.3,28.9,32.7,36.3,39.3,42.4,45.4,48.3,56.4,63.6,70.2,76.2])*100
T35=np.array([.3,1.0,1.6,2.3,2.9,3.5,4.2,4.7,5.4,5.9,6.5,9.1,11.8,14.3,16.6,21.1,25.1,29.0,32.5,36.0,39.1,42.3,45.3,48.1,56.1,63.2,69.9,76.0])*100
T40=np.array([.3,1.1,1.6,2.3,2.9,3.6,4.2,4.7,5.4,5.9,6.5,9.3,11.9,14.4,16.7,21.2,25.2,29.1,32.6,36.0,39.3,42.4,45.3,48.2,56.2,63.5,69.8,75.9])*100
wl=np.arange(400,801,50)
rnames=['红色有机玻璃','绿色有机玻璃','蓝色有机玻璃','红色色块','蓝色色块','绿色色块']
refl=np.array([[37.12,34.04,34.36,35.03,35.88,36.80,37.39,37.21,37.90],[36.54,34.69,35.68,36.95,35.72,35.84,36.13,38.69,39.57],[38.07,39.40,34.42,34.30,34.58,34.61,35.28,36.36,37.87],[37.95,35.29,34.98,35.71,59.78,78.47,82.06,85.57,91.07],[45.49,52.63,45.38,37.78,36.91,35.62,36.11,38.73,77.83],[40.07,36.04,41.44,43.96,37.51,37.52,37.54,45.95,80.03]])
tnames=['红色片','绿色片','蓝色片','样品4（30%标识）','样品5（50%标识）','样品6（79%标识）','滤光片']
trans=np.array([[5.02,1.57,.36,1.01,56.24,83.00,84.82,84.81,85.17],[2.53,.91,38.67,37.22,6.02,4.26,4.76,38.74,70.58],[37.66,65.82,38.33,2.84,.23,.31,32.78,69.24,79.82],[72.46,74.87,75.91,77.36,77.88,77.97,78.81,79.77,80.66],[49.73,50.02,50.26,50.34,50.38,50.23,50.73,51.06,51.22],[35.38,34.66,34.10,33.98,33.51,33.47,33.67,33.56,33.96],[1.48,2.06,27.83,40.17,10.33,2.26,1.31,1.36,2.18]])
chrom=np.array([[.287,.312,.400],[.666,.324,.010],[.136,.057,.807],[.191,.705,.104]])
peaks=np.array([[624.91,613.80,630.32,16.52],[520.22,507.28,543.26,35.98],[464.37,455.88,471.71,15.83]])
rgb=np.array([11.9,26.36,18.00])
def csvwrite(name,head,rows):
    with (R/'data'/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(head); w.writerows(rows)
csvwrite('LED电学与照度.csv',['I_mA','U_V','E_lx'],zip(I,U,E))
csvwrite('温控LED.csv',['I_mA','E30_lx','E35_lx','E40_lx'],zip(I,T30,T35,T40))
csvwrite('反射率.csv',['wavelength_nm']+rnames,zip(wl,*refl))
csvwrite('透过率.csv',['wavelength_nm']+tnames,zip(wl,*trans))
csvwrite('LED色度.csv',['LED','CIE_X','CIE_Y','CIE_Z'],zip(['白光','红光','蓝光','绿光'],*chrom.T))
csvwrite('LED谱宽.csv',['LED','peak_nm','lambda_L_nm','lambda_R_nm','FWHM_nm'],zip(['红光','绿光','蓝光'],*peaks.T))
# All data used below are independently transcribed measurement values.
sel=I>=60
coef=np.polyfit(I[sel],E[sel],1); pred=np.polyval(coef,I[sel]); rsq=1-np.sum((E[sel]-pred)**2)/np.sum((E[sel]-E[sel].mean())**2)
stats={'electrical_fit_slope_lx_per_mA':coef[0],'electrical_fit_intercept_lx':coef[1],'electrical_fit_R2':rsq,
'electrical_input_power_W_480mA':float(U[-1]*I[-1]/1000),'dynamic_resistance_2_20_ohm':float((U[10]-U[1])/.018),'dynamic_resistance_240_480_ohm':float((U[-1]-U[23])/.24),
'background_corrected_slope_20_100':float((E[16]-E[10])/80),'slope_240_480':float((E[-1]-E[23])/240),
'T_at_480_lx':[float(T30[-1]),float(T35[-1]),float(T40[-1])],'temp_relative_change_percent_480':float((T40[-1]-T30[-1])/T30[-1]*100),'temp_relative_coeff_percent_per_K_480':float((T40[-1]-T30[-1])/T30[-1]/10*100),
'T_slope_20_100_lx_mA':float((T30[16]-T30[10])/80),'T_slope_240_480_lx_mA':float((T30[-1]-T30[23])/240),
'reflection_mean_percent':refl.mean(axis=1).tolist(),'reflection_spread_pp':np.ptp(refl,axis=1).tolist(),
'attenuator_mean_percent':trans[3:6].mean(axis=1).tolist(),'attenuator_spread_pp':np.ptp(trans[3:6],axis=1).tolist(),'attenuator_OD_at_mean':(-np.log10(trans[3:6].mean(axis=1)/100)).tolist(),
'RGB_FWHM_change_percent':((rgb-peaks[:,3])/peaks[:,3]*100).tolist(),'chrom_sums':chrom.sum(axis=1).tolist()}
(R/'data/计算结果.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),encoding='utf-8')
(R/'data/实测数据.json').write_text(json.dumps({'I_mA':I.tolist(),'U_V':U.tolist(),'E_lx':E.tolist(),'T30_lx':T30.tolist(),'T35_lx':T35.tolist(),'T40_lx':T40.tolist(),'wavelength_nm':wl.tolist(),'reflection_names':rnames,'reflection_percent':refl.tolist(),'transmission_names':tnames,'transmission_percent':trans.tolist(),'chrom':chrom.tolist(),'peaks_nm':peaks.tolist(),'RGB_FWHM_nm':rgb.tolist()},ensure_ascii=False,indent=2),encoding='utf-8')
# Publication plots preserve points; lines connect measurements.
fontpath=Path('C:/Windows/Fonts/msyh.ttc')
font_manager.fontManager.addfont(str(fontpath)); plt.rcParams.update({'font.family':font_manager.FontProperties(fname=str(fontpath)).get_name(),'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.unicode_minus':False,'savefig.dpi':180,'figure.dpi':120,'pdf.fonttype':42})
colors=['#b9353d','#25855b','#285ea8','#78549b']
def save(fig,name):
    fig.savefig(R/'figures'/f'{name}.pdf',bbox_inches='tight'); fig.savefig(R/'figures'/f'{name}.png',bbox_inches='tight'); plt.close(fig)
fig,ax=plt.subplots(1,2,figsize=(10.5,3.55),layout='constrained')
ax[0].plot(I[1:],U[1:],'o-',ms=3,lw=1.3,color='#285ea8'); ax[0].set(xlabel='电流 I / mA',ylabel='正向电压 U / V')
ax[1].plot(I,E,'o-',ms=3,lw=1.3,color='#b9353d'); ax[1].set(xlabel='电流 I / mA',ylabel=r'照度 $E_v$ / lx')
for a in ax:a.grid(alpha=.17)
save(fig,'06_LED电学照度')
fig,ax=plt.subplots(1,2,figsize=(10.5,3.65),layout='constrained')
for y,c,label,m in zip([T30,T35,T40],colors,['30 ℃','35 ℃','40 ℃'],['o','s','^']):
    ax[0].plot(I,y,marker=m,color=c,ms=3,lw=1,label=label); ax[1].plot(I[-6:],y[-6:],marker=m,color=c,ms=4,lw=1,label=label)
ax[0].set(xlabel='电流 I / mA',ylabel=r'照度 $E_v$ / lx',title='温度对照')
ax[1].set(xlabel='电流 I / mA',ylabel=r'照度 $E_v$ / lx',title='高电流段细节')
for a in ax:a.grid(alpha=.17);a.legend(frameon=False)
save(fig,'07_温控LED')
fig,ax=plt.subplots(1,2,figsize=(10.5,3.8),layout='constrained')
for j in range(3):
    ax[0].plot(wl,refl[j],marker='o',ms=4,lw=1.2,color=colors[j],label=rnames[j]); ax[1].plot(wl,refl[j+3],marker='o',ms=4,lw=1.2,color=[colors[0],colors[2],colors[1]][j],label=rnames[j+3])
for a in ax:a.set(xlabel='波长 λ / nm',ylabel='反射率 R / %');a.grid(alpha=.17);a.legend(frameon=False,fontsize=8)
ax[0].set_ylim(30,45);ax[1].set_ylim(30,100)
save(fig,'08_反射特性')
fig,ax=plt.subplots(1,2,figsize=(10.5,3.8),layout='constrained')
for j in range(3): ax[0].plot(wl,trans[j],marker='o',ms=4,lw=1.2,color=colors[j],label=tnames[j])
ax[1].plot(wl,trans[-1],marker='o',ms=4,lw=1.2,color='#78549b',label='滤光片')
for a in ax:a.set(xlabel='波长 λ / nm',ylabel='透过率 T / %');a.grid(alpha=.17);a.legend(frameon=False)
save(fig,'09_选择透射')
fig,ax=plt.subplots(figsize=(8.4,3.3),layout='constrained')
for j,c in zip(range(3,6),['#d77b28','#397ca5','#78549b']):ax.plot(wl,trans[j],marker='o',ms=4,lw=1.2,color=c,label=tnames[j])
ax.set(xlabel='波长 λ / nm',ylabel='透过率 T / %',ylim=(20,90));ax.grid(alpha=.17);ax.legend(frameon=False,ncols=3,fontsize=8)
save(fig,'10_衰减片')
print(json.dumps(stats,ensure_ascii=False,indent=2))
