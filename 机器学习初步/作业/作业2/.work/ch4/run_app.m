try
    diary(fullfile(fileparts(mfilename('fullpath')),'app.log'));
    load fisheriris meas species
    predictors = {'PetalLength','PetalWidth'};
    irisTable = array2table(meas(:,3:4),'VariableNames',predictors);
    irisTable.Species = categorical(species);
    classificationLearner;
    app = getappdata(groot,'ClassificationLearnerAppHandle');
    t = tic;
    while ~app.isReady() && toc(t) < 45, pause(0.2); end
    assert(app.isReady());
    app.ToolGroup.setPosition([100 80 1140 770]);
    session = app.Session;
    factory = mlearnapp.internal.model.SessionFactory();
    builder = factory.createSupervisedProblemBuilder(session.ValidationPartitionFactory);
    builder.Dataset = mlearnapp.internal.model.TableDataset('irisTable',irisTable,predictors,{'Species'},{'Species'},(1:150)');
    builder.DatasetSpecification = mlearnapp.internal.model.DatasetSpecification('irisTable',predictors,[false false], ...
        {'Species'},false,false,containers.Map(),false,false,mlearnapp.internal.codegen.MCodeFactory());
    builder.ValidationSpecification = mlearnapp.internal.model.validators.CrossValidationSpecification(5);
    rng(24012561,'twister');
    session.initializeSessionWithProblem(builder.build());
    fprintf('App session initialized\n');
    coarse = mlearnapp.internal.config.gallery.GalleryEntrySimpleTree();
    fine = mlearnapp.internal.config.gallery.GalleryEntryComplexTree();
    session.DisplayedModel.ModelSpecification = coarse.createSpec([]);
    session.EditableModel.createNewModelWithDefaultSpec(fine.createSpec([]));
    session.trainAllDraftModels();
    t = tic;
    while session.ModelList.getNumberOfTrainedModels()<2 && toc(t)<60, pause(0.2); end
    fprintf('App trained models: %d\n',session.ModelList.getNumberOfTrainedModels());
    disp(session.ModelList.getAllModelStatus());
    model = session.DisplayedModel;
    disp(model);
    session.openPlot('ValidationConfusionMatrixPlot',model.ModelNumber);
    session.SessionSaveLoadController.saveSessionToFile(fullfile(fileparts(mfilename('fullpath')),'tree_session.mat'));
catch err
    disp(getReport(err,'extended','hyperlinks','off'));
end
diary off


