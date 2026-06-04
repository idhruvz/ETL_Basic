import requests
import json
import pandas as pd

#Extract data from API
url = "https://api.github.com/search/repositories"
params = {
    "q": "Language: python created:>2022-04-01",
    "sort": "stars",
    "order": "desc",
    "per_page": 30
}
response = requests.get(url, params=params)
data = response.json()
print(response.status_code)
print(data.keys())#200 means success

print("\nTotal matching repositories:", data["total_count"])
print("Repos returned :",len(data["items"]))
first_repo = data["items"][0]
print("\nFirst repository name:",first_repo["name"])
print("Stars:",first_repo["stargazers_count"])
print("URL:",first_repo["html_url"])

#Transform data
print("\n")
repos = []
for repo in data["items"]:
    repos.append({
        "name": repo["name"],
        "owner": repo["owner"]["login"],
        "stars": repo["stargazers_count"],
        "url": repo["html_url"],
        "forks": repo["forks_count"],
        "created_at": repo["created_at"],
        "description": repo["description"]
    })
df = pd.DataFrame(repos)
print(df.head(10))

#Droping rows with missing description
df_clean = df.dropna(subset=["description"])
#Adding a flag for popular repos(>50k stars)
df_clean["viral"] = df_clean["stars"].apply(lambda X: "Yes" if X > 50000 else "No")
#sorting by stars
df_clean = df_clean.sort_values(by="stars", ascending=False).reset_index(drop=True)
print("\n")
print("Before cleaning:",len(df))
print("After cleaning:",len(df_clean))

#Load data to CSV
df_clean.to_csv("github_best_repos.csv",index=False)

print("\nPipeline completed. Cleaned data saved to 'github_best_repos.csv'")
