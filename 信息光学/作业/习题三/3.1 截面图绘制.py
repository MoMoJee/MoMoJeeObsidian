"""由3.1笔记中的孔径傅里叶变换绘制归一化截面；示意参数见图内。"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei', 'SimHei'],
                     'axes.unicode_minus': False, 'font.size': 10,
                     'axes.spines.top': False, 'axes.spines.right': False})
fig, axs = plt.subplots(3, 2, figsize=(12, 11), constrained_layout=True)
blue, orange = '#2166ac', '#ce6b22'

# 直接对单位圆孔的弦长积分；不依赖额外的特殊函数包。
q = np.linspace(-3, 3, 2401)
nodes, weights = np.polynomial.legendre.leggauss(400)
circle = (np.cos(2*np.pi*q[:, None]*nodes) @ (2*np.sqrt(1-nodes**2)*weights))/np.pi
assert abs(circle[len(q)//2]-1) < 2e-8
axs[0, 0].plot(q, circle**2, color=blue)
axs[0, 0].set(title='（1）圆孔：中央爱里斑与弱旁瓣', xlabel=r'$x/(\lambda z)$（孔半径取1个长度单位）')
axs[0, 0].axvline(.609835, color='gray', ls=':', lw=1)
axs[0, 0].axvline(-.609835, color='gray', ls=':', lw=1)

q = np.linspace(-4, 4, 4001)
axs[0, 1].plot(q, np.sinc(q)**2, color=blue)
axs[0, 1].set(title='（2）单缝：两个第一暗纹之间为中央主瓣', xlabel=r'$ax/(\lambda z)$')

q = np.linspace(-4, 4, 4001)
axs[1, 0].plot(q, np.sinc(q)**2, label='沿 x 轴（y=0）', color=blue)
axs[1, 0].plot(q, np.sinc(.5*q)**2, label='沿 y 轴（x=0），示例 b=a/2', color=orange, ls='--')
axs[1, 0].set(title='（3）矩孔：孔较窄的方向，衍射较宽', xlabel=r'$ax/(\lambda z)$ 或 $ay/(\lambda z)$')
axs[1, 0].legend(fontsize=9)

q = np.linspace(-4.25, 4.25, 17001)
orders = np.arange(-7, 8)
amplitude = np.sinc(q/2)*np.exp(-2j*np.pi*q[:, None]*orders).mean(axis=1)
axs[1, 1].plot(q, abs(amplitude)**2, color=blue, lw=1)
axs[1, 1].set(title='（4）矩形光栅：示例 a=d/2，L=15d', xlabel=r'$dx/(\lambda z)$')
axs[1, 1].text(.03, .78, '零级与奇数级存在；\n非零偶数级中心缺级', transform=axs[1, 1].transAxes, fontsize=9)

q = np.linspace(-2, 2, 10001)
N, m = 20, .5
# 采用题目字面约定 t=1/2+m*cos，m为余弦项的系数。
amplitude = .5*np.sinc(N*q)+m/2*(np.sinc(N*(q-1))+np.sinc(N*(q+1)))
axs[2, 0].plot(q, abs(amplitude/.5)**2, color=blue, lw=1)
axs[2, 0].set(title='（5）余弦振幅光栅：L=20d，余弦系数 m=1/2', xlabel=r'$dx/(\lambda z)$')
axs[2, 0].text(.03, .80, '三级中心近似峰值比\n1 : 1/4 : 1/4', transform=axs[2, 0].transAxes, fontsize=9)

q = np.linspace(-3, 3, 6001)
envelope = np.sinc(q)**2
axs[2, 1].plot(q, envelope*np.cos(3*np.pi*q)**2, color=blue, lw=1)
axs[2, 1].plot(q, envelope, color=orange, ls='--', lw=1, label='单缝包络')
axs[2, 1].set(title='（6）双缝：示例 d=3a，第±3级缺级', xlabel=r'$ax/(\lambda z)$')
axs[2, 1].legend(fontsize=9)

for ax in axs.flat:
    ax.set_ylim(-.025, 1.08)
    ax.set_ylabel(r'$I/I(0)$')
    ax.grid(alpha=.2)
fig.suptitle('习题3.1：夫琅禾费衍射的归一化光强截面\n图中比例用于示意；一般参数的解析式见对应笔记', fontsize=15)
out = Path(__file__).parent
fig.savefig(out/'3.1 光强截面图.png', dpi=190)
fig.savefig(out/'3.1 光强截面图.svg')
print('已生成3.1的六幅截面图（PNG及SVG）。')
