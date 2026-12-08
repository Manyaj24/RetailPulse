
import pandas as pd
import numpy as np


def generate_explanation(metric, direction):
    explanations = {
        "Revenue": {
            "Spike": "Revenue increased significantly compared with its recent baseline.",
            "Drop": "Revenue decreased significantly compared with its recent baseline."
        },
        "Orders": {
            "Spike": "Order volume increased unusually, indicating higher customer purchases.",
            "Drop": "Order volume decreased unusually, indicating a possible decline in purchases."
        },
        "Traffic": {
            "Spike": "Website traffic increased significantly compared with its recent baseline.",
            "Drop": "Website traffic decreased unusually, indicating a possible decline in visitors."
        },
        "Conversion_Rate": {
            "Spike": "A higher proportion of visitors are converting into orders.",
            "Drop": "A smaller proportion of visitors are converting into orders."
        },
        "Marketing_Cost": {
            "Spike": "Marketing expenditure increased unusually and may need review.",
            "Drop": "Marketing expenditure decreased significantly compared with its recent baseline."
        },
        "Refunds": {
            "Spike": "Refund amounts increased unusually and may indicate customer or product issues.",
            "Drop": "Refund amounts decreased significantly compared with their recent baseline."
        }
    }

    return explanations.get(metric, {}).get(
        direction,
        "Unusual change detected. Further investigation is recommended."
    )


def detect_anomalies(df, window=14, z_threshold=2.5):
    """
    Detect unusual business metric values using
    rolling averages and Z-score analysis.
    """

    df = df.copy()
    df["Date"] = pd.to_datetime(df["Date"])

    metrics = [
        "Revenue",
        "Orders",
        "Traffic",
        "Conversion_Rate",
        "Marketing_Cost",
        "Refunds"
    ]

    results = []

    for metric in metrics:

        rolling_mean = (
            df[metric]
            .shift(1)
            .rolling(window=window, min_periods=7)
            .mean()
        )

        rolling_std = (
            df[metric]
            .shift(1)
            .rolling(window=window, min_periods=7)
            .std()
        )

        z_score = (
            (df[metric] - rolling_mean) /
            rolling_std.replace(0, np.nan)
        )

        for i in range(len(df)):

            if pd.isna(z_score.iloc[i]):
                continue

            if abs(z_score.iloc[i]) >= z_threshold:

                direction = (
                    "Spike" if z_score.iloc[i] > 0 else "Drop"
                )

                severity = (
                    "High" if abs(z_score.iloc[i]) >= 3.5
                    else "Medium"
                )

                results.append({
                    "Date": df["Date"].iloc[i],
                    "Metric": metric,
                    "Actual Value": round(df[metric].iloc[i], 2),
                    "Expected Value": round(rolling_mean.iloc[i], 2),
                    "Z-Score": round(z_score.iloc[i], 2),
                    "Direction": direction,
                    "Severity": severity,
                    "Explanation": generate_explanation(metric, direction)
                })

    anomalies = pd.DataFrame(results)

    return anomalies
