import os
import subprocess
import requests
import sys
sys.path.append("E:/Repos/techjotraining/bit-bucket")
from util.access_token import get_access_token

# ---------------- CONFIG ----------------
ACCESS_TOKEN =get_access_token()
WORKSPACE = "techjotraini"
SOURCE_REPO = "techjotrain"
NEW_REPO = "tech"  
TEMP_DIR = "temp_repo_clone"
GIT_EXE = r"E:\Software\Git\cmd\git.exe"

def repo_exists(token, workspace, repo_name):
    url = f"https://api.bitbucket.org/2.0/repositories/{workspace}/{repo_name.lower()}"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    return response.status_code == 200

def create_repo(token, workspace, repo_name):
    if repo_exists(token, workspace, repo_name):
        print(f"Repository '{repo_name}' already exists. Skipping creation.")
        return True

    url = f"https://api.bitbucket.org/2.0/repositories/{workspace}/{repo_name.lower()}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    data = {
        "scm": "git",
        "is_private": True,
        "description": f"Copy of {SOURCE_REPO}"
    }
    response = requests.post(url, headers=headers, json=data)
    if response.status_code in [200, 201]:
        print(f"Repository '{repo_name}' created successfully.")
        return True
    else:
        print(f"Failed to create repository ({response.status_code}): {response.text}")
        return False

def clone_and_push(token, workspace, source_repo, new_repo):
    # Clone the source repository locally
    clone_url = f"https://x-token-auth:{token}@bitbucket.org/{workspace}/{source_repo}.git"
    subprocess.run([GIT_EXE, "clone", "--mirror", clone_url, TEMP_DIR], check=True)

    # Push to the new repository
    push_url = f"https://x-token-auth:{token}@bitbucket.org/{workspace}/{new_repo}.git"
    os.chdir(TEMP_DIR)
    subprocess.run([GIT_EXE, "push", "--mirror", push_url], check=True)
    os.chdir("..")

    # Remove temporary folder
    if os.name == "nt":  # Windows
        subprocess.run(["rmdir", "/S", "/Q", TEMP_DIR], shell=True)
    else:  # Linux/Mac
        subprocess.run(["rm", "-rf", TEMP_DIR])
    
    print(f"Repository '{source_repo}' cloned to '{new_repo}' successfully.")

# ---------------- MAIN ----------------
if __name__ == "__main__":
    if create_repo(ACCESS_TOKEN, WORKSPACE, NEW_REPO):
        clone_and_push(ACCESS_TOKEN, WORKSPACE, SOURCE_REPO, NEW_REPO)
