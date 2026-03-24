import pandas as pd

data = {
    "State": ["Maharashtra", "Rajasthan", "Uttar Pradesh", "Gujarat", "Karnataka"],
    "Area": [307713, 342239, 240928, 196244, 191791],
    "Population": [112374333, 68548437, 199812341, 60439692, 61095297]
}

df = pd.DataFrame(data)

print(df)

print(df.loc[df["Area"].idxmax(), "State"])
print(df.loc[df["Population"].idxmax(), "State"])

df["Population_Density"] = df["Population"] / df["Area"]

print(df[["State", "Population_Density"]])

print(df.loc[df["Population_Density"].idxmax(), "State"])