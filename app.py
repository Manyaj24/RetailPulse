
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import sys
import textwrap
import html

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="RetailPulse | Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

sys.path.append(str(Path(__file__).parent))
from utils.anomaly_detector import detect_anomalies


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #F4F6FA;
    color: #20263A;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

[data-testid="stSidebar"] {
    background-color: #171C2E;
}

[data-testid="stSidebar"] * {
    color: #E7EAF3;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] label {
    color: #B9C0D3 !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #6558D3 !important;
    border-color: #6558D3 !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] span {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] svg {
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}

h1, h2, h3 {
    color: #20263A !important;
    font-weight: 650 !important;
}

.kpi-card {
    background: #FFFFFF;
    border: 1px solid #E7EAF0;
    border-radius: 13px;
    padding: 20px 21px;
    min-height: 125px;
    box-shadow: 0 3px 12px rgba(25, 35, 60, 0.035);
}

.kpi-label {
    color: #7A8298;
    font-size: 12px;
    font-weight: 650;
    letter-spacing: 0.7px;
    text-transform: uppercase;
}

.kpi-value {
    color: #20263A;
    font-size: 27px;
    font-weight: 700;
    margin-top: 12px;
}

.kpi-description {
    color: #9299AA;
    font-size: 12px;
    margin-top: 5px;
}

.eyebrow {
    color: #777F96;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.page-subtitle {
    color: #7B8295;
    font-size: 14px;
    margin-top: -8px;
}

.status-pill {
    display: inline-block;
    background: #E6F5EF;
    color: #247653;
    padding: 7px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
}

.detail-card {
    background: #FFFFFF;
    border: 1px solid #E7EAF0;
    border-radius: 12px;
    padding: 24px;
    margin-top: 10px;
    box-shadow: 0 3px 12px rgba(25, 35, 60, 0.035);
}

