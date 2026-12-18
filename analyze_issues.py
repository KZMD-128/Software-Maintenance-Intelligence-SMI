import json
import pandas 
with open("issues.json", "r", encoding = "utf-8") as file:
    dataset = json.load(file)

df = pandas.DataFrame(dataset) # chuyển thành DataFrame
df = df.drop_duplicates(subset = ["key"]) # tự động lọc dữ liệu trùng "key"
# tuy nhiên đang có 1 vấn đề là còn trường hợp chỉ giữ key đầu tiên, lỡ key 2 có giá trị hơn.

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
# print("Số lượng issues: ", len(df))
# print("Số lượng có nhãn: ",len(labeled_df))
# print("Số lượng k có nhãn: ", len(unlabeled_df))
# print(df["label"].explode().value_counts().to_string())

target_labels = ["bug", "spam", "feature-request"]
all_results = []
# bắt đầu lọc dữ liệu cho cột target mới của df
for labels in df["label"]:
    results = []
    for label in labels:
        if (label in target_labels):
            results.append(label)

    all_results.append(results)
df["target"] = all_results
# print(df[["label", "target"]])

# thống kê xem có bao nhiêu target không có nhãn / 1 nhãn / nhiều hơn 1.
# print("Số target không có nhãn ",(df["target"].str.len() == 0).sum() )
# print("Số target có 1 nhãn ", (df["target"].str.len() == 1).sum())
# print("Số target có hơn 1 nhãn ", (df["target"].str.len() > 1).sum())
# print(df["target"].explode().value_counts())

model_df = df[df["target"].str.len() == 1] # lọc target chỉ có 1 nhãn
# print(len(model_df))

# chuyển list thành string
model_df["target"] = model_df["target"].str[0]

# phân chia dữ liệu:
from sklearn.model_selection import train_test_split

X = model_df["text"]
y = model_df["target"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size = 0.2,
    random_state = 42, # cố định chia dữ liệu
    stratify = y # phân tầng , chia mỗi dữ liệu cho từng target
)
from myalgorithm import fit, transform
repeater = fit(X_train)
X_train_vector = transform(X_train, repeater)
X_test_vector = transform(X_test, repeater)

# print ("số từ", len(repeater)) 4356
# print ("Tập train", len(X_train_vector), len(y_train)) 80 80
# print ("Tập test", len(X_test_vector), len(y_test)) 21 21
print("Số chiều train", len(X_train_vector[0]))
print("Số chiều test", len(X_test_vector[0]))