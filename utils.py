import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def get_sample(df, n=5):
    return df.head(n).to_string(index=False)

def get_schema(df):
    return "\n".join([f"{col} ({dtype})" for col, dtype in zip(df.columns, df.dtypes)])
