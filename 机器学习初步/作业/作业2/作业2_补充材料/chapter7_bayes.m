function chapter7_bayes
%CHAPTER7_BAYES Evaluate multinomial Naive Bayes on the supplied mail corpus.
root = fileparts(mfilename('fullpath'));
mailRoot = fullfile(root, 'source_bayes', 'NaiveBayesSpamTest', 'Emails');
workDir = fullfile(root, '.work', 'ch7');
figureDir = fullfile(root, 'figures');
if ~isfolder(workDir), mkdir(workDir); end
if ~isfolder(figureDir), mkdir(figureDir); end

rng(24012561, 'twister');
classNames = ["normal", "spam"];
foldCount = 5;
similarityThreshold = 0.80;
rawMail = readTrainingMail(mailRoot, classNames);
mail = uniqueMail(rawMail);
[mail.Fold, mail.Group, similarity] = assignFolds(mail, foldCount, similarityThreshold);
assert(height(rawMail) == 48 && sum(mail.Class == 1) == 24 && sum(mail.Class == 2) == 15);
assert(all(all((similarity < similarityThreshold) | (mail.Fold == mail.Fold.'))));

fold = table((1:foldCount)', 'VariableNames', {'Fold'});
fold.TrainNormal = zeros(foldCount, 1);
fold.TrainSpam = zeros(foldCount, 1);
fold.TestNormal = zeros(foldCount, 1);
fold.TestSpam = zeros(foldCount, 1);
fold.VocabularySize = zeros(foldCount, 1);
fold.Correct = zeros(foldCount, 1);
cv = initializeResults(mail, classNames);
for k = 1:foldCount
    test = mail.Fold == k;
    model = fitModel(mail(~test, :));
    cv(test, :) = scoreModel(model, mail(test, :), classNames);
    fold.TrainNormal(k) = sum(~test & mail.Class == 1);
    fold.TrainSpam(k) = sum(~test & mail.Class == 2);
    fold.TestNormal(k) = sum(test & mail.Class == 1);
    fold.TestSpam(k) = sum(test & mail.Class == 2);
    fold.VocabularySize(k) = numel(model.Vocabulary);
    fold.Correct(k) = sum(cv.TrueLabel(test) == cv.Prediction(test));
end
assert(all(cv.KnownTokens + cv.UnknownTokens == cv.Tokens));
assert(all(isfinite(cv.SpamLogOdds)));
fold.Accuracy = fold.Correct ./ (fold.TestNormal + fold.TestSpam);

externalMail = table("test/" + classNames.' + ".txt", (1:2)', ...
    'VariableNames', {'File', 'Class'});
externalMail.Tokens = readTokens(mailRoot, externalMail.File);
externalMail.Fold = zeros(2, 1);
externalMail.Group = zeros(2, 1);
fullModel = fitModel(mail);
external = scoreModel(fullModel, externalMail, classNames);

cvMatrix = countPredictions(cv, classNames);
externalMatrix = countPredictions(external, classNames);
metrics = summarizeMetrics(cvMatrix);
assert(isequal(sum(cvMatrix, 2), [24; 15]) && sum(externalMatrix, 'all') == 2);
errors = cv(cv.TrueLabel ~= cv.Prediction, :);

% Each fold has its own vocabulary; contributions are for that fold's model.
writetable(cv, fullfile(workDir, 'cross_validation.csv'));
writetable(fold, fullfile(workDir, 'folds.csv'));
writetable(errors, fullfile(workDir, 'errors.csv'));
writetable(external, fullfile(workDir, 'provided_test.csv'));
[~, representativeIndex] = ismember(rawMail.Key, mail.Key);
archiveSplit = table(rawMail.File, mail.File(representativeIndex), ...
    classNames(rawMail.Class).', mail.Group(representativeIndex), mail.Fold(representativeIndex), ...
    'VariableNames', {'File', 'Representative', 'TrueLabel', 'Group', 'Fold'});
writetable(archiveSplit, fullfile(workDir, 'archive_split.csv'));
save(fullfile(workDir, 'results.mat'), 'cv', 'external', 'fold', 'metrics', ...
    'cvMatrix', 'externalMatrix', 'similarityThreshold', 'archiveSplit');

fprintf('MATLAB %s | seed 24012561 (twister) | %d grouped folds\n', version('-release'), foldCount);
fprintf('Original training documents: %d (24 normal, 24 spam)\n', height(rawMail));
fprintf('Unique training documents: %d (24 normal, 15 spam)\n', height(mail));
fprintf('Validation groups: %d normal, %d spam, Jaccard threshold %.2f\n', ...
    numel(unique(mail.Group(mail.Class == 1))), numel(unique(mail.Group(mail.Class == 2))), similarityThreshold);
fprintf('Full-training vocabulary: %d; normal/spam token totals: %d / %d\n', ...
    numel(fullModel.Vocabulary), sum(fullModel.Counts(1, :)), sum(fullModel.Counts(2, :)));
disp(fold);
fprintf('Cross-validation confusion matrix (normal, spam; true rows):\n');
disp(cvMatrix);
disp(metrics);
fprintf('Misclassified validation emails:\n');
disp(errors);
fprintf('Provided test messages after training on all 39 unique training emails:\n');
disp(external);
disp(externalMatrix);

makeFigure(cv, cvMatrix, metrics, classNames, figureDir);
end

function mail = readTrainingMail(mailRoot, classNames)
files = strings(0, 1);
labels = zeros(0, 1);
for c = 1:numel(classNames)
    folder = fullfile(mailRoot, 'Training', classNames(c));
    entries = dir(fullfile(folder, '*.txt'));
    [~, order] = sort(str2double(erase(string({entries.name}), '.txt')));
    orderedNames = string({entries(order).name}).';
    files = [files; "Training/" + classNames(c) + "/" + orderedNames]; %#ok<AGROW>
    labels = [labels; repmat(c, numel(entries), 1)]; %#ok<AGROW>
end
mail = table(files, labels, readTokens(mailRoot, files), ...
    'VariableNames', {'File', 'Class', 'Tokens'});
mail.Key = cellfun(@(words) join(words, ' '), mail.Tokens);
end

function tokens = readTokens(mailRoot, files)
tokens = cell(numel(files), 1);
for i = 1:numel(files)
    text = fileread(fullfile(mailRoot, files(i)), 'Encoding', 'UTF-8');
    tokens{i} = string(regexp(lower(text), '[a-z0-9]+(?:''[a-z0-9]+)?', 'match'));
    assert(~isempty(tokens{i}), 'Empty token sequence in %s', files(i));
end
end

function mail = uniqueMail(mail)
[~, representative, group] = unique(mail.Key, 'stable');
assert(all(mail.Class == mail.Class(representative(group))), 'Duplicate mail has inconsistent labels.');
mail = mail(representative, :);
end

function [fold, group, similarity] = assignFolds(mail, foldCount, threshold)
wordSets = cellfun(@unique, mail.Tokens, 'UniformOutput', false);
similarity = eye(height(mail));
for i = 2:height(mail)
    for j = 1:i-1
        a = wordSets{i};
        b = wordSets{j};
        common = nnz(ismember(a, b));
        similarity(i, j) = common / (numel(a) + numel(b) - common);
        similarity(j, i) = similarity(i, j);
    end
end
adjacent = similarity >= threshold;
adjacent(1:height(mail)+1:end) = false;
group = conncomp(graph(adjacent)).';
fold = zeros(height(mail), 1);
for c = 1:2
    classes = mail.Class == c;
    groups = unique(group(classes));
    assert(~any(ismember(group(~classes), groups)), 'Similar mail has inconsistent labels.');
    groups = groups(randperm(numel(groups)));
    sizes = arrayfun(@(id) nnz(group == id), groups);
    [~, order] = sort(sizes, 'descend');
    foldLoads = zeros(foldCount, 1);
    for j = order.'
        [~, k] = min(foldLoads);
        fold(group == groups(j)) = k;
        foldLoads(k) = foldLoads(k) + sizes(j);
    end
end
end

function model = fitModel(mail)
model.Vocabulary = unique([mail.Tokens{:}]);
v = numel(model.Vocabulary);
model.Counts = zeros(2, v);
model.LogPrior = zeros(2, 1);
for c = 1:2
    selected = mail.Class == c;
    words = [mail.Tokens{selected}];
    [~, termIndex] = ismember(words, model.Vocabulary);
    model.Counts(c, :) = accumarray(termIndex(:), 1, [v, 1]).';
    model.LogPrior(c) = log(nnz(selected) / height(mail));
end
model.LogWord = log((model.Counts + 1) ./ (sum(model.Counts, 2) + v));
assert(all(abs(sum(exp(model.LogWord), 2) - 1) < 1e-12));
end

function result = initializeResults(mail, classNames)
n = height(mail);
result = table(mail.File, mail.Fold, mail.Group, reshape(classNames(mail.Class), [], 1), ...
    strings(n, 1), zeros(n, 1), zeros(n, 1), zeros(n, 1), zeros(n, 1), strings(n, 1), ...
    'VariableNames', {'File', 'Fold', 'Group', 'TrueLabel', 'Prediction', 'Tokens', ...
    'KnownTokens', 'UnknownTokens', 'SpamLogOdds', 'TopPredictedTerms'});
end

function result = scoreModel(model, mail, classNames)
result = initializeResults(mail, classNames);
for i = 1:height(mail)
    words = mail.Tokens{i};
    [known, index] = ismember(words, model.Vocabulary);
    [terms, ~, termGroup] = unique(index(known));
    frequency = zeros(numel(terms), 1);
    if ~isempty(terms)
        frequency = accumarray(termGroup(:), 1, [numel(terms), 1]);
    end
    scores = model.LogPrior + model.LogWord(:, terms) * frequency;
    [~, best] = max(scores);
    contributions = (model.LogWord(best, terms) - model.LogWord(3-best, terms)).' .* frequency;
    [sorted, order] = sort(contributions, 'descend');
    take = 1:min(5, nnz(sorted > 0));
    if ~isempty(take)
        wordLabels = reshape(model.Vocabulary(terms(order(take))), [], 1);
        labels = compose('%s=%+.2f', wordLabels, sorted(take));
        result.TopPredictedTerms(i) = join(labels, '; ');
    end
    result.Prediction(i) = classNames(best);
    result.Tokens(i) = numel(words);
    result.KnownTokens(i) = nnz(known);
    result.UnknownTokens(i) = nnz(~known);
    result.SpamLogOdds(i) = scores(2) - scores(1);
end
end

function matrix = countPredictions(result, classNames)
[hasTrue, actual] = ismember(result.TrueLabel, classNames);
[hasPrediction, predicted] = ismember(result.Prediction, classNames);
assert(all(hasTrue & hasPrediction));
matrix = accumarray([actual, predicted], 1, [2, 2]);
end

function metrics = summarizeMetrics(matrix)
tn = matrix(1, 1); fp = matrix(1, 2);
fn = matrix(2, 1); tp = matrix(2, 2);
accuracy = (tn + tp) / sum(matrix, 'all');
precision = tp / (tp + fp);
recall = tp / (tp + fn);
specificity = tn / (tn + fp);
f1 = 2 * tp / (2 * tp + fp + fn);
metrics = table(accuracy, precision, recall, specificity, f1, ...
    'VariableNames', {'Accuracy', 'SpamPrecision', 'SpamRecall', 'NormalRecall', 'SpamF1'});
end

function makeFigure(cv, matrix, metrics, classNames, figureDir)
blue = [0.06, 0.29, 0.53];
orange = [0.77, 0.31, 0.11];
fig = figure('Visible', 'off', 'Color', 'w', 'Position', [80 80 1120 480]);
layout = tiledlayout(fig, 1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
ax = nexttile(layout);
hold(ax, 'on');
axis(ax, 'image');
set(ax, 'YDir', 'reverse', 'XLim', [0.5 2.5], 'YLim', [0.5 2.5]);
percent = 100 * matrix ./ sum(matrix, 2);
maxCount = max(matrix, [], 'all');
for i = 1:2
    for j = 1:2
        value = matrix(i, j);
        level = value / maxCount;
        fillColor = (1-level) * [0.96, 0.98, 1.00] + level * blue;
        patch(ax, j+[-0.5 0.5 0.5 -0.5], i+[-0.5 -0.5 0.5 0.5], ...
            fillColor, 'EdgeColor', 'none');
        ink = [0.12, 0.17, 0.23];
        if level > 0.6, ink = [1, 1, 1]; end
        text(ax, j, i-0.055, string(value), 'FontSize', 27, 'FontWeight', 'bold', ...
            'Color', ink, 'HorizontalAlignment', 'center');
        text(ax, j, i+0.13, compose('%.1f%%', percent(i, j)), 'FontSize', 13, ...
            'Color', ink, 'HorizontalAlignment', 'center');
    end
end
set(ax, 'XTick', 1:2, 'YTick', 1:2, 'XTickLabel', classNames, 'YTickLabel', classNames, ...
    'TickLength', [0 0], 'FontSize', 12, 'Layer', 'top', 'Box', 'on');
xlabel(ax, 'Predicted class'); ylabel(ax, 'True class');
title(ax, compose('(a) Confusion matrix  |  %.1f%% accuracy', 100*metrics.Accuracy), 'FontSize', 14);

ax = nexttile(layout);
hold(ax, 'on');
normal = sort(cv.SpamLogOdds(cv.TrueLabel == "normal"));
spam = sort(cv.SpamLogOdds(cv.TrueLabel == "spam"));
normalRows = 1:numel(normal);
spamRows = numel(normal)+1:height(cv);
normalPlot = scatter(ax, normal, normalRows, 32, blue, 'filled');
spamPlot = scatter(ax, spam, spamRows, 32, orange, 'filled');
wrong = [normal > 0; spam <= 0];
allScores = [normal; spam];
wrongPlot = scatter(ax, allScores(wrong), find(wrong), 96, [0.16 0.16 0.17], ...
    'o', 'LineWidth', 1.15);
xline(ax, 0, '--', 'LineWidth', 1.15, 'Color', [0.24 0.26 0.30]);
yline(ax, numel(normal)+0.5, ':', 'Color', [0.55 0.60 0.66]);
ylim(ax, [0.2, height(cv)+0.8]);
set(ax, 'FontSize', 12, 'YTick', [mean(normalRows), mean(spamRows)], ...
    'YTickLabel', {'normal','spam'}, 'XGrid', 'on', 'GridAlpha', 0.16);
ylabel(ax, 'True class'); xlabel(ax, 'Log posterior odds (spam / normal)');
title(ax, '(b) Out-of-fold prediction scores', 'FontSize', 14);
legend(ax, [normalPlot, spamPlot, wrongPlot], {'Normal','Spam','Misclassified'}, ...
    'Location', 'northwest', 'Box', 'off', 'FontSize', 10);
exportgraphics(layout, fullfile(figureDir, 'ch7_bayes_validation.pdf'), 'ContentType', 'vector');
exportgraphics(layout, fullfile(figureDir, 'ch7_bayes_validation.png'), 'Resolution', 220);
close(fig);
end
