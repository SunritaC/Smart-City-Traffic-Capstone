# Part 3 — Traffic Machine Learning and Deployment

In Part 3 of my capstone, I used historical traffic observations from the I-94 corridor to compare prediction models, identify recurring traffic patterns, and recommend lower-traffic departure windows. I also simulated serving a trained model and checked how changes in incoming data and prediction error could trigger alerts.

## How this builds on Parts 1 and 2

In Part 1, I used SQL and Power BI to explore how traffic varied by time of day and weather. In Part 2, I built a Python pipeline that produced one record per observed hour and added calendar, time and weather features. That pipeline also included a command that recommends a departure window based on recorded traffic averages.

I used the cleaned Part 2 dataset as the common input for Part 3. For tasks that evaluate predictions or recommendations, I kept the data in chronological order so the results show how a method performed on later observations. Keep this folder alongside `Part2_python/` in the repository so the notebooks can access the shared CSV. [Part 2 cleaned dataset](../Part2_python/data/processed/Metro_Interstate_Clean.csv)

## Submission files

| Task | Notebook | Results |
|---|---|---|
| 1. Supervised machine learning | [Regression and risk classification](notebooks/Task_1_Supervised_Machine_Learning_Models_final.ipynb) | [Metrics and interpretation](models/Part3_task1_SupervisedMLresults/) |
| 2. Unsupervised machine learning | [Clustering and association rules](notebooks/Task_2_Unsupervised_Machine_Learning_Models_final.ipynb) | [Cluster profiles and rules](models/Part3_task2_UnsupervisedMLresults/) |
| 3. Deep learning and explainability | [LSTM and grouped SHAP](notebooks/Task3_DeepLearningResults.ipynb) | [Forecasts, checkpoint, and SHAP results](models/Part3_task3_DeepLearningResults/) |
| 4. Advanced AI technique | [MLflow tracking and model versioning](notebooks/Task4_Advanced_AI_Technique_Final.ipynb) | [Task 4 demonstration export](mlflow/task4_mlflow/) |
| 5. Recommendation system | [Departure-window recommender](notebooks/Task5_Traffic_Recommendation_System_Final.ipynb) | [Recommendations and 2018 evaluation](recommendation_system/) |
| 6. MLOps and deployment simulation | [Deployment and monitoring](notebooks/Task6_MLOps_and_Deployment_Simulation_Final.ipynb) | [API and saved model](deployments/), [MLflow tracking](mlflow/task6_evidence/part3_task6_uc_7314k/), and [monitoring results](monitoring/) |
| 7. Responsible and sustainable AI | [Task 7 report (PDF)](Task_7_Responsible_and_Sustainable_AI.pdf) | Coverage, proxy-label risks, governance and computing trade-offs |

## What I did and what I learned

### Task 1 — Supervised machine learning

I trained models on observations through 2017 and tested them on 2018 data. Gradient boosting predicted hourly traffic volume with a mean absolute error (MAE) of **229.37 vehicles per hour** and an R² of **0.9635**. For classification, random forest achieved the highest F1 score at the 0.50 threshold (**0.9286**), while logistic regression achieved the highest average precision (**0.9247**). The comparison taught me that the preferred classifier can depend on how its predictions will be used.

The classification label represents hours with both high congestion and adverse weather. I calculated the congestion quartiles using the training data and applied those cutoffs to both periods. The dataset contains no recorded accident outcomes, so the classifier scores measure how well the models recover the proxy label.

### Task 2 — Unsupervised machine learning

I compared several K-means solutions and selected six clusters, which gave the highest silhouette score among the options tested (**0.419**). I used association rules to describe how traffic levels occurred alongside time of day, day type and weather. For example, **90.8%** of cloudy weekend overnight hours fell in the low-traffic band, compared with **89.6%** for weekend overnight hours across all weather. Checking the broader group helped me see how much of the pattern was already present before adding the weather filter.

### Task 3 — Deep learning and explainability

I trained an LSTM to predict the next hour from the previous 24 consecutive traffic readings. I skipped sequences that crossed missing hours and used October–December 2017 to guide early stopping. On **6,247** eligible 2018 test hours, the LSTM achieved an MAE of **206.42 vehicles per hour**, below both the last-hour and same-hour-yesterday baselines. Grouped SHAP showed that the four most recent hours had the largest average contribution in magnitude across the 24 forecasts I explained.

### Task 4 — MLflow experiment tracking

