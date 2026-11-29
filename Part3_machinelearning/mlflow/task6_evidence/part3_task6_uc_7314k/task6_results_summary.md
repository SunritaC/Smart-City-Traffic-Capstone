### Evidence for the Task 6 rubric

| Component | Evidence from this run |
|---|---|
| Model versioning | Gradient boosting v2, linked to training run `5ae076c6af764100b21745ee7e77de9a`. |
| MLflow tracking | The training run has 25 recorded parameters. The monitoring experiment contains 3 finished runs. |
| Deployment | The API returned **3,620.91 vehicles per hour**. The invalid cloud-cover request returned HTTP 422. |
| Monitoring | The highest monthly MAE was **318.34** in 2018-04, compared with **229.37** across the Task 4 holdout. |
| Alerting | Batches requiring review: Simulated morning-only 2018 batch. Monthly error alerts: 2018-01, 2018-04. |