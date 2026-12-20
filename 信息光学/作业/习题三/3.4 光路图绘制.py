"""3.4单透镜光路示意：纵向为米、横向为毫米，尺寸各按坐标标出。"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','SimHei'],
                     'axes.unicode_minus':False,'font.size':11})
fig, ax = plt.subplots(figsize=(11,5.5), constrained_layout=True)
f, d, half_slit, theta = .8, .2, .04, .00625
for sign, color in [(1,'#2166ac'),(-1,'#ce6b22')]:
    for x0 in [-half_slit, half_slit]:
        at_lens = x0 + sign*d*theta*1000
        at_screen = sign*f*theta*1000
        ax.plot([0,d,1],[x0,at_lens,at_screen],color=color,alpha=.8,lw=1.3)
ax.axhline(0,color='gray',ls='--',lw=1)
ax.plot([0,0],[-5.7,-half_slit],color='black',lw=3)
ax.plot([0,0],[half_slit,5.7],color='black',lw=3)
ax.plot([d,d],[-1.29,1.29],color='#30543b',lw=5)
ax.plot([1,1],[-5.8,5.8],color='black',lw=2)
ax.scatter([1,1],[-5,5],color='black',s=18,zorder=5)
ax.text(.02,5.7,'狭缝：a=0.08 mm',ha='left')
ax.text(d+.025,1.9,'正透镜\nf=0.80 m\nΦ≥2.58 mm',color='#30543b')
ax.text(.70,5.55,'后焦面观察屏',ha='left')
ax.text(.65,5.95,'上侧第一暗纹 x=+5 mm',fontsize=10,color='#2166ac')
ax.text(.65,-5.80,'下侧第一暗纹 x=−5 mm',fontsize=10,color='#ce6b22')
ax.annotate('',xy=(0,-6.5),xytext=(d,-6.5),arrowprops={'arrowstyle':'<->'})
ax.text(d/2,-6.2,'0.20 m',ha='center')
ax.annotate('',xy=(d,-6.5),xytext=(1,-6.5),arrowprops={'arrowstyle':'<->'})
ax.text((d+1)/2,-6.2,'f=0.80 m',ha='center')
ax.set(xlim=(-.05,1.08),ylim=(-7,7),xlabel='距狭缝的轴向距离 / m',ylabel='横向位置 / mm')
ax.set_xticks([0,.2,1]);ax.set_yticks([-5,0,5]);ax.grid(alpha=.15)
ax.set_title('习题3.4：单色平行光 → 狭缝 → 正透镜 → 后焦面\n彩色线示意中央主瓣边界方向的收光范围；两个坐标轴采用不同单位',fontsize=13)
out=Path(__file__).parent
fig.savefig(out/'3.4 光路示意图.png',dpi=190)
fig.savefig(out/'3.4 光路示意图.svg')
print('3.4光路图已生成。')
