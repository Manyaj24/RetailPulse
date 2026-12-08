
import pandas as pd
from utils.anomaly_detector import detect_anomalies

# Load dataset
df = pd.read_csv("data/business_metrics.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Exclude the event labels from anomaly detection
detection_data = df.drop(columns=["Injected_Event"])
anomalies = detect_anomalies(detection_data)

# Keep only rows containing actual injected event labels
expected_events = df[
    df["Injected_Event"].notna() &
    (df["Injected_Event"] != "None")
]

event_metrics = {
    "Traffic Spike": "Traffic",
    "Traffic Drop": "Traffic",
    "Conversion Rate Drop": "Conversion_Rate",
    "Refund Spike": "Refunds",
    "Marketing Cost Spike": "Marketing_Cost"
}

print("\nRETAILPULSE - ANOMALY VALIDATION")
print("=" * 65)

detected_count = 0

for _, event in expected_events.iterrows():
    event_name = event["Injected_Event"]
    expected_metric = event_metrics[event_name]

    expected_direction = (
        "Drop" if "Drop" in event_name else "Spike"
    )

    match = anomalies[
        (anomalies["Date"] == event["Date"]) &
        (anomalies["Metric"] == expected_metric) &
        (anomalies["Direction"] == expected_direction)
    ]

    if not match.empty:
        detected_count += 1
        print(f"PASS: {event['Date'].date()} | {event_name}")
    else:
        print(f"NOT DETECTED: {event['Date'].date()} | {event_name}")

print("\n" + "=" * 65)
print(f"Injected events detected: {detected_count}/{len(expected_events)}")
print(f"Total anomalies flagged: {len(anomalies)}")
print("=" * 65)

print("\nALL DETECTED ANOMALIES:")
print(anomalies.to_string(index=False))
