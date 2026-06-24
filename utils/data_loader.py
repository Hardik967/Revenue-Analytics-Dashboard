import pandas as pd
import numpy as np

def load_data():

    df = pd.read_csv("data/MyTransaction.csv")

    df = df.dropna(how="all")

    df["Date"] = pd.to_datetime(
        df["Date"],
        errors="coerce"
    )

    df["Withdrawal"] = df["Withdrawal"].fillna(0)
    df["Deposit"] = df["Deposit"].fillna(0)

    df["Status"] = np.where(
        np.random.rand(len(df)) < 0.03,
        "FAILED",
        "SUCCESS"
    )

    gateways = ["Razorpay", "Stripe", "PayU"]

    df["Gateway"] = np.random.choice(
        gateways,
        len(df)
    )

    df["Withdrawal"] = df["Withdrawal"].fillna(0)
    df["Deposit"] = df["Deposit"].fillna(0)

    df = df.dropna(subset=["Date"])

    return df