import pandas as pd
df = pd.DataFrame({"a": [1, None, 3], "b": [None, 5, 6]})
print(df.isna().sum())
df["a"] = df["a"].fillna(df["a"].mean())
df["b"] = df["b"].fillna(0)
print(df)
