# Electricity Consumption Analysis & Anomaly Detection

## Overview

This project analyzes electricity consumption data from multiple regions using Python for preprocessing and Power BI for visualization. It includes data cleaning, feature engineering, anomaly detection, and preparation of aggregated datasets for business intelligence analysis.

---

## Key Features

* Data cleaning and preprocessing using Pandas
* Feature engineering (Year, Month, Day, Weekday)
* Region-wise dataset integration
* Rule-based anomaly detection
* Aggregated datasets for BI analysis
* Integration with Power BI dashboard

---

## Data Pipeline

1. Load datasets from multiple regions
2. Remove duplicates and invalid records
3. Convert and process date fields
4. Perform feature engineering
5. Compute average meter usage
6. Detect anomalies based on consumption patterns
7. Aggregate data for analysis
8. Export datasets for Power BI

---

## Technologies Used

* Python
* Pandas
* Power BI

---

## Input Data

Two datasets are used:

* SM Cleaned Data MH Aggregated.csv
* SM Cleaned Data BR Aggregated.csv

Expected columns:

* Date
* meter
* t_kWh

---

## Output Files

The pipeline generates the following files:

* electricity_full_dataset.csv
* monthly_consumption.csv
* avg_monthly_consumption.csv
* anomaly_summary.csv
* meter_anomaly.csv

---

## How to Run

1. Install dependencies:

```id="q7z0k1"
pip install -r requirements.txt
```

2. Run the script:

```id="k8z2l9"
python preprocessing.py
```

---

## Key Insights

* Identifies peak electricity consumption patterns
* Compares usage across regions
* Detects abnormal consumption behavior
* Highlights high-usage meters

---

## Dashboard

The processed data is visualized using Power BI.



---

## Author

Jershom
M.Tech Data Science
