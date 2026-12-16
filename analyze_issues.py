import json
import pandas 
with open("issues.json", "r", encoding = "utf-8") as file:
    dataset = json.load(file)
df = pandas.DataFrame(dataset)

labeled_df = df[df["label"].str.len() != 0]
print(df.duplicated(subset = ["key"]).sum())
print(df[df.duplicated(subset = ["key"])])