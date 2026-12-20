function results = chapter4_tree(mode)
%CHAPTER4_TREE Reproduce the decision-tree results for the recorded app session.
% Run chapter4_tree('app') to open the trained session in Classification Learner.
root = fileparts(mfilename('fullpath'));
sessionFile = fullfile(root,'.work','ch4','tree_session.mat');
if nargin && strcmp(mode,'app')
    classificationLearner(sessionFile);
    return
end
saved = load(sessionFile,'SessionData');
appData = saved.SessionData;
dataset = appData.SupervisedProblem.TrainingDataset;
truth = dataset.ResponseVector.OriginalData;
classes = categorical(categories(truth));
X = dataset.PredictorTable;
for k = 1:numel(appData.ModelList)
    model = appData.ModelList{k};
    settings = model.ModelSpecification;
    prediction = model.RawValidationResult.Prediction.PredictedResponse.OriginalData;
    matrix = confusionmat(truth,prediction,'Order',classes);
    tree = fitctree(X,truth,'MaxNumSplits',settings.MaxNumSplits, ...
        'SplitCriterion',lower(settings.SplitCriterion),'ClassNames',classes);
    results(k).maxSplits = settings.MaxNumSplits;
    results(k).actualSplits = nnz(tree.IsBranchNode);
    results(k).trainingCorrect = nnz(resubPredict(tree)==truth);
    results(k).validationCorrect = trace(matrix);
    results(k).matrix = matrix;
    fprintf('Max splits %d | fitted splits %d | training %d/%d | app validation %d/%d\n', ...
        results(k).maxSplits,results(k).actualSplits,results(k).trainingCorrect,numel(truth), ...
        results(k).validationCorrect,numel(truth));
    disp(matrix);
end
end
