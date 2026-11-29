# Task 4 MLflow experiment tracking

MLflow was selected to connect model comparisons, reproducibility and versioned handoff for Task 6. We fitted four Task 1 models, logged metrics on the same 2018 holdout, and verified that saved models reload.

Lowest regression MAE: Gradient boosting, 229.37 vehicles per hour (R-squared 0.9635). Highest proxy average precision: Logistic regression, 0.9247. The model version table links these results to run IDs and portable model paths.

Results apply to this corridor and holdout. The label is a constructed risk proxy. MLflow records the process; data validation, deployment and drift monitoring are separate tasks.