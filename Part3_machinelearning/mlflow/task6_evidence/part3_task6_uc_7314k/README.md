# Task 6 Deployment Simulation

From the extracted Task 6 folder:

1. Install dependencies with python -m pip install -r requirements.txt.
2. Run python -m uvicorn app:app --host 127.0.0.1 --port 8000.
3. Open http://127.0.0.1:8000/docs in your browser and use the request from api_test.json.

model/ contains the trusted Task 4 model used by this API. The deployment_metadata.json
file gives its version, training run and expected features. Always load model artifacts
from a trusted source.

model_versions_and_metrics.csv and training_mlflow_runs.csv document Task 4.
drift_monitoring.csv, monitoring_mlflow_runs.csv and run.log document Task 6.
The MLflow logs are stored in mlflow.db, with exported run tables alongside it.
monthly_prediction_errors.csv flags months above 1.25 times the Task 4 holdout MAE.
The SQLite store contains both experiments. Some artifact locations point into the
original Colab runtime. Use the exported CSVs and model/ for portable review.

A PSI of at least 0.25 on any monitored feature gives ALERT. Review the flagged
distribution, sample size and data quality before deciding whether to retrain.
The historical 2018 evaluation and the simulated batch are separate scenarios.
