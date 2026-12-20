function metrics = chapter6_svm()
%CHAPTER6_SVM Reproduce the two Chapter 6 scripts and export their results.
% Run chapter6_svm from the assignment folder in MATLAB R2024a.

root = fileparts(mfilename('fullpath'));
figureDir = fullfile(root, 'figures');
workDir = fullfile(root, '.work', 'ch6');
if ~isfolder(figureDir), mkdir(figureDir); end
if ~isfolder(workDir), mkdir(workDir); end

previousRng = rng;
restoreRng = onCleanup(@() rng(previousRng));
load fisheriris meas species

% expr02_1: omit setosa and keep the last two measurements.
isBinary = ~strcmp(species, 'setosa');
X = meas(:,3:4);
binaryX = X(isBinary,:);
binaryLabels = species(isBinary);
binary = fitcsvm(binaryX, binaryLabels);
[binaryPrediction, binaryScores] = predict(binary, binaryX);
binaryCounts = confusionmat(binaryLabels, binaryPrediction, 'Order', binary.ClassNames);

% expr02_2: three one-versus-rest classifiers with the positive scores in column 2.
classes = unique(species);
rng(1);
models = cell(numel(classes),1);
for k = 1:numel(classes)
    isPositive = strcmp(species, classes{k});
    models{k} = fitcsvm(X, isPositive, 'ClassNames', [false true], ...
        'Standardize', true, 'KernelFunction', 'rbf', 'BoxConstraint', 1);
end

step = 0.02;
xValues = min(X(:,1)):step:max(X(:,1));
yValues = min(X(:,2)):step:max(X(:,2));
[xGrid, yGrid] = meshgrid(xValues, yValues);
gridPoints = [xGrid(:), yGrid(:)];
gridScores = positiveScores(models, gridPoints);
[~, gridWinner] = max(gridScores, [], 2);
trainingScores = positiveScores(models, X);
[~, trainingWinner] = max(trainingScores, [], 2);
multiclassPrediction = classes(trainingWinner);
multiclassCounts = confusionmat(species, multiclassPrediction, 'Order', classes);

% The last block of expr02_2 fits LDA to the first two measurements.
lda = fitcdiscr(meas(:,1:2), species);
ldaPrediction = resubPredict(lda);
ldaError = resubLoss(lda);
ldaCounts = confusionmat(species, ldaPrediction, 'Order', classes);

metrics.binary = classificationMetrics(binary.ClassNames, binaryCounts);
metrics.binary.supportVectors = nnz(binary.IsSupportVector);
metrics.binary.supportVectorsByClass = countcats(categorical( ...
    binaryLabels(binary.IsSupportVector), binary.ClassNames));
metrics.binary.kernel = binary.KernelParameters.Function;
metrics.binary.kernelScale = binary.KernelParameters.Scale;
metrics.binary.beta = binary.Beta;
metrics.binary.bias = binary.Bias;
metrics.multiclass = classificationMetrics(classes, multiclassCounts);
metrics.multiclass.supportVectors = cellfun(@(model) nnz(model.IsSupportVector), models);
metrics.multiclass.kernelScales = cellfun(@(model) model.KernelParameters.Scale, models);
metrics.multiclass.gridStep = step;
metrics.multiclass.gridSize = size(xGrid);
metrics.multiclass.gridPoints = numel(gridWinner);
metrics.lda = classificationMetrics(classes, ldaCounts);
assert(abs(metrics.lda.error - ldaError) < 1e-12);

colors = [0.00 0.46 0.40; 0.16 0.37 0.68; 0.73 0.31 0.14];
fills = [0.89 0.96 0.93; 0.89 0.93 0.98; 0.99 0.93 0.86];
markers = {'s','o','^'};

[fig, ax] = petalAxes([2.85 7.05], [0.90 2.60]);
[binaryXGrid, binaryYGrid] = meshgrid(2.85:step:7.07, 0.89:step:2.61);
[~, binaryGridScores] = predict(binary, [binaryXGrid(:), binaryYGrid(:)]);
binaryRegion = 1 + (binaryGridScores(:,2) > 0);
paintRegions(ax, binaryXGrid(1,:), binaryYGrid(:,1), ...
    reshape(binaryRegion, size(binaryXGrid)), fills(2:3,:));
[~, boundary] = contour(ax, binaryXGrid, binaryYGrid, ...
    reshape(binaryGridScores(:,2), size(binaryXGrid)), [0 0], ...
    'LineColor', [0.21 0.24 0.30], 'LineWidth', 1.3);
