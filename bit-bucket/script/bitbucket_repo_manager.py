import requests
from requests.auth import HTTPBasicAuth
import sys
sys.path.append("E:/Repos/techjotraining/bit-bucket")
from util.access_token import get_access_token

# ==============================
# CONFIGURATION
# ============================== 
WORKSPACE = "techjotraini"
REPO_NAME = "code"

# Fetch token once (NOT repeatedly)
token = get_access_token()

# ==============================
# BRANCH PROTECTION RULES
# ==============================
branch_rules = [
    {"name": "Require 2 approvals", "kind": "require_approvals_to_merge", "branches": ["main", "uat"], "approvals": 2},
    {"name": "Require 1 approval", "kind": "require_approvals_to_merge", "branches": ["sit", "dev"], "approvals": 1},
    {"name": "Require successful CI", "kind": "require_passing_builds_to_merge", "branches": ["main", "uat", "sit", "dev"], "value": 1},
    {"name": "Restrict direct commits", "kind": "push", "branches": ["main", "uat", "sit", "dev"]},
    {"name": "Restrict force push", "kind": "force", "branches": ["main", "uat", "sit", "dev"]},
    {"name": "Prevent branch deletion", "kind": "delete", "branches": ["main", "uat", "sit", "dev"]},
    {"name": "Require tasks & test pass", "kind": "require_tasks_to_be_completed", "branches": ["main", "uat", "sit", "dev"]},
]

# ==============================
# FUNCTIONS
# ==============================

def branch_permission(repo_name, branch_pattern, rule):
    """Apply a single branch restriction"""

    url = f"https://api.bitbucket.org/2.0/repositories/{WORKSPACE}/{repo_name}/branch-restrictions"
    data = {"kind": rule["kind"], "pattern": branch_pattern}

    # Add special values
    if rule["kind"] == "require_approvals_to_merge":
        data["value"] = rule.get("approvals", 1)
    elif rule["kind"] == "require_passing_builds_to_merge":
        data["value"] = rule.get("value", 1)

    response = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        },
        json=data
    )

    if response.status_code in [200, 201]:
        print(f"Rule '{rule['name']}' applied to '{branch_pattern}'")
    elif response.status_code == 409:
        print(f"Rule '{rule['name']}' already exists for '{branch_pattern}'")
    else:
        print(f"Failed to apply '{rule['name']}' to '{branch_pattern}': {response.text}")

def apply_rules(repo_name):
    """Apply all branch rules"""
    for rule in branch_rules:
        for branch in rule["branches"]:
            branch_permission(repo_name, branch, rule)

# ==============================
# MAIN
# ==============================
if __name__ == "__main__":
    print(f"Applying branch protection rules to repository '{REPO_NAME}' in workspace '{WORKSPACE}'")
    apply_rules(REPO_NAME)
    print("All rules processed.")
