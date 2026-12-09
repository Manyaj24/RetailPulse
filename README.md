
# RetailPulse – Business Metrics Intelligence & Anomaly Detection

RetailPulse is a Python-based data analytics application that processes structured datasets, identifies unusual patterns using statistical techniques, and visualises metric trends through an interactive Streamlit dashboard.

The project demonstrates practical implementation of data processing, statistical anomaly detection, data visualisation, and interactive dashboard development.

## Features

- **Interactive Dashboard:** Developed an interactive dashboard using Streamlit to display and monitor multiple metrics.
- **Data Visualisation:** Created interactive charts using Plotly to explore trends and changes across different metrics.
- **Data Processing:** Used Pandas and NumPy for data handling, transformation, and analysis.
- **Anomaly Detection:** Implemented a rolling 14-day historical baseline and Z-score analysis to identify unusual metric movements.
- **Severity Classification:** Categorised detected anomalies into High and Medium severity levels.
- **Anomaly Insights:** Displayed detected events with relevant details and explanatory information.
- **CSV Export:** Enabled users to download anomaly reports for further analysis.

## Technologies Used

- **Programming Language:** Python
- **Data Processing:** Pandas, NumPy
- **Data Visualisation:** Plotly
- **Dashboard Development:** Streamlit
- **Statistical Analysis:** Rolling Statistics, Z-score Analysis
- **Additional Tools:** Git, GitHub, VS Code

## Dataset

The project uses a synthetic dataset containing 180 days of daily records.

The dataset includes six metrics:

- Revenue
- Orders
- Website Traffic
- Conversion Rate
- Marketing Cost
- Refunds

Five artificial test anomalies were introduced into the dataset to evaluate the anomaly detection logic.

## Anomaly Detection Methodology

RetailPulse uses a statistical approach to identify unusual changes in metric values.

1. Calculates a rolling 14-day historical baseline.
2. Compares the current value against the preceding historical data.
3. Uses Z-score analysis to measure deviations from the baseline.
4. Classifies detected anomalies according to their severity.
5. Displays the results through the interactive dashboard.

## Project Structure

```text
RetailPulse/
│
├── app.py
├── anomaly_detector.py
├── data_generator.py
├── business_metrics.csv
└── test_detector.py
```



## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/ManyaJ24/RetailPulse.git
```

### 2. Navigate to the project directory

```bash
cd RetailPulse
```

### 3. Install the required dependencies

```bash
pip install streamlit pandas numpy plotly openpyxl
```

### 4. Run the application

```bash
streamlit run app.py
```


## Testing and Validation

The anomaly detection logic was tested using five deliberately injected events.

- **Injected events detected:** 5/5
- **Total anomalies flagged:** 37

These results are based on the synthetic test dataset and demonstrate the detection of the deliberately introduced test events. They do not represent real-world detection accuracy.

## Project Objective

To develop an interactive Python application that combines data processing, statistical analysis, anomaly detection, and visualisation into a single dashboard.

---

Developed as a Computer Engineering project.
