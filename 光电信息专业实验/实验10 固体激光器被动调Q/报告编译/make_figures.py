import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams['font.sans-serif']=['SimHei','Microsoft YaHei']
plt.rcParams['axes.unicode_minus']=False
out='报告编译'
I=np.arange(0.2,2.21,0.2)
pump=np.array([0,22,134,248,368,476,592,712,829,947,1066])
laser=np.array([0,1,23,74,123,176,237,290,349,402,458])
fig,ax=plt.subplots(figsize=(7.2,4.5),dpi=220)
ax.plot(I,pump,'o-',lw=1.7,ms=4,label='泵浦光功率')
ax.plot(I,laser,'s-',lw=1.7,ms=4,label='普通激光功率')
a,b=np.polyfit(I[2:],laser[2:],1)
x=np.linspace(.370,2.2,200)
ax.plot(x,580*x-214.6,'--',lw=1.2,label=r'泵浦光线性拟合，$I_{\mathrm{th}}=0.370$ A')
x=np.linspace(-b/a,2.2,200)
ax.plot(x,a*x+b,'-.',lw=1.2,label=r'普通激光线性拟合，$I_{\mathrm{th}}=0.536$ A')
ax.set(xlabel='LD 电流 I / A',ylabel='输出功率 P / mW',title='连续激光器的 I-P 输出特性')
ax.set_xlim(.15,2.25); ax.set_ylim(-80,1150); ax.grid(alpha=.25); ax.legend(fontsize=8,frameon=False,ncol=2)
fig.tight_layout();fig.savefig(out+'/ip_curve.png',bbox_inches='tight');fig.savefig(out+'/ip_curve.pdf',bbox_inches='tight');plt.close(fig)
current=np.array([1.7,1.9,2.1]); avg=np.array([59,81,105]); width=np.array([112,112,111]); freq=np.array([3.513,4.655,5.682]); ep=avg/freq; peak=ep*1000/width
fig,axs=plt.subplots(1,3,figsize=(8.5,3.1),dpi=220)
for ax,y,lab in zip(axs,[avg,freq,peak],['平均功率 / mW','重复频率 / kHz','估算峰值功率 / W']):
 ax.plot(current,y,'o-',color='#1677b3',lw=1.8,ms=5); ax.set_xlabel('LD 电流 / A'); ax.set_ylabel(lab); ax.grid(alpha=.25)
fig.suptitle('被动调 Q 输出参数随泵浦电流的变化',y=1.03)
fig.tight_layout();fig.savefig(out+'/q_curve.png',bbox_inches='tight');fig.savefig(out+'/q_curve.pdf',bbox_inches='tight');plt.close(fig)
