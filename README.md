# Smart City Traffic Intelligence

This capstone examines how historical traffic observations from the I-94 corridor can support traffic analysis, short-term forecasting and departure-time recommendations. The project proceeds from exploratory analysis in SQLite and Power BI to reproducible data preparation in Python, followed by model evaluation, explainability and a deployment simulation.

## Repository guide

| Part | Scope | Key deliverables |
|---|---|---|
| **1. Traffic data analytics** | Used SQLite, descriptive statistics, correlation and probability to investigate traffic patterns. Built an interactive Power BI dashboard to present the findings. | [Part 1 README](Part1_data_analytics/README.md) · [Insights report](Part1_data_analytics/insight_report/Part1_Insights_Report.pdf) · [Power BI dashboard](Part1_data_analytics/powerbi/PowerBI.pbix) |
| **2. Python pipeline and mini-application** | Validated and cleaned the source data, engineered time and weather features, created figures, and built a command-line tool for traffic queries and travel suggestions. | [Part 2 README](Part2_python/README.md) · [Methodology and findings](Part2_python/Part2_Methodology_and_Findings.pdf) · [Notebook](Part2_python/Part2_Metro_Interstate.ipynb) |
| **3. Machine learning and deployment simulation** | Compared supervised models, identified recurring patterns, explained LSTM forecasts, built a departure-time recommender, and simulated deployment and monitoring. | [Part 3 README](Part3_machinelearning/README.md) · [Notebooks](Part3_machinelearning/notebooks/) · [Responsible and sustainable AI report](Part3_machinelearning/Task_7_Responsible_and_Sustainable_AI.pdf) |

## Analytical workflow and integration

**Part 1 establishes the analytical baseline.** The source dataset contains **48,204 rows** representing **40,575 observed hours**. The analysis examines variation by hour, calendar period and weather. Comparing annual totals with mean traffic per observed hour shows how incomplete coverage can affect year-to-year comparisons.

**Part 2 produces the shared hourly dataset.** The Python pipeline retains one record per observed hour and saves a baseline before replacing flagged readings. Selected Part 1 results are reproduced from that baseline. The pipeline then creates time, calendar and weather features for modelling. Its command-line application also provides a historical-average approach to ranking departure windows. [Cleaned hourly dataset](Part2_python/data/processed/Metro_Interstate_Clean.csv)

**Part 3 evaluates models and applies them to mobility decisions.** Supervised learning estimates hourly traffic volume and predicts a congestion-and-weather proxy. Clustering and association rules describe recurring traffic conditions. An LSTM provides a separate one-hour-ahead forecast, with grouped SHAP used to explain sampled predictions. The recommender extends the Part 2 command by ranking departure windows using model estimates and evaluating those choices against observed traffic in 2018.

**The deployment simulation connects model training to monitoring.** MLflow records the training runs, evaluation metrics and model versions. The simulation loads a specific gradient boosting version, tests it through a local FastAPI application, and evaluates feature drift and monthly prediction error. The associated report discusses coverage, proxy-label risks, oversight and computing trade-offs. [Deployment and monitoring evidence](Part3_machinelearning/deployments/evidence/task6_results_summary.md)

## How to review or reproduce the work

1. Read the Part 1 insights report and open the dashboard in Power BI Desktop to review the original analysis.
2. Follow the Part 2 README to rebuild the cleaned dataset and run the command-line examples. The saved CSV, figures and pipeline log are available in the Part 2 folder.
3. Use the Part 3 README to find each notebook and its saved outputs. Follow its **Reproduce Task 6** section for the exact CSV and model archive used by the submitted notebook.

## Scope and limitations

The dataset covers one I-94 corridor and includes gaps in the historical record. The recommendations concern departure timing on that corridor. The classification results describe a proxy based on congestion and weather because the dataset contains no verified accident outcomes. Operational use would require validation against recent local observations and a review of performance across traffic and weather conditions.
