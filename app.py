import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data
from utils.metrics import *
from utils.validation import *
from utils.charts import *

# -------------------------------
# Page Config
# -------------------------------

st.set_page_config(
    page_title="Revenue Analytics Dashboard",
    layout="wide"
)

df = load_data()

# Fix Missing Values


# -------------------------------
# Additional Metrics
# -------------------------------

total_transactions = len(df)

failed_transactions_count = len(
    df[df["Status"] == "FAILED"]
)

average_transaction = round(
    df["Deposit"].mean(),
    2
)

refund_amount = round(
    df[df["Status"] == "FAILED"]["Deposit"].sum(),
    2
)

# Existing Metrics

revenue = total_revenue(df)
expense = total_expense(df)
net = net_cashflow(df)

success = successful_transactions(df)

rate = success_rate(df)

# -------------------------------
# Title
# -------------------------------

st.title("Revenue Analytics Dashboard")

st.markdown(
    "### Payments Design & Gateway Setup"
)

# -------------------------------
# KPI Cards Row 1
# -------------------------------

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "Total Revenue",
    f"₹{revenue:,.0f}"
)

c2.metric(
    "Total Expenses",
    f"₹{expense:,.0f}"
)

c3.metric(
    "Net Cash Flow",
    f"₹{net:,.0f}"
)

c4.metric(
    "Success Rate",
    f"{rate}%"
)

# -------------------------------
# KPI Cards Row 2
# -------------------------------

c5,c6,c7,c8 = st.columns(4)

c5.metric(
    "Total Transactions",
    total_transactions
)

c6.metric(
    "Failed Transactions",
    failed_transactions_count
)

c7.metric(
    "Avg Transaction Value",
    f"₹{average_transaction}"
)

c8.metric(
    "Refund Amount",
    f"₹{refund_amount}"
)

st.divider()

# -------------------------------
# Revenue Trend
# -------------------------------

st.plotly_chart(
    revenue_trend(df),
    use_container_width=True
)

# -------------------------------
# Monthly Revenue
# -------------------------------

df["Month"] = (
    pd.to_datetime(df["Date"])
    .dt.to_period("M")
    .astype(str)
)

monthly_revenue = (
    df.groupby("Month")["Deposit"]
    .sum()
    .reset_index()
)

fig_month = px.bar(
    monthly_revenue,
    x="Month",
    y="Deposit",
    title="Monthly Revenue"
)

st.plotly_chart(
    fig_month,
    use_container_width=True
)

# -------------------------------
# Expense Trend
# -------------------------------

st.plotly_chart(
    expense_trend(df),
    use_container_width=True
)

# -------------------------------
# Category + Gateway
# -------------------------------

col1,col2 = st.columns(2)

with col1:

    st.plotly_chart(
        category_spend(df),
        use_container_width=True
    )

with col2:

    st.plotly_chart(
        gateway_revenue(df),
        use_container_width=True
    )

# -------------------------------
# Payment Status Distribution
# -------------------------------

status_df = (
    df["Status"]
    .value_counts()
    .reset_index()
)

status_df.columns = [
    "Status",
    "Count"
]

fig_status = px.pie(
    status_df,
    names="Status",
    values="Count",
    title="Payment Status Distribution"
)

st.plotly_chart(
    fig_status,
    use_container_width=True
)

# -------------------------------
# Revenue Measurement Contract
# -------------------------------

st.subheader(
    "Revenue Measurement Contract"
)

contract = pd.DataFrame({
    "Metric":[
        "Total Revenue",
        "Success Rate",
        "Failed Payments",
        "Average Transaction Value",
        "Gateway Revenue"
    ],

    "Source":[
        "Deposit Column",
        "Status Column",
        "Status Column",
        "Deposit Column",
        "Gateway + Deposit"
    ],

    "Business Decision":[
        "Track Growth",
        "Monitor Payment Health",
        "Identify Failures",
        "Assess Revenue Quality",
        "Evaluate Gateway Performance"
    ]
})

st.dataframe(
    contract,
    use_container_width=True
)

# -------------------------------
# Recent Transactions
# -------------------------------

st.subheader(
    "Recent Transactions"
)

st.dataframe(
    df.head(100),
    use_container_width=True
)

# -------------------------------
# Data Quality Checks
# -------------------------------

st.subheader(
    "Data Quality Checks"
)

dq1,dq2,dq3,dq4 = st.columns(4)

dq1.metric(
    "Missing Values",
    missing_values(df)
)

dq2.metric(
    "Duplicate Records",
    duplicate_records(df)
)

dq3.metric(
    "Latest Data",
    str(freshness_check(df).date())
)

dq4.metric(
    "Failed Transactions",
    failed_transactions_count
)