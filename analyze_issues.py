import json
import pandas 
with open("issues.json", "r", encoding = "utf-8") as file:
    dataset = json.load(file)

df = pandas.DataFrame(dataset) # chuyển thành DataFrame
df = df.drop_duplicates(subset = ["key"]) # tự động lọc dữ liệu trùng "key"

# nếu trống thì fill ""
df["title"] = df["title"].fillna("")
df["body"] = df["body"].fillna("")

df["text"] = df["title"] + " " + df["body"] # kết hợp body + title
df["text"] = df["text"].str.strip() # loại bỏ khoảng trắng đầu + đuôi
df = df[df["text"].str.len() != 0] # lọc Issue không chứa cả body + title

# lọc những Issues không có label và có label.
labeled_df = df[df["label"].str.len() != 0]
unlabeled_df = df[df["label"].str.len() == 0]

# check
print("Số lượng issues: ", len(df))
print("Số lượng có nhãn: ",len(labeled_df))
print("Số lượng k có nhãn: ", len(unlabeled_df))
print(df["label"].explode().value_counts())
