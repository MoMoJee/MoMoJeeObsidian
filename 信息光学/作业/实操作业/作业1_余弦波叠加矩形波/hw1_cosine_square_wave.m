%% ========================================================================
%  信息光学 实操作业一：余弦波叠加矩形波
%  ------------------------------------------------------------------------
%  原理：
%    一个关于 t = 0 偶对称、周期为 T、振幅为 ±A 的矩形波可以展开成
%    只含余弦项的傅里叶级数（基波 + 奇次谐波）：
%
%        f(t) = (4A/pi) * sum_{k=1}^{N} [ (-1)^(k-1) / (2k-1) ] * cos((2k-1)*w0*t)
%
%    其中 w0 = 2*pi/T。叠加项数 N 越多，整体逼近越好；但在跳变点附近
%    始终存在约 8.95% 的过冲，这就是吉布斯现象。
%
%  运行方式：在本文件夹下直接运行 hw1_cosine_square_wave
%  输出图片（保存在 images 文件夹）：
%    hw1_fig1_N_sweep.png            不同叠加项数 N 的拟合效果
%    hw1_fig2_gibbs_zoom.png         跳变点附近的吉布斯现象
%    hw1_fig3_rmse_vs_N.png          均方根误差随 N 的下降
%    hw1_fig4_duty_cycle.png         不同占空比矩形脉冲的拟合
%    hw1_fig5_3d_frequency.png       3D：各频率余弦分量 + 叠加结果
%    hw1_fig6_3d_partial_sums.png    3D：部分和随 N 的瀑布图
%% ========================================================================
clear; clc; close all;

set(0, 'DefaultFigureColor', 'w');
set(0, 'DefaultAxesFontName', 'SimHei');
set(0, 'DefaultTextFontName', 'SimHei');
set(0, 'DefaultAxesFontSize', 11);
set(0, 'DefaultLineLineWidth', 1.5);

outdir = fullfile(fileparts(mfilename('fullpath')), 'images');
if ~exist(outdir, 'dir'); mkdir(outdir); end

%% 1. 基本参数（可自行修改）
A  = 1;            % 矩形波振幅
T  = 1;            % 周期
f0 = 1/T;          % 基频
w0 = 2*pi*f0;      % 基波角频率
t  = linspace(-1.5*T, 1.5*T, 6000);      % 时间轴（画 1.5 个周期）
f_ideal = A*sign(cos(w0*t));             % 理想矩形波（偶对称，±A）

%% 2. 图 1：不同叠加项数 N 的拟合效果
Ns = [1, 2, 3, 5, 10, 20];
figure('Position', [80 80 1150 620]);
for i = 1:numel(Ns)
    subplot(2, 3, i);
    s = cos_square_partial(t, A, T, Ns(i));
    plot(t, f_ideal, '--', 'Color', [0.55 0.55 0.55], 'LineWidth', 1.1); hold on;
    plot(t, s, 'b', 'LineWidth', 1.4);
    grid on; xlim([-1.5*T 1.5*T]); ylim([-1.5*A 1.5*A]);
    xlabel('t'); ylabel('f(t)');
    title(sprintf('N = %d 项', Ns(i)));
    e = sqrt(mean((s - f_ideal).^2));
    text(-1.45*T, -1.3*A, sprintf('RMSE = %.3f', e));
end
sgtitle('余弦波叠加逼近矩形波：不同叠加项数 N 的拟合效果');
exportgraphics(gcf, fullfile(outdir, 'hw1_fig1_N_sweep.png'), 'Resolution', 200);

%% 3. 图 2：跳变点附近的吉布斯现象
tz = linspace(T/4 - 0.18*T, T/4 + 0.18*T, 3000);
Nzs = [5 20 100];
cols = [0 0.447 0.741; 0.85 0.325 0.098; 0.466 0.674 0.188];
figure('Position', [100 100 900 480]); hold on; grid on;
plot(tz, A*sign(cos(w0*tz)), '--', 'Color', [0.5 0.5 0.5], 'LineWidth', 1.2);
for i = 1:numel(Nzs)
    plot(tz, cos_square_partial(tz, A, T, Nzs(i)), 'Color', cols(i, :), 'LineWidth', 1.4);
