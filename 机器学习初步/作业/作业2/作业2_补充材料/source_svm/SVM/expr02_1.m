%Matlab-2SVM
%支持向量机二分类示例
clc;clear;close all
load fisheriris  %载入鸢尾属植物数据集
whos %查看数据集的基本信息
inds = ~strcmp(species,'setosa'); %提取不是'setosa'类的数据
X = meas(inds,3:4);  %利用后两个特征(花瓣长度和宽度)
y = species(inds); %剔除'setosa'类后变成二分类问题   
SVM = fitcsvm(X,y),
sv = SVM.SupportVectors; %支持向量
gscatter(X(:,1),X(:,2),y,'br','*p');   %按标签y绘制散点图
hold on
plot(sv(:,1),sv(:,2),'ko','MarkerSize',10); %画出支持向量
legend('versicolor','virginica','Support Vector')
hold off

