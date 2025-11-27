import requests
import sys
sys.path.append("E:/Repos/techjotraining/bit-bucket")
from util.access_token import get_access_token

def create_repo():
    workspace = "techjotraini"
    repo_name = "code"
    access_token = get_access_token()
    url = f"https://api.bitbucket.org/2.0/repositories/{workspace}/{repo_name}"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    payload = {"is_private": True, "scm": "git"}

    response = requests.post(url, json=payload, headers=headers)
    if response.status_code in [200, 201]:
        print(f"Repository '{repo_name}' created successfully.")
    else:
        print(f"Failed to create repository ({response.status_code}): {response.text}")
