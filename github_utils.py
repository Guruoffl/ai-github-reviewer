import requests
import base64

def get_repo_files(repo):
    url = f"https://api.github.com/repos/{repo}/contents"
    response = requests.get(url)
    return response.json()

def get_file_content(file_url):
    response = requests.get(file_url)
    data = response.json()

    content = data.get("content", "")

    if content:
        decoded = base64.b64decode(content).decode("utf-8")
        return decoded

    return ""