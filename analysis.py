import pandas as pd
df=pd.read_csv("cleaned_data.csv")

# print(df["Math Score"].mean())
# print(df["Math Score"].median())
# print(df["Math Score"].max())
# print(df["Math Score"].min())
# print(df["Math Score"].std())
# print(df["Math Score"].sum())

# print(df["Gender"].unique())
# print(df["Gender"].value_counts())

# df.rename(columns={"Math Score": "Math"}, inplace=True)
# print(df)

# df.rename(columns={"Reading Score": "Reading", "Writing Score": "Writing"}, inplace=True)
# print(df)

# print(df.sort_values(by="Reading Score"))
# print(df.sort_values(by="Reading Score",ascending=False))

# print(df.groupby("Gender")["Math Score"].mean())

print(df.groupby("Gender")[["Math Score","Reading Score","Writing Score"]].mean())
