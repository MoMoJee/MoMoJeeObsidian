"""第9题：依计算结果绘制原腔与等效共焦腔的相对位置。"""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei'],
                     'axes.unicode_minus':False,'font.size':10})
lam=.5145e-6
z1,z2=-6/7,1/7
f=math.sqrt(27/49)
w0=math.sqrt(lam*f/math.pi)
z=np.linspace(-1.0,.95,900)
w=w0*np.sqrt(1+(z/f)**2)*1000
fig,axs=plt.subplots(2,1,figsize=(12,8),constrained_layout=True,
                     gridspec_kw={'height_ratios':[2.5,1]},sharex=True)
ax=axs[0]
ax.plot(z,w,color='#2166ac',lw=1.8)
ax.plot(z,-w,color='#2166ac',lw=1.8)
ax.axhline(0,color='gray',lw=.8,ls='--')
def concave_mirror(vertex, side, height, bend, color, style):
    # 左镜朝右开口，右镜朝左开口；曲率示意放大，顶点坐标保持准确。
    y=np.linspace(-height,height,150)
    x=vertex+side*bend*(y/height)**2
    ax.plot(x,y,color=color,lw=2.4,ls=style)
concave_mirror(z1,+1,.72,.060,'#202020','-')
concave_mirror(z2,-1,.72,.023,'#202020','-')
concave_mirror(-f,+1,.64,.060,'#b23a48','--')
concave_mirror(f,-1,.64,.060,'#b23a48','--')
ax.plot([0,0],[-w0*1000,w0*1000],color='#2d7a4c',lw=2)
ax.text(z1-.015,.79,'实际左凹镜 M1\nz1=−0.8571 m\nR1=+1.5 m',ha='right')
ax.text(z2+.02,.79,'实际右凹镜 M2\nz2=+0.1429 m\nR2=+4 m',ha='left')
ax.text(-f+.02,-.79,'等效左凹镜 C\nz=−0.7423 m\nR=+1.4846 m',ha='left',va='top',color='#b23a48')
ax.text(f,-.79,'等效右凹镜 D\nz=+0.7423 m\nR=+1.4846 m',ha='center',va='top',color='#b23a48')
ax.plot(0,0,'o',color='#2d7a4c',ms=5)
ax.text(-.025,.06,'O：共同束腰\nz=0\nw0=0.3487 mm',ha='right',color='#2d7a4c')
ax.set(xlim=(-1.25,1.02),ylim=(-1.26,1.26),ylabel='横向位置 / mm')
ax.grid(alpha=.15)
ax.set_title('黑色实线：实际凹镜　红色虚线：等效凹镜　蓝线：高斯光束的有效边界')
ax.text(.99,.02,'镜面弯曲程度为示意放大',transform=ax.transAxes,ha='right',color='#555555',fontsize=9)
ax=axs[1]
positions=[z1,-f,0,z2,f]
labels=['M1\n−0.8571','C\n−0.7423','O\n0','M2\n+0.1429','D\n+0.7423']
ax.axhline(0,color='gray',lw=1)
for pos,label,col in zip(positions,labels,['#202020','#b23a48','#2d7a4c','#202020','#b23a48']):
    ax.plot(pos,0,'o',color=col)
    above=label.startswith('M')
    ax.text(pos,.07 if above else -.07,label,ha='center',
            va='bottom' if above else 'top',color=col)
ax.annotate('',xy=(z1,.43),xytext=(z2,.43),arrowprops={'arrowstyle':'<->','color':'#202020'})
ax.text((z1+z2)/2,.48,'实际腔长 L=1.0000 m',ha='center')
ax.annotate('',xy=(-f,-.43),xytext=(f,-.43),arrowprops={'arrowstyle':'<->','color':'#b23a48'})
ax.text(0,-.48,'等效共焦腔长 L′=1.4846 m',ha='center',va='top',color='#b23a48')
ax.set(ylim=(-.75,.75),xlabel='轴向坐标 z / m（上下两图均以共同束腰 O 为原点，向右为正）')
ax.set_yticks([])
for side in ['top','left','right']:ax.spines[side].set_visible(False)
fig.suptitle('习题3.9：按讲义取共同束腰为原点；四面镜均为朝腔内的凹镜',fontsize=14)
out=Path(__file__).parent
fig.savefig(out/'习题 3.9 等效共焦腔位置图.png',dpi=180)
fig.savefig(out/'习题 3.9 等效共焦腔位置图.svg')
print('第9题位置图已生成。')
