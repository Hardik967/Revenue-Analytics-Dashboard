def missing_values(df):
    return df.isnull().sum().sum()

def duplicate_records(df):
    return df.duplicated().sum()

def freshness_check(df):
    return df["Date"].max()