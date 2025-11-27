import requests
import sys
sys.path.append("E:/Repos/techjotraining/bit-bucket")
from util.access_token import get_access_token
ACCESS_TOKEN = get_access_token()
WORKSPACE = "techjotraini"

def create_folder_with_file(repo_name, branch_name, folder_name, file_name, file_content="This is a placeholder"):
    url = f"https://api.bitbucket.org/2.0/repositories/{WORKSPACE}/{repo_name}/src"
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}"}
    
    # Path in repo
    path = f"{folder_name}/{file_name}"
    
    data = {
        "branch": branch_name,
        "message": f"Add {file_name} in {folder_name}"
    }
    
    files = {
        "files": (path, file_content)
    }
    
    response = requests.post(url, headers=headers, data=data, files=files)
    if response.status_code in [200, 201]:
        print(f"Folder '{folder_name}' with file '{file_name}' created successfully in branch '{branch_name}'.")
    else:
        print(f"Failed to create folder/file ({response.status_code}): {response.text}")

if __name__ == "__main__":
    create_folder_with_file("code", "dev", "newfolder", "README.md")
