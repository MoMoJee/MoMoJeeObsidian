%% ========================================================================
%  信息光学 实操作业二：常用函数作图
%  ------------------------------------------------------------------------
%  讲义 §1.1 把下列七个函数列为“七类常用函数”：
%    阶跃函数、符号函数、矩形函数、三角形函数、sinc 函数、高斯函数、圆域函数
%  另外补充 §1.2 的两个脉冲函数（δ 函数、梳状函数 comb）。
%
%  本脚本对每个函数分别作出：
%    (1) 一维曲线：比较不同尺度参数 a 的图形差别；
%    (2) 二维图像：可分离函数给出二维形式，圆域函数给出圆孔图像。
%  所有尺度参数均可自行修改。
%
%  运行方式：在本文件夹下直接运行 hw2_common_functions
%  输出图片（保存在 images 文件夹）：
%    hw2_fig1_step_sgn.png     阶跃函数与符号函数
%    hw2_fig2_rect.png         矩形函数（一维 + 二维矩孔）
%    hw2_fig3_tri.png          三角形函数（一维 + 二维）
%    hw2_fig4_sinc.png         sinc、sinc^2 与二维 sinc
%    hw2_fig5_gaus.png         高斯函数（一维 + 二维 + 椭圆）
%    hw2_fig6_circ.png         圆域函数（圆孔图像 + 径向截面）
%    hw2_fig7_delta_comb.png   补充：δ 函数与梳状函数
%    hw2_fig8_overview.png     常用函数总览（3×3 面板）
%% ========================================================================
clear; clc; close all;

set(0, 'DefaultFigureColor', 'w');
set(0, 'DefaultAxesFontName', 'SimHei');
set(0, 'DefaultTextFontName', 'SimHei');
set(0, 'DefaultAxesFontSize', 11);
set(0, 'DefaultLineLineWidth', 1.5);

outdir = fullfile(fileparts(mfilename('fullpath')), 'images');
if ~exist(outdir, 'dir'); mkdir(outdir); end

x = linspace(-3, 3, 6001);

%% 1. 阶跃函数与符号函数
figure('Position', [80 80 1050 430]);
subplot(1, 2, 1); hold on; grid on;
plot(x, step_fun(x),   'LineWidth', 2.0);
plot(x, step_fun(x-1), '--', 'LineWidth', 1.6);
plot(x, step_fun(x+1), ':',  'LineWidth', 1.6);
plot(0, 0.5, 'ko', 'MarkerFaceColor', 'k', 'MarkerSize', 5);
text(0.1, 0.33, 'Step(0) = 1/2', 'FontSize', 10);
xlim([-3 3]); ylim([-0.15 1.15]);
xlabel('x'); ylabel('Step');
title('(a) 阶跃函数及其平移');
legend('Step(x)', 'Step(x-1)', 'Step(x+1)', 'Location', 'southeast');

subplot(1, 2, 2); hold on; grid on;
plot(x, sgn_fun(x),   'LineWidth', 2.0);
plot(x, sgn_fun(x-1), '--', 'LineWidth', 1.6);
plot(x, sgn_fun(x+1), ':',  'LineWidth', 1.6);
plot(0, 0, 'ko', 'MarkerFaceColor', 'w', 'MarkerSize', 5);
text(0.1, 0.18, 'Sgn(0) = 0', 'FontSize', 10);
xlim([-3 3]); ylim([-1.35 1.35]);
xlabel('x'); ylabel('Sgn');
title('(b) 符号函数及其平移');
legend('Sgn(x)', 'Sgn(x-1)', 'Sgn(x+1)', 'Location', 'southeast');
sgtitle('阶跃函数与符号函数（边界点取两侧中点）');
exportgraphics(gcf, fullfile(outdir, 'hw2_fig1_step_sgn.png'), 'Resolution', 200);

%% 2. 矩形函数：一维宽度变化 + 二维矩孔
figure('Position', [80 80 1050 430]);
subplot(1, 2, 1); hold on; grid on;
avals = [0.5 1 2];
for i = 1:numel(avals)
    plot(x, rect_fun(x, avals(i)), 'LineWidth', 1.9);
end
xlim([-3 3]); ylim([-0.15 1.25]);
xlabel('x'); ylabel('rect(x/a)');
title('(a) 一维矩形函数（总宽度为 a）');
legend('a = 0.5', 'a = 1', 'a = 2', 'Location', 'northeast');

xa = -3:0.02:3; ya = -2:0.02:2;
[Xa, Ya] = meshgrid(xa, ya);
Za = double(abs(Xa) <= 2/2 & abs(Ya) <= 1.2/2);
subplot(1, 2, 2);
imagesc(xa, ya, Za); set(gca, 'YDir', 'normal'); axis image tight;
colormap(gca, gray); caxis([0 1]);
hold on; contour(xa, ya, Za, [0.5 0.5], 'r', 'LineWidth', 1.2);
xlabel('x'); ylabel('y');
title('(b) 二维矩形函数：矩孔 a = 2, b = 1.2');
exportgraphics(gcf, fullfile(outdir, 'hw2_fig2_rect.png'), 'Resolution', 200);

