import os
import requests
import sys
sys.path.append("E:/Repos/techjotraining/bit-bucket")
from util.access_token import get_access_token

ACCESS_TOKEN = get_access_token()
WORKSPACE = "techjotraini"

def create_and_push_file(repo_name, branch_name, folder_name, file_name, file_content):
    # Create a local temporary file if it doesn't exist
    local_path = f"E:/Pythoncode/{file_name}"
    with open(local_path, "w") as f:
        f.write(file_content)

    # API URL
    url = f"https://api.bitbucket.org/2.0/repositories/{WORKSPACE}/{repo_name}/src"
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}"}
    
    # Destination path in repo (inside the new folder)
    dest_path = f"{folder_name}/{file_name}"
    
    data = {
        "branch": branch_name,
        "message": f"Add {file_name} inside {folder_name}"
    }

    with open(local_path, "rb") as f:
        files = {"files": (dest_path, f)}
        response = requests.post(url, headers=headers, data=data, files=files)
    
    if response.status_code in [200, 201]:
        print(f"Folder '{folder_name}' created and file '{file_name}' uploaded successfully in branch '{branch_name}'.")
    else:
        print(f"Failed to upload file ({response.status_code}): {response.text}")

if __name__ == "__main__":
    create_and_push_file(
        repo_name="code", 
        branch_name="dev", 
        folder_name="newfolder", 
        file_name="sample.txt", 
        file_content="This is a test file uploaded automatically to Bitbucket."
    )
