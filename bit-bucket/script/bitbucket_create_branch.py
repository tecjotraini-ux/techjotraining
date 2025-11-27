import requests
import sys
sys.path.append("E:/Repos/techjotraining/bit-bucket")
from util.access_token import get_access_token
ACCESS_TOKEN = get_access_token()
WORKSPACE = "techjotraini"


def branch_exists(repo_name, branch_name):
    """Check if branch already exists."""
    url = f"https://api.bitbucket.org/2.0/repositories/{WORKSPACE}/{repo_name}/refs/branches/{branch_name}"
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}"}
    response = requests.get(url, headers=headers)
    return response.status_code == 200


def get_commit_hash(repo_name, branch_name="main"):
    """Get latest commit hash of a branch."""
    url = f"https://api.bitbucket.org/2.0/repositories/{WORKSPACE}/{repo_name}/refs/branches/{branch_name}"
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}"}

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()["target"]["hash"]

    elif response.status_code == 404:
        print(f"Branch '{branch_name}' not found. Repository may be empty.")
        return None

    else:
        print(f"Failed to get commit hash ({response.status_code}): {response.text}")
        return None


def create_branch(repo_name, branch_name, from_branch="main"):
    """Create new branch from an existing branch."""

    # Check if branch already exists
    if branch_exists(repo_name, branch_name):
        print(f"Branch '{branch_name}' already exists in '{repo_name}'.")
        return

    commit_hash = get_commit_hash(repo_name, from_branch)
    if not commit_hash:
        print(f"Cannot create branch '{branch_name}' because '{from_branch}' has no commits.")
        return

    url = f"https://api.bitbucket.org/2.0/repositories/{WORKSPACE}/{repo_name}/refs/branches"
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "name": branch_name,
        "target": {"hash": commit_hash}
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code in [200, 201]:
        print(f"Branch '{branch_name}' created successfully.")
    elif response.status_code == 409:
        print(f"Branch '{branch_name}' already exists.")
    else:
        print(f"Failed to create branch ({response.status_code}): {response.text}")


if __name__ == "__main__":
    create_branch("code", "hotfix/hf1")