end
plot([tz(1) tz(end)], [A A], 'k:', 'LineWidth', 1);          % 理想幅值线
sN = cos_square_partial(tz, A, T, 100);
[ovs, imax] = max(sN);
plot(tz(imax), ovs, 'ro', 'MarkerFaceColor', 'r', 'MarkerSize', 5);
text(tz(imax) + 0.01*T, ovs + 0.05*A, ...
     sprintf('最大过冲 ≈ %.4fA（约为跳变量 2A 的 8.95%%）', ovs/A), 'Color', 'r');
xlabel('t'); ylabel('f(t)'); ylim([-1.3*A 1.3*A]);
legend('理想矩形波', 'N = 5', 'N = 20', 'N = 100', 'Location', 'southwest');
title('跳变点附近的吉布斯现象（过冲不随 N 消失）');
exportgraphics(gcf, fullfile(outdir, 'hw1_fig2_gibbs_zoom.png'), 'Resolution', 200);

%% 4. 图 3：均方根误差随 N 的下降
Nvec = 1:100;
rmse = zeros(size(Nvec));
for i = 1:numel(Nvec)
    s = cos_square_partial(t, A, T, Nvec(i));
    rmse(i) = sqrt(mean((s - f_ideal).^2));
end
figure('Position', [100 100 820 500]);
semilogy(Nvec, rmse, 'o-', 'Color', [0 0.447 0.741], 'MarkerSize', 3); hold on; grid on;
semilogy(Nvec, rmse(1)./sqrt(Nvec), 'k--', 'LineWidth', 1.2);
xlabel('叠加项数 N'); ylabel('均方根误差 RMSE');
title('拟合误差随叠加项数的下降');
legend('实际 RMSE', '参考斜率 N^{-1/2}', 'Location', 'northeast');
exportgraphics(gcf, fullfile(outdir, 'hw1_fig3_rmse_vs_N.png'), 'Resolution', 200);

%% 5. 图 4：不同占空比 D 的矩形脉冲拟合（固定 N = 100）
Dvals = [0.2 0.35 0.5 0.8];
Nd = 100;
figure('Position', [80 80 1000 700]);
for i = 1:numel(Dvals)
    subplot(2, 2, i);
    fd_ideal = rect_pulse_train(t, T, Dvals(i), A);
    sd = cos_pulse_train_partial(t, A, T, Dvals(i), Nd);
    plot(t, fd_ideal, '--', 'Color', [0.55 0.55 0.55], 'LineWidth', 1.1); hold on;
    plot(t, sd, 'b', 'LineWidth', 1.3);
    grid on; xlim([-1.5*T 1.5*T]); ylim([-1.5*A 1.5*A]);
    xlabel('t'); ylabel('f(t)');
    e = sqrt(mean((sd - fd_ideal).^2));
    title(sprintf('占空比 D = %.2f（N = %d）', Dvals(i), Nd));
    text(-1.45*T, -1.3*A, sprintf('RMSE = %.3f', e));
end
sgtitle('余弦叠加逼近不同占空比的矩形脉冲（参数 D 的影响）');
exportgraphics(gcf, fullfile(outdir, 'hw1_fig4_duty_cycle.png'), 'Resolution', 200);

%% 6. 图 5：3D 展示——各频率分量沿频率轴分开
t3 = linspace(-T/2, T/2, 3000);
K = 6;                                  % 画出前 6 个奇次谐波
figure('Position', [60 60 1150 720]); hold on; grid on; box on;
cmap = lines(K);
legH = gobjects(1, K);
for k = 1:K
    n = 2*k - 1;
    c = 4*A/pi * ((-1)^(k-1)/n);
    plot3([t3(1) t3(end)], [n n], [0 0], ':', 'Color', [0.75 0.75 0.75]);
    legH(k) = plot3(t3, n*ones(size(t3)), c*cos(n*w0*t3), ...
                    'Color', cmap(k, :), 'LineWidth', 1.4);
end
s3 = cos_square_partial(t3, A, T, 100);
hsum = plot3(t3, zeros(size(t3)), s3, 'k', 'LineWidth', 2.6);
hideal = plot3(t3, -2*ones(size(t3)), A*sign(cos(w0*t3)), 'r--', 'LineWidth', 1.6);
set(gca, 'YTick', [0 1 3 5 7 9 11]);
xlabel('时间 t'); ylabel('频率（单位 f_0）'); zlabel('幅度');
title('3D 展示：各次余弦分量按频率分离，叠加后得到矩形波（N = 100）');
legend([legH(1) legH(2) legH(3) hsum hideal], ...
       {'1 次谐波', '3 次谐波', '5 次谐波', '余弦叠加结果（N = 100）', '理想矩形波'}, ...
       'Location', 'northeastoutside');
view(-32, 26);
exportgraphics(gcf, fullfile(outdir, 'hw1_fig5_3d_frequency.png'), 'Resolution', 200);

%% 7. 图 6：3D 曲面——部分和随 N 逐步逼近
t4 = linspace(-T/2, T/2, 1500);
Ns6 = [1 2 3 4 6 8 12 20 50];
S4 = zeros(numel(Ns6), numel(t4));
for i = 1:numel(Ns6)
    S4(i, :) = cos_square_partial(t4, A, T, Ns6(i));
end
[T4, N4] = meshgrid(t4, Ns6);
figure('Position', [80 80 1000 700]);
surf(T4, N4, S4, 'EdgeColor', 'none');
shading interp; colormap(parula);
hold on; grid on; box on;
h0 = plot3(t4, -1.5*ones(size(t4)), A*sign(cos(w0*t4)), 'r--', 'LineWidth', 2.0);
xlabel('时间 t'); ylabel('叠加项数 N'); zlabel('叠加结果 f_N(t)');
title('3D 曲面：部分和随叠加项数 N 逐步逼近矩形波');
set(gca, 'YTick', Ns6);
ylim([-2.5 max(Ns6)+3]); zlim([-1.6 1.6]);
legend(h0, '理想矩形波', 'Location', 'northwest');
cb = colorbar; cb.Label.String = 'f_N(t)';
view(-40, 26);
exportgraphics(gcf, fullfile(outdir, 'hw1_fig6_3d_partial_sums.png'), 'Resolution', 200);

%% 8. 控制台输出：误差与过冲汇总
fprintf('\n===== 数值汇总（A = %.2f, T = %.2f）=====\n', A, T);
for N = [1 3 5 10 20 50 100]
    s = cos_square_partial(t, A, T, N);
    e = sqrt(mean((s - f_ideal).^2));
    fprintf('N = %3d : RMSE = %.4f\n', N, e);
end
tzf = linspace(0, T/2, 100000);
szf = cos_square_partial(tzf, A, T, 100);
fprintf('N = 100 时跳变处最大峰值：%.4f A（理论极限约为 1.179 A）\n', max(szf)/A);

%% ======================= 局部函数 =======================
function s = cos_square_partial(t, A, T, N)
% 偶对称矩形波的前 N 项余弦叠加（只含奇次谐波）
    w0 = 2*pi/T;
    s = zeros(size(t));
    for k = 1:N
        n = 2*k - 1;
        s = s + ((-1)^(k-1)/n) * cos(n*w0*t);
    end
    s = s * (4*A/pi);
end

function y = rect_pulse_train(t, T, D, A)
% 双极性矩形脉冲串：每个周期内前 D*T 取 +A，其余取 -A（关于 t = 0 偶对称）
    u = mod(t + D*T/2, T);
    y = A*(u < D*T) - A*(u >= D*T);
end

function s = cos_pulse_train_partial(t, A, T, D, N)
% 占空比为 D 的矩形脉冲串的前 N 项余弦叠加
    w0 = 2*pi/T;
    s = A*(2*D - 1) * ones(size(t));          % 直流分量
    for n = 1:N
        s = s + (4*A/pi) * sin(n*pi*D)/n * cos(n*w0*t);
    end
end