points = plotClasses(ax, binaryX, binaryLabels, binary.ClassNames, colors(2:3,:), markers(2:3));
support = plot(ax, binary.SupportVectors(:,1), binary.SupportVectors(:,2), 'ko', ...
    'MarkerSize', 9, 'LineWidth', 0.8);
plotLegend(ax, [points; support; boundary], [binary.ClassNames(:); ...
    {'Support vector';'Decision boundary'}], 'northwest');
saveFigure(fig, figureDir, 'ch6_binary_classification');

[fig, ax] = petalAxes([0.9 7.0], [0 2.6]);
points = plotClasses(ax, X, species, classes, colors, markers);
plotLegend(ax, points, classes, 'northwest');
saveFigure(fig, figureDir, 'ch6_iris_scatter');

[fig, ax] = petalAxes([xValues(1) xValues(end)], [yValues(1) yValues(end)]);
paintRegions(ax, xValues, yValues, reshape(gridWinner, size(xGrid)), fills);
points = plotClasses(ax, X, species, classes, colors, markers);
plotLegend(ax, points, classes, 'northwest');
saveFigure(fig, figureDir, 'ch6_multiclass_classification');

saveConfusion(figureDir, 'ch6_binary_confusion', binary.ClassNames, binaryCounts);
saveConfusion(figureDir, 'ch6_multiclass_confusion', classes, multiclassCounts);
saveConfusion(figureDir, 'ch6_lda_confusion', classes, ldaCounts);

save(fullfile(workDir, 'chapter6_results.mat'), 'metrics', 'binary', 'models', 'lda', ...
    'binaryPrediction', 'binaryScores', 'trainingScores', 'multiclassPrediction', ...
    'gridScores', 'gridWinner', 'ldaPrediction');
fprintf('MATLAB %s\n', version);
printMetrics('Binary SVM', metrics.binary);
fprintf('  Kernel %s, scale %.8g, support vectors %d (%s by class)\n', ...
    metrics.binary.kernel, metrics.binary.kernelScale, metrics.binary.supportVectors, ...
    strtrim(sprintf('%d ', metrics.binary.supportVectorsByClass)));
fprintf('  Beta [%0.10f %0.10f], bias %0.10f\n', metrics.binary.beta, metrics.binary.bias);
printMetrics('One-versus-rest RBF SVM', metrics.multiclass);
fprintf('  OVR support vectors [%s], kernel scales [%s]\n', ...
    strtrim(sprintf('%d ', metrics.multiclass.supportVectors)), ...
    strtrim(sprintf('%.8g ', metrics.multiclass.kernelScales)));
fprintf('  Grid %d rows x %d columns (%d points), step %.2f cm\n', ...
    metrics.multiclass.gridSize, metrics.multiclass.gridPoints, step);
printMetrics('Sepal LDA', metrics.lda);
end

function scores = positiveScores(models, data)
scores = zeros(size(data,1), numel(models));
for k = 1:numel(models)
    [~, score] = predict(models{k}, data);
    scores(:,k) = score(:,2);
end
end

