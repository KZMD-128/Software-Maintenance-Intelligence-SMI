import requests

url = "https://api.github.com/repos/microsoft/vscode/issues?state=closed&per_page=2"

response = requests.get(url)
data = response.json()
dataset = []
for issue in data:
    if "pull_request" in issue:
        continue
    record = {
        "key": issue["number"],
        "title": issue["title"],
        "body": issue["body"],
        "labels":issue["labels"],
        "state": issue["state"],
        "at":issue["created_at"]
    }
    dataset.append(record)
print(len(data))
print(len(dataset))