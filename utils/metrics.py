def total_revenue(df):
    return df["Deposit"].sum()

def total_expense(df):
    return df["Withdrawal"].sum()

def net_cashflow(df):
    return df["Deposit"].sum() - df["Withdrawal"].sum()

def successful_transactions(df):
    return len(df[df["Status"] == "SUCCESS"])

def failed_transactions(df):
    return len(df[df["Status"] == "FAILED"])

def success_rate(df):
    total = len(df)
    success = len(df[df["Status"] == "SUCCESS"])
    return round((success / total) * 100, 2)