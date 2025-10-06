from github import Github
import base64
import csv


g = Github()
user = g.get_user("guoyu-zhang")

data = []

for repo in user.get_repos():
    try:
        readme_file = repo.get_readme()
        readme_content = base64.b64decode(readme_file.content).decode("utf-8")
    except:
        readme_content = ""
        
    data.append([repo.name,repo.description,repo.get_languages(),readme_content])

with open("GitHub_data.csv", "w") as csvfile:
    fieldnames = ["Repo Name","Description","Languages","Readme"]
    writer = csv.writer(csvfile)
    writer.writerow(fieldnames)
    writer.writerows(data)