%% 3. 三角形函数：一维宽度变化 + 二维可分离形式
figure('Position', [80 80 1050 430]);
subplot(1, 2, 1); hold on; grid on;
for i = 1:numel(avals)
    plot(x, tri_fun(x, avals(i)), 'LineWidth', 1.9);
end
xlim([-3 3]); ylim([-0.15 1.25]);
xlabel('x'); ylabel('tri(x/a)');
title('(a) 一维三角形函数（底宽为 2a）');
legend('a = 0.5', 'a = 1', 'a = 2', 'Location', 'northeast');

subplot(1, 2, 2);
Zt = tri_fun(Xa, 2) .* tri_fun(Ya, 1.5);
surf(Xa, Ya, Zt, 'EdgeColor', 'none'); shading interp;
colormap(gca, parula); axis tight;
xlabel('x'); ylabel('y'); zlabel('tri(x/a)tri(y/b)');
title('(b) 二维三角形函数（a = 2, b = 1.5）');
view(-37.5, 30);
exportgraphics(gcf, fullfile(outdir, 'hw2_fig3_tri.png'), 'Resolution', 200);

%% 4. sinc 函数：尺度参数、sinc^2 与二维 sinc
figure('Position', [60 60 1320 430]);
subplot(1, 3, 1); hold on; grid on;
plot(x, sinc(x/1),   'LineWidth', 1.9);
plot(x, sinc(x/2),   '--', 'LineWidth', 1.9);
plot(x, sinc(x/0.5), ':',  'LineWidth', 1.9);
xlim([-3 3]); ylim([-0.35 1.1]);
xlabel('x'); ylabel('sinc(x/a)');
title('(a) sinc(x/a) 与尺度参数 a');
legend('a = 1', 'a = 2', 'a = 0.5', 'Location', 'northeast');

subplot(1, 3, 2); hold on; grid on;
plot(x, sinc(x),     'LineWidth', 1.9);
plot(x, sinc(x).^2,  'LineWidth', 1.9);
xlim([-3 3]); ylim([-0.35 1.1]);
xlabel('x'); ylabel('函数值');
title('(b) sinc(x) 与 sinc^2(x)（光强）');
legend('sinc(x)', 'sinc^2(x)', 'Location', 'northeast');

subplot(1, 3, 3);
xs = -3:0.02:3;
[Xs, Ys] = meshgrid(xs, xs);
Zs = sinc(Xs) .* sinc(Ys);
imagesc(xs, xs, Zs); set(gca, 'YDir', 'normal'); axis image tight;
colormap(gca, gray); caxis([-0.3 1]);
xlabel('x'); ylabel('y');
title('(c) 二维 sinc(x)sinc(y)');
exportgraphics(gcf, fullfile(outdir, 'hw2_fig4_sinc.png'), 'Resolution', 200);

%% 5. 高斯函数：一维尺度 + 二维圆对称与椭圆
figure('Position', [60 60 1320 430]);
subplot(1, 3, 1); hold on; grid on;
plot(x, gaus_fun(x, 0.5), 'LineWidth', 1.9);
plot(x, gaus_fun(x, 1),   'LineWidth', 1.9);
plot(x, gaus_fun(x, 2),   'LineWidth', 1.9);
xlim([-3 3]); ylim([-0.05 1.1]);
xlabel('x'); ylabel('Gaus(x/a)');
title('(a) 一维高斯函数与尺度参数 a');
legend('a = 0.5', 'a = 1', 'a = 2', 'Location', 'northeast');

xg = -3:0.05:3;
[Xg, Yg] = meshgrid(xg, xg);
Zg = exp(-pi*((Xg/1).^2 + (Yg/1).^2));
subplot(1, 3, 2);
surf(Xg, Yg, Zg, 'EdgeColor', 'none'); shading interp;
colormap(gca, parula); axis tight;
xlabel('x'); ylabel('y'); zlabel('Gaus');
title('(b) 二维高斯（a = b = 1，圆对称）');
view(-37.5, 30);

Zg2 = exp(-pi*((Xg/1.5).^2 + (Yg/0.8).^2));
subplot(1, 3, 3);
contour(Xg, Yg, Zg2, 8, 'LineWidth', 1.2); grid on; axis equal tight;
xlabel('x'); ylabel('y');
title('(c) a = 1.5, b = 0.8：等值线为椭圆');
exportgraphics(gcf, fullfile(outdir, 'hw2_fig5_gaus.png'), 'Resolution', 200);

%% 6. 圆域函数：圆孔图像 + 径向截面
figure('Position', [80 80 1050 430]);
xc = -2.5:0.01:2.5;
[Xc, Yc] = meshgrid(xc, xc);
Rc = sqrt(Xc.^2 + Yc.^2);
Zc = circ_fun(Rc, 1);
subplot(1, 2, 1);
imagesc(xc, xc, Zc); set(gca, 'YDir', 'normal'); axis image tight;
colormap(gca, gray); caxis([0 1]);
hold on; contour(xc, xc, Zc, [0.5 0.5], 'r', 'LineWidth', 1.2);
xlabel('x'); ylabel('y');
title('(a) 圆域函数 circ(r/1)：半径 a = 1 的圆孔');

