import requests
import sys
sys.path.append("E:/Repos/techjotraining/bit-bucket")
from util.access_token import get_access_token

def update_repo():
    workspace = "techjotraini"
    repo_name = "tech1"
    access_token =get_access_token()
    url = f"https://api.bitbucket.org/2.0/repositories/{workspace}/{repo_name}"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    payload = {"description": "This is the updated Techjomysore repository description"}

    response = requests.put(url, json=payload, headers=headers)
    if response.status_code == 200:
        print(f"Repository '{repo_name}' updated successfully.")
    else:
        print(f"Failed to update repository ({response.status_code}): {response.text}")