function result = classificationMetrics(classes, counts)
correct = diag(counts);
result.classes = classes(:);
result.counts = counts;
result.observations = sum(counts, 'all');
result.correct = sum(correct);
result.incorrect = result.observations - result.correct;
result.accuracy = result.correct / result.observations;
result.error = result.incorrect / result.observations;
result.precision = correct ./ sum(counts,1).';
result.recall = correct ./ sum(counts,2);
result.f1 = (2 * correct) ./ (sum(counts,1).' + sum(counts,2));
end

function printMetrics(titleText, result)
fprintf('\n%s\n', titleText);
fprintf('  Rows true, columns predicted. Order: %s\n', strjoin(result.classes, ', '));
disp(result.counts);
fprintf('  Correct %d/%d, incorrect %d, accuracy %.4f%%, error %.4f%%\n', ...
    result.correct, result.observations, result.incorrect, 100*result.accuracy, 100*result.error);
fprintf('  %-12s %10s %10s %10s\n', 'Class', 'Precision', 'Recall', 'F1');
for k = 1:numel(result.classes)
    fprintf('  %-12s %9.4f%% %9.4f%% %9.4f%%\n', result.classes{k}, ...
        100*result.precision(k), 100*result.recall(k), 100*result.f1(k));
end
end

function [fig, ax] = petalAxes(xLimits, yLimits)
fig = figure('Visible', 'off', 'Color', 'w', 'Position', [100 100 690 470]);
ax = axes(fig, 'Position', [0.13 0.14 0.83 0.80], 'FontName', 'Arial', ...
    'FontSize', 11, 'LineWidth', 0.8, 'TickDir', 'out', 'Box', 'on', 'Layer', 'top');
xlim(ax, xLimits);
ylim(ax, yLimits);
hold(ax, 'on');
xlabel(ax, 'Petal length (cm)');
ylabel(ax, 'Petal width (cm)');
end

function paintRegions(ax, xValues, yValues, region, colors)
% Use one quadrilateral per contiguous span in each grid row for vector output.
xStep = xValues(2) - xValues(1);
yStep = yValues(2) - yValues(1);
for k = 1:size(colors,1)
    spans = cell(numel(yValues),1);
    for row = 1:numel(yValues)
        edges = diff([false region(row,:) == k false]);
        first = find(edges == 1).';
        last = find(edges == -1).' - 1;
        lower = repmat(yValues(row) - yStep/2, size(first));
        upper = lower + yStep;
        left = xValues(first).' - xStep/2;
        right = xValues(last).' + xStep/2;
        spans{row} = [left right lower upper];
    end
    spans = vertcat(spans{:});
    xCorners = spans(:,[1 2 2 1]).';
    yCorners = spans(:,[3 3 4 4]).';
    patch(ax, xCorners, yCorners, colors(k,:), 'EdgeColor', 'none', ...
        'HandleVisibility', 'off');
end
end

function points = plotClasses(ax, X, labels, classes, colors, markers)
points = gobjects(numel(classes),1);
for k = 1:numel(classes)
    isClass = strcmp(labels, classes{k});
    points(k) = plot(ax, X(isClass,1), X(isClass,2), markers{k}, ...
        'LineStyle', 'none', 'MarkerSize', 5.8, 'LineWidth', 1.05, ...
        'MarkerFaceColor', 'w', 'MarkerEdgeColor', colors(k,:));
end
end

function plotLegend(ax, objects, labels, location)
legend(ax, objects, labels, 'Location', location, 'FontName', 'Arial', ...
    'FontSize', 10, 'Color', 'w', 'EdgeColor', [0.79 0.82 0.85]);
end

function saveConfusion(figureDir, filename, classes, counts)
n = numel(classes);
fig = figure('Visible', 'off', 'Color', 'w', 'Position', [100 100 500 440]);
ax = axes(fig, 'Position', [0.28 0.18 0.65 0.76], 'FontName', 'Arial', ...
    'FontSize', 12, 'LineWidth', 0.8, 'TickLength', [0 0], 'Box', 'on', 'Layer', 'top');
hold(ax, 'on');
ax.XLim = [0.5 n+0.5];
ax.YLim = [0.5 n+0.5];
ax.YDir = 'reverse';
ax.XTick = 1:n;
ax.YTick = 1:n;
ax.XTickLabel = classes;
ax.YTickLabel = classes;
ax.PlotBoxAspectRatio = [1 1 1];
xlabel(ax, 'Predicted class');
ylabel(ax, 'True class');

maxCount = max(counts, [], 'all');
for row = 1:n
    for col = 1:n
        count = counts(row,col);
        if row == col
            baseColor = [0.12 0.36 0.61];
        else
            baseColor = [0.86 0.31 0.11];
        end
        weight = (count / maxCount)^0.72;
        fill = (1 - weight) + weight * baseColor;
        rectangle(ax, 'Position', [col-0.5 row-0.5 1 1], ...
            'FaceColor', fill, 'EdgeColor', [0.82 0.86 0.90]);
        textColor = [0.13 0.17 0.22];
        if fill * [0.2126; 0.7152; 0.0722] < 0.48
            textColor = [1 1 1];
        end
        text(ax, col, row, sprintf('%d', count), 'HorizontalAlignment', 'center', ...
            'VerticalAlignment', 'middle', 'FontName', 'Arial', 'FontSize', 14, ...
            'FontWeight', 'bold', 'Color', textColor);
    end
end
saveFigure(fig, figureDir, filename);
end

function saveFigure(fig, figureDir, filename)
cleanup = onCleanup(@() close(fig));
exportgraphics(fig, fullfile(figureDir, [filename '.pdf']), ...
    'ContentType', 'vector', 'BackgroundColor', 'white');
end