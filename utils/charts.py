import plotly.express as px

def revenue_trend(df):

    revenue = (
        df.groupby("Date")["Deposit"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        revenue,
        x="Date",
        y="Deposit",
        title="Revenue Trend"
    )

    return fig


def expense_trend(df):

    expense = (
        df.groupby("Date")["Withdrawal"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        expense,
        x="Date",
        y="Withdrawal",
        title="Expense Trend"
    )

    return fig


def category_spend(df):

    category = (
        df.groupby("Category")["Withdrawal"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        category,
        names="Category",
        values="Withdrawal",
        title="Category Wise Expense"
    )

    return fig


def gateway_revenue(df):

    gateway = (
        df.groupby("Gateway")["Deposit"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        gateway,
        x="Gateway",
        y="Deposit",
        title="Gateway Revenue"
    )

    return fig