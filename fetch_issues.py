import requests

dataset = []
for page in range(1,4):
    url = f"https://api.github.com/repos/microsoft/vscode/issues?state=closed&per_page=10&page={page}"
    response = requests.get(url)
    data = response.json()
    for issue in data:
        if "pull_request" in issue:
            continue
        label_names = []
        for label in issue["labels"]:
                    label_names.append(label["name"])
        record = {
            "key": issue["number"],
            "title": issue["title"],
            "body": issue["body"],
            "label": label_names,
            "state": issue["state"],
            "at":issue["created_at"]
        }
        dataset.append(record)
        with open("issues.json", "w", encoding="utf-8") as file:
            json.dump(dataset, file) 