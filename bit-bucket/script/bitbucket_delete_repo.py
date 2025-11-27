import requests
import sys
sys.path.append("E:/Repos/techjotraining/bit-bucket")
from util.access_token import get_access_token
def delete_repo():
    workspace ="techjotraini"
    repo_name ="tech1"
    access_token = get_access_token()
    
    url = f"https://api.bitbucket.org/2.0/repositories/{workspace}/{repo_name}"
    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    response = requests.delete(url, headers=headers)
    if response.status_code == 204:
        print(f"Repository '{repo_name}' deleted successfully.")
    else:
        print(f"Failed to delete repository ({response.status_code}): {response.text}")
