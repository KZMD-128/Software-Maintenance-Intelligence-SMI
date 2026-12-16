import requests
import json
dataset = []
for page in range(1,4): # Quét trang 1 -> 3
    url = f"https://api.github.com/repos/microsoft/vscode/issues?state=closed&per_page=10&page={page}"
    response = requests.get(url) 
    data = response.json()
    for issue in data:
        if "pull_request" in issue: # chưa cần tới pull request
            continue
        label_names = []
        # cần lọc name thôi bởi vì trong labels có id,name,color,...
        for label in issue["labels"]:
                    label_names.append(label["name"])
        # chueyern t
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