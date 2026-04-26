import pandas as pd

# -------------------------------------------------------
# 1. LOAD DATASETS
# -------------------------------------------------------

mh_path = "SM Cleaned Data MH Aggregated.csv"
br_path = "SM Cleaned Data BR Aggregated.csv"

df_mh = pd.read_csv(mh_path)
df_br = pd.read_csv(br_path)

# -------------------------------------------------------
# 2. DATA CLEANING FUNCTION
# -------------------------------------------------------

def preprocess_dataset(df, region_name):

    # Remove duplicates
    df = df.drop_duplicates()

    # Convert date
    df['Date'] = pd.to_datetime(df['Date'])

    # Remove zero or negative consumption
    df = df[df['t_kWh'] > 0]

    # ---------------------------------------------------
    # FEATURE ENGINEERING
    # ---------------------------------------------------

    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Day'] = df['Date'].dt.day
    df['Weekday'] = df['Date'].dt.day_name()

    # ---------------------------------------------------
    # CALCULATE AVERAGE METER USAGE
    # ---------------------------------------------------

    avg_usage = df.groupby('meter')['t_kWh'].mean()
    df['avg_meter_usage'] = df['meter'].map(avg_usage)

    # ---------------------------------------------------
    # RULE BASED ANOMALY DETECTION
    # ---------------------------------------------------

    df['Anomaly'] = df['t_kWh'] < (0.5 * df['avg_meter_usage'])
    df['Anomaly'] = df['Anomaly'].map({True: "Abnormal", False: "Normal"})

    # Add region column
    df['Region'] = region_name

    return df


# -------------------------------------------------------
# 3. APPLY PREPROCESSING
# -------------------------------------------------------

df_mh = preprocess_dataset(df_mh, "MH")
df_br = preprocess_dataset(df_br, "BR")

# -------------------------------------------------------
# 4. COMBINE BOTH DATASETS
# -------------------------------------------------------

combined_df = pd.concat([df_mh, df_br], ignore_index=True)

# -------------------------------------------------------
# 5. MONTH NAMES
# -------------------------------------------------------

month_names = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
combined_df['Month_Name'] = combined_df['Month'].apply(lambda x: month_names[x-1])

# -------------------------------------------------------
# 6. CREATE BI AGGREGATED DATA
# -------------------------------------------------------

# Monthly consumption per region
monthly_consumption = (
    combined_df.groupby(['Region','Year','Month','Month_Name'])['t_kWh']
    .sum()
    .reset_index()
)

# Average monthly consumption
avg_monthly_consumption = (
    combined_df.groupby(['Region','Month','Month_Name'])['t_kWh']
    .mean()
    .reset_index()
)

# Anomaly summary
anomaly_summary = (
    combined_df.groupby(['Region','Anomaly'])
    .size()
    .reset_index(name='Count')
)

# Meter level anomaly count
meter_anomaly = (
    combined_df[combined_df['Anomaly']=="Abnormal"]
    .groupby(['Region','meter'])
    .size()
    .reset_index(name='Abnormal_Count')
)

# -------------------------------------------------------
# 7. EXPORT FILES FOR POWER BI
# -------------------------------------------------------

combined_df.to_csv("electricity_full_dataset.csv", index=False)

monthly_consumption.to_csv("monthly_consumption.csv", index=False)

avg_monthly_consumption.to_csv("avg_monthly_consumption.csv", index=False)

anomaly_summary.to_csv("anomaly_summary.csv", index=False)

meter_anomaly.to_csv("meter_anomaly.csv", index=False)

print("All datasets exported successfully for Power BI")