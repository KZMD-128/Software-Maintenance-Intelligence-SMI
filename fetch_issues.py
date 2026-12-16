import requests
import json
dataset = []
for page in range(1,11): # per_page cho phép mỗi page là 100, lấy 1000
    url = f"https://api.github.com/repos/microsoft/vscode/issues?state=closed&per_page=100&page={page}"

    response = requests.get(url) 
    data = response.json()
    for issue in data:
        if "pull_request" in issue: # chưa cần tới pull request
            continue
        label_names = []
        # cần lọc name thôi bởi vì trong labels có id,name,color,...
        for label in issue["labels"]:
                    label_names.append(label["name"])
        # tạo 1 dictionary
        record = {
            "key": issue["number"],
            "title": issue["title"],
            "body": issue["body"],
            "label": label_names,
            "state": issue["state"],    
            "at":issue["created_at"]
        }
        dataset.append(record)
    # thu thập xong dữ liệu ném vào file JSON
    with open("issues.json", "w", encoding="utf-8") as file:
        json.dump(dataset, file, indent = 4, ensure_ascii = False) 