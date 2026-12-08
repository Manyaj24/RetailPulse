
import numpy as np
import pandas as pd

# Make generated data reproducible
np.random.seed(42)

# Generate 180 days of business data
days = 180
dates = pd.date_range(
    start="2026-01-01",
    periods=days,
    freq="D"
)

# Generate normal business activity
traffic = np.random.normal(5000, 450, days).clip(2000)

conversion_rate = np.random.normal(
    0.035, 0.004, days
).clip(0.01)

orders = (traffic * conversion_rate).round().astype(int)

average_order_value = np.random.normal(
    1200, 100, days
).clip(500)

revenue = orders * average_order_value

marketing_cost = np.random.normal(
    18000, 2500, days
).clip(5000)

refunds = revenue * np.random.normal(
    0.025, 0.005, days
).clip(0.005)


# --------------------------------------------------
# TRACK DELIBERATELY INJECTED EVENTS
# --------------------------------------------------

injected_events = np.full(days, "None", dtype=object)


# Event 1: Traffic spike (5 February)
traffic[35] *= 2.2
orders[35] = round(traffic[35] * conversion_rate[35])
injected_events[35] = "Traffic Spike"


# Event 2: Traffic drop (7 March)
traffic[65] *= 0.35
orders[65] = round(traffic[65] * conversion_rate[65])
injected_events[65] = "Traffic Drop"


# Event 3: Conversion rate drop (11 April)
conversion_rate[100] *= 0.25
orders[100] = round(traffic[100] * conversion_rate[100])
injected_events[100] = "Conversion Rate Drop"


# Event 4: Refund spike (16 May)
refunds[135] *= 4
injected_events[135] = "Refund Spike"


# Event 5: Marketing cost spike (10 June)
marketing_cost[160] *= 2.5
injected_events[160] = "Marketing Cost Spike"


# Recalculate revenue after changes
revenue = orders * average_order_value


# --------------------------------------------------
# CREATE DATASET
# --------------------------------------------------

df = pd.DataFrame({
    "Date": dates,
    "Revenue": revenue.round(2),
    "Orders": orders,
    "Traffic": traffic.round().astype(int),
    "Conversion_Rate": (orders / traffic).round(4),
    "Marketing_Cost": marketing_cost.round(2),
    "Refunds": refunds.round(2),
    "Injected_Event": injected_events
})


# --------------------------------------------------
# SAVE DATASET
# --------------------------------------------------

df.to_csv(
    "data/business_metrics.csv",
    index=False
)

print("Business dataset created successfully!")

print("\nFirst five records:")
print(df.head())

print("\nInjected events:")
print(
    df[df["Injected_Event"] != "None"][
        ["Date", "Injected_Event"]
    ].to_string(index=False)
)

print(f"\nTotal records: {len(df)}")