subplot(1, 2, 2); hold on; grid on;
r = linspace(0, 2.5, 1000);
plot(r, circ_fun(r, 1),   'LineWidth', 1.9);
plot(r, circ_fun(r, 1.5), '--', 'LineWidth', 1.9);
xlim([0 2.5]); ylim([-0.1 1.2]);
xlabel('r'); ylabel('circ(r/a)');
title('(b) 沿半径方向的截面（a = 1 与 a = 1.5）');
legend('a = 1', 'a = 1.5', 'Location', 'northeast');
exportgraphics(gcf, fullfile(outdir, 'hw2_fig6_circ.png'), 'Resolution', 200);

%% 7. 补充：δ 函数（极限表示 + 权重表示）与梳状函数
figure('Position', [60 60 1320 430]);
subplot(1, 3, 1); hold on; grid on;
eps1 = [1 0.5 0.25];
for i = 1:numel(eps1)
    plot(x, (1/eps1(i))*double(abs(x) <= eps1(i)/2), 'LineWidth', 1.6);
end
xlim([-1.5 1.5]); ylim([0 4.6]);
xlabel('x'); ylabel('函数值');
title('(a) \delta(x) 的矩形脉冲极限表示（\epsilon \rightarrow 0）');
legend('\epsilon = 1', '\epsilon = 0.5', '\epsilon = 0.25', 'Location', 'northeast');

subplot(1, 3, 2);
stem(0, 1, 'k', 'filled', 'LineWidth', 1.6);
xlim([-2 2]); ylim([0 1.3]);
xlabel('x');
title('(b) 单位脉冲 \delta(x)：箭头表示权重为 1');

subplot(1, 3, 3);
stem(-4:4, ones(1, 9), 'k', 'filled', 'LineWidth', 1.4);
xlim([-4.5 4.5]); ylim([0 1.3]);
xlabel('x');
title('(c) 梳状函数 comb(x)：间隔为 1 的脉冲列');
sgtitle('补充：脉冲函数（\delta 函数与梳状函数）');
exportgraphics(gcf, fullfile(outdir, 'hw2_fig7_delta_comb.png'), 'Resolution', 200);

%% 8. 常用函数总览（3×3 面板）
figure('Position', [50 50 1250 900]);
tl = tiledlayout(3, 3, 'TileSpacing', 'compact', 'Padding', 'compact');
title(tl, '常用函数总览（七类常用函数 + 脉冲函数）');

nexttile; plot(x, step_fun(x), 'LineWidth', 1.6); grid on; title('Step(x) 阶跃');
nexttile; plot(x, sgn_fun(x), 'LineWidth', 1.6); grid on; title('Sgn(x) 符号');
nexttile; plot(x, rect_fun(x, 1), 'LineWidth', 1.6); grid on; title('rect(x) 矩形');
nexttile; plot(x, tri_fun(x, 1), 'LineWidth', 1.6); grid on; title('tri(x) 三角形');
nexttile; plot(x, sinc(x), 'LineWidth', 1.6); grid on; title('sinc(x)');
nexttile; plot(x, gaus_fun(x, 1), 'LineWidth', 1.6); grid on; title('Gaus(x) 高斯');
nexttile; rr = linspace(0, 2.5, 800); plot(rr, circ_fun(rr, 1), 'LineWidth', 1.6); grid on; title('circ(r/1) 圆域截面');
nexttile; stem(0, 1, 'k', 'filled'); xlim([-2 2]); ylim([0 1.3]); title('\delta(x) 脉冲');
nexttile; stem(-3:3, ones(1, 7), 'k', 'filled'); xlim([-3.5 3.5]); ylim([0 1.3]); title('comb(x) 梳状');
exportgraphics(gcf, fullfile(outdir, 'hw2_fig8_overview.png'), 'Resolution', 200);

fprintf('\n全部图片已导出到：%s\n', outdir);

%% ======================= 局部函数 =======================
function y = step_fun(x)
% 阶跃函数，边界点取 1/2（与讲义约定一致）
    y = 0.5*(sign(x) + 1);
end

function y = sgn_fun(x)
% 符号函数，原点取 0（与讲义约定一致）
    y = sign(x);
end

function y = rect_fun(x, a)
% 矩形函数 rect(x/a)：|x| <= a/2 时取 1，其余取 0（边界点取 1）
    y = double(abs(x) <= a/2);
end

function y = tri_fun(x, a)
% 三角形函数 tri(x/a)：|x| <= a 时取 1 - |x|/a，其余取 0
    y = max(0, 1 - abs(x)/a);
end

function y = gaus_fun(x, a)
% 高斯函数 Gaus(x/a) = exp(-pi (x/a)^2)
    y = exp(-pi*(x/a).^2);
end

function y = circ_fun(r, a)
% 圆域函数 circ(r/a)，输入为径向坐标 r
    y = double(r <= a);
end