.detail-label {
    color: #777F96;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}

.detail-heading {
    color: #20263A;
    font-size: 23px;
    font-weight: 700;
    margin-top: 12px;
}

.detail-date {
    color: #7B8295;
    font-size: 13px;
    margin-top: 6px;
}

.detail-explanation {
    color: #596179;
    font-size: 14px;
    line-height: 1.7;
    margin-top: 20px;
}

.severity-pill {
    display: inline-block;
    padding: 7px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
}

.stDownloadButton button {
    background-color: #6558D3;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 9px 18px;
    font-weight: 600;
}

.stDownloadButton button:hover {
    background-color: #5145B5;
    color: white;
}

[data-testid="stDataFrame"] {
    border: 1px solid #E7EAF0;
    border-radius: 10px;
    overflow: hidden;
}

hr {
    border-color: #E7EAF0;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    file_path = Path(__file__).parent / "data" / "business_metrics.csv"

    return pd.read_csv(
        file_path,
        parse_dates=["Date"]
    )


df = load_data()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.markdown("""
<div style="padding: 12px 0 25px 0;">
    <div style="font-size: 25px; font-weight: 750; color: white;">
        ◈ RetailPulse
    </div>
    <div style="font-size: 11px; color: #929BB3; letter-spacing: 1px;">
        BUSINESS INTELLIGENCE
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

st.sidebar.markdown(
    "<div style='font-size:11px; color:#929BB3; "
    "font-weight:700; letter-spacing:1px;'>WORKSPACE</div>",
    unsafe_allow_html=True
)

st.sidebar.markdown("### 📊 Analytics Dashboard")
st.sidebar.caption("Business performance overview")

st.sidebar.markdown("---")
st.sidebar.markdown("### Dashboard Filters")

available_metrics = [
    "Revenue",
    "Orders",
    "Traffic",
    "Conversion_Rate",
    "Marketing_Cost",
    "Refunds"
]

selected_metrics = st.sidebar.multiselect(
    "Available metrics",
    available_metrics,
    default=["Revenue", "Orders", "Traffic"]
)

start_date = st.sidebar.date_input(
    "Start date",
    df["Date"].min().date()
)

end_date = st.sidebar.date_input(
    "End date",
    df["Date"].max().date()
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    "<div style='font-size:11px; color:#929BB3;'>"
    "RETAILPULSE V1.0<br><br>"
    "Business Metrics Intelligence"
    "</div>",
    unsafe_allow_html=True
)


# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------

if start_date > end_date:
    st.error("Start date cannot be after end date.")
    st.stop()

filtered_df = df[
    (df["Date"].dt.date >= start_date) &
    (df["Date"].dt.date <= end_date)
]

if filtered_df.empty:
    st.warning("No data available for the selected date range.")
    st.stop()


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

header_left, header_right = st.columns([4, 1])

with header_left:
    st.markdown(
        '<div class="eyebrow">BUSINESS INTELLIGENCE PLATFORM</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        "<h1 style='font-size:34px; margin-top:5px;'>"
        "Analytics Dashboard</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">'
        'Monitor business performance and identify unusual metric movements.'
        '</div>',
        unsafe_allow_html=True
    )

with header_right:
    st.markdown(
        "<div style='text-align:right; padding-top:15px;'>"
        "<span class='status-pill'>● SYSTEM ACTIVE</span>"
        "</div>",
        unsafe_allow_html=True
    )

st.write("")
st.divider()


# --------------------------------------------------
# PERFORMANCE OVERVIEW
# --------------------------------------------------

st.markdown("## Performance Overview")
st.caption("Key business indicators for the selected reporting period")

total_revenue = filtered_df["Revenue"].sum()
total_orders = filtered_df["Orders"].sum()
average_traffic = filtered_df["Traffic"].mean()
total_refunds = filtered_df["Refunds"].sum()

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Total Revenue</div>
        <div class="kpi-value">₹{total_revenue:,.0f}</div>
        <div class="kpi-description">Revenue during selected period</div>
    </div>
    """, unsafe_allow_html=True)

with kpi2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Total Orders</div>
        <div class="kpi-value">{total_orders:,.0f}</div>
        <div class="kpi-description">Total recorded orders</div>
    </div>
    """, unsafe_allow_html=True)

with kpi3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Average Traffic</div>
        <div class="kpi-value">{average_traffic:,.0f}</div>
        <div class="kpi-description">Average daily website visitors</div>
    </div>
    """, unsafe_allow_html=True)

with kpi4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Total Refunds</div>
        <div class="kpi-value">₹{total_refunds:,.0f}</div>
        <div class="kpi-description">Refund value during selected period</div>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# PERFORMANCE TRENDS
# --------------------------------------------------

st.write("")
st.divider()

st.markdown("## Performance Trends")
st.caption("Explore changes in business metrics over time")

if selected_metrics:

    selected_metric = st.selectbox(
        "Choose a metric to analyse",
        selected_metrics
    )

    chart_df = filtered_df.sort_values("Date")

    fig = px.line(
        chart_df,
        x="Date",
        y=selected_metric,
        template="plotly_white"
    )

    fig.update_traces(
        line=dict(color="#6558D3", width=3),
        fill="tozeroy",
        fillcolor="rgba(101, 88, 211, 0.08)",
        mode="lines"
    )

    fig.update_layout(
        height=390,
        margin=dict(l=15, r=15, t=25, b=15),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(family="Arial", color="#687087", size=12),
        xaxis_title=None,
        yaxis_title=selected_metric.replace("_", " "),
        hovermode="x unified",
        showlegend=False
    )

    fig.update_xaxes(showgrid=False, linecolor="#E7EAF0")
    fig.update_yaxes(gridcolor="#EEF0F5", zeroline=False)

    st.plotly_chart(fig, width="stretch")

else:
    st.info("Select at least one metric from the sidebar to view its trend.")


# --------------------------------------------------
# ANOMALY INTELLIGENCE
# --------------------------------------------------

st.write("")
st.divider()

st.markdown("## Anomaly Intelligence")
st.caption(
    "Unusual movements identified across business performance metrics"
)

all_anomalies = detect_anomalies(df)

if not all_anomalies.empty:

    all_anomalies["Date"] = pd.to_datetime(all_anomalies["Date"])

    filtered_anomalies = all_anomalies[
        (all_anomalies["Date"].dt.date >= start_date) &
        (all_anomalies["Date"].dt.date <= end_date)
    ].copy()

    anomaly_count = len(filtered_anomalies)

    high_count = len(
        filtered_anomalies[
            filtered_anomalies["Severity"] == "High"
        ]
    )

    medium_count = len(
        filtered_anomalies[
            filtered_anomalies["Severity"] == "Medium"
        ]
    )

    a1, a2, a3 = st.columns(3)

    with a1:
        st.metric("Total Anomalies", anomaly_count)

    with a2:
        st.metric("High Severity", high_count)

    with a3:
        st.metric("Medium Severity", medium_count)

    st.write("")

    if not filtered_anomalies.empty:

        display_df = filtered_anomalies.sort_values(
            "Date",
            ascending=False
        ).copy().reset_index(drop=True)

        compact_df = display_df[
            [
                "Date",
                "Metric",
                "Actual Value",
                "Expected Value",
                "Z-Score",
                "Direction",
                "Severity"
            ]
        ].copy()

        compact_df["Date"] = compact_df["Date"].dt.strftime(
            "%d %b %Y"
        )

        def highlight_severity(row):
            if row["Severity"] == "High":
                return [
                    "background-color: #FCE8E8; color: #982D37"
                ] * len(row)

            return [
                "background-color: #FFF4DD; color: #805B16"
            ] * len(row)

        styled_df = (
            compact_df.style
            .format({
                "Actual Value": "{:,.2f}",
                "Expected Value": "{:,.2f}",
                "Z-Score": "{:.2f}"
            })
            .apply(highlight_severity, axis=1)
        )

        st.markdown("### Detected Anomalies")
        st.caption("Select an anomaly below to inspect its full details.")

        st.dataframe(
            styled_df,
            width="stretch",
            height=450,
            hide_index=True
        )

        # --------------------------------------------------
        # ANOMALY DETAILS
        # --------------------------------------------------

        st.write("")
        st.markdown("### Anomaly Details")

        def format_anomaly(index):
            row = display_df.iloc[index]

            return (
                f"{row['Date'].strftime('%d %b %Y')} | "
                f"{row['Metric']} | "
                f"{row['Direction']} | "
                f"{row['Severity']}"
            )

        selected_anomaly_index = st.selectbox(
            "Choose an anomaly to inspect",
            options=list(range(len(display_df))),
            format_func=format_anomaly,
            key="anomaly_details_selector"
        )

        selected_anomaly = display_df.iloc[selected_anomaly_index]

        if selected_anomaly["Severity"] == "High":
            severity_color = "#982D37"
            severity_background = "#FCE8E8"
        else:
            severity_color = "#805B16"
            severity_background = "#FFF4DD"

        metric_name = html.escape(
            str(selected_anomaly["Metric"]).replace("_", " ")
        )
        direction = html.escape(str(selected_anomaly["Direction"]))
        severity = html.escape(str(selected_anomaly["Severity"]))
        explanation = html.escape(str(selected_anomaly["Explanation"]))
        anomaly_date = selected_anomaly["Date"].strftime("%d %B %Y")

        detail_html = textwrap.dedent(f"""
        <div class="detail-card">
            <div class="detail-label">SELECTED ANOMALY</div>
            <div class="detail-heading">{metric_name} {direction}</div>
            <div class="detail-date">{anomaly_date}</div>
            <div style="margin-top:14px;">
                <span class="severity-pill"
                      style="background:{severity_background};
                             color:{severity_color};">
                    {severity} Severity
                </span>
            </div>
            <hr>
            <div class="detail-explanation">{explanation}</div>
        </div>
        """)

        st.markdown(
            detail_html,
            unsafe_allow_html=True
        )

        detail1, detail2, detail3 = st.columns(3)

        with detail1:
            st.metric(
                "Actual Value",
                f"{selected_anomaly['Actual Value']:,.2f}"
            )

        with detail2:
            st.metric(
                "Expected Value",
                f"{selected_anomaly['Expected Value']:,.2f}"
            )

        with detail3:
            st.metric(
                "Z-Score",
                f"{selected_anomaly['Z-Score']:.2f}"
            )

        # --------------------------------------------------
        # CSV DOWNLOAD
        # --------------------------------------------------

        csv = filtered_anomalies.to_csv(index=False).encode("utf-8")

        st.write("")

        st.download_button(
            label="⬇ Download Complete Anomaly Report",
            data=csv,
            file_name="retailpulse_anomaly_report.csv",
            mime="text/csv"
        )

    else:
        st.success("No anomalies found in the selected date range.")

else:
    st.success("No anomalies detected.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.write("")
st.divider()

st.markdown("""
<div style="text-align:center; padding:10px 0 20px 0;">
    <div style="font-size:13px; font-weight:650; color:#596179;">
        RetailPulse
    </div>
    <div style="font-size:11px; color:#9299AA; margin-top:5px;">
        Business Metrics Intelligence & Anomaly Detection · Version 1.0
    </div>
    <div style="font-size:10px; color:#A4A9B6; margin-top:5px;">
        Demonstration project using synthetic business data
    </div>
</div>
""", unsafe_allow_html=True)

