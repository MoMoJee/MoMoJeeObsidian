"""3.3：按原题 A=4B、d=6B 绘制两个坐标轴的归一化截面。"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.sans-serif': ['Microsoft YaHei', 'SimHei'],
                     'axes.unicode_minus': False, 'font.size': 11,
                     'axes.spines.top': False, 'axes.spines.right': False})
q = np.linspace(-2.2, 2.2, 8801)
fig, axes = plt.subplots(2, 1, figsize=(10, 7.5), constrained_layout=True)
axes[0].plot(q, np.sinc(4*q)**2, color='#2166ac', lw=1.7)
axes[0].set(title='沿 x 轴：单个矩孔的 sinc² 截面', xlabel=r'$Bx/(\lambda z)$')
axes[0].axvline(-.25, color='gray', ls=':', lw=1)
axes[0].axvline(.25, color='gray', ls=':', lw=1)
axes[0].text(.02, .80, r'第一暗纹：$Bx/(\lambda z)=\pm1/4$', transform=axes[0].transAxes)
envelope = np.sinc(q)**2
axes[1].plot(q, envelope*np.cos(6*np.pi*q)**2, color='#2166ac', lw=1.4, label='双孔合成强度')
axes[1].plot(q, envelope, color='#ce6b22', lw=1, ls='--', label='单孔包络')
axes[1].axvline(-1, color='gray', ls=':', lw=1)
axes[1].axvline(1, color='gray', ls=':', lw=1)
axes[1].set(title='沿 y 轴：单孔包络内出现细干涉条纹', xlabel=r'$By/(\lambda z)$')
axes[1].legend(loc='upper right', fontsize=10)
for ax in axes:
    ax.set(ylabel=r'$I/I(0,0)$', ylim=(-.025, 1.08), xlim=(-2.2, 2.2))
    ax.grid(alpha=.2)
fig.suptitle('习题3.3：两个矩孔沿 y 方向分开，A=4B，d=1.5A=6B', fontsize=15)
out = Path(__file__).parent
fig.savefig(out/'3.3 光强截面图.png', dpi=190)
fig.savefig(out/'3.3 光强截面图.svg')
assert np.isclose(np.sinc(4*0)**2, 1)
assert np.isclose(np.sinc(1)**2*np.cos(6*np.pi)**2, 0)
print('3.3的两轴截面图已生成。')