I used MLflow to record the settings, metrics and registered versions for four models. I exported the fitted models and checked that reloaded copies reproduced predictions on sample inputs. This gave me a way to trace the model served in Task 6 back to its recorded training run.

### Task 5 — Travel recommendations

I extended the Part 2 recommendation command by ranking one-hour departure windows using estimated traffic and showing the recorded averages alongside the estimates. I fitted the model through 2016, ranked candidate windows using 2017 observations, and evaluated the recommendations using 2018 data. The recommended window had the lowest eligible observed average in **all four scenarios tested**. The rainy-weekday window was supported by **20 matching 2018 observations**, so I interpret that result with more caution. The dataset covers one corridor, so the recommendation is about when to travel on I-94.

### Task 6 — Deployment and monitoring

I loaded gradient boosting v2 from Task 4 and served a test prediction through a local FastAPI app. I tested both a valid request and an invalid input. I monitored incoming feature distributions and checked the model's monthly error when observed traffic counts were available. The actual 2018 batch passed the feature-drift check, the simulated morning-only batch triggered an hour-distribution alert, and January and April exceeded the monthly error threshold. This showed me why I need to check both the data going into the model and the accuracy of its predictions.

### Task 7 — Responsible and sustainable AI

I used findings from Tasks 1–6 to assess where the traffic models and recommendations could be useful and where more evidence is needed. My report discusses gaps in coverage, limitations of the congestion-and-weather proxy, differences in performance across conditions, and the oversight and computing resources that operational use would require. [Task 7 report (PDF)](Task_7_Responsible_and_Sustainable_AI.pdf)

## How the Part 3 Tasks Work Together

I used the cleaned hourly I-94 dataset from Part 2 as the common input for Part 3. In Task 1, I compared models for hourly traffic prediction and for a congestion-and-weather risk proxy. In Task 2, I used clustering and association rules to identify patterns across time of day, day type and weather. These patterns helped me interpret the departure windows I evaluated in Task 5.

In Task 3, I evaluated a separate forecasting approach. The LSTM predicted the next hour from the previous 24 consecutive traffic readings. I used grouped SHAP to explain which parts of that history contributed most to the sampled forecasts. This showed how recent traffic could support a short-term forecast and how I could explain an individual prediction.

In Task 5, I extended the Part 2 recommendation command by fitting a separate gradient boosting model through 2016, ranking one-hour departure windows using 2017 observations, and evaluating the recommendations on 2018 data. This turned the traffic analysis into practical guidance about when to travel on I-94. [Recommendation evaluation](recommendation_system/recommendation_holdout_check.csv)

Tasks 4 and 6 show how a trained model moves from evaluation to a deployment simulation. I used MLflow to record settings, metrics and model versions. Task 6 loaded the specific gradient boosting version from the matching Task 4 archive, tested it through a local API, and monitored input drift and monthly prediction error. I could trace the served prediction to its training run and see which conditions triggered alerts. [Deployment and monitoring evidence](deployments/evidence/task6_results_summary.md)

In Task 7, I drew on these results to discuss the limits of the data and proxy labels, the oversight needed for operational use, and the computing trade-offs involved. [Responsible AI report](Task_7_Responsible_and_Sustainable_AI.pdf)

## Reproduce Task 6

The submitted notebook uses two files from `notebooks/InputFilesForTask6/`. The CSV provides the historical traffic observations. The MLflow archive supplies the fitted model and tracking records. Keep the archive compressed because the notebook extracts it during setup.

- [Part 2 cleaned traffic CSV](notebooks/InputFilesForTask6/Metro_Interstate_Clean.csv)
- [Task 4 MLflow archive used by Task 6](notebooks/InputFilesForTask6/part3_task4_mlflow_5dj4ib04.zip)

**In Colab**, open the [Task 6 notebook](notebooks/Task6_MLOps_and_Deployment_Simulation_Final.ipynb) and run the setup cell. When the file picker opens, select both files together. Once the setup cell logs the two input paths, run the remaining cells.

**Locally**, use a Python environment compatible with the exported model. Start with `notebooks/InputFilesForTask6/` as the notebook kernel's working directory, or set `TRAFFIC_CLEAN_CSV` and `TASK4_ZIP` to the full paths of the two files before running the setup cell.

I generated the saved outputs locally on Windows using gradient boosting v2 from training run `5ae076c6af764100b21745ee7e77de9a`. The archive linked above contains that run. The separate `mlflow/task4_mlflow/` folder documents another execution of Task 4. [Task 6 evidence summary](deployments/evidence/task6_results_summary.md)
