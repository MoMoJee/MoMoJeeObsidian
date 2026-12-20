saved = load(fullfile('.work','ch4','tree_session.mat'),'SessionData');
appData = saved.SessionData;
partition = appData.SupervisedProblem.ValidationPartition.CVPartition;
labels = appData.SupervisedProblem.TrainingDataset.ResponseVector.OriginalData;
for i = 1:numel(appData.ModelList)
    model = appData.ModelList{i};
    result = model.RawValidationResult;
    predicted = result.Prediction.PredictedResponse.OriginalData;
    disp(model.ModelSpecification.MaxNumSplits);
    disp(confusionmat(labels,predicted));
    disp(model.DerivedMetrics);
end
save(fullfile('.work','ch4','app_partition.mat'),'partition');
