import requests
from requests.auth import HTTPBasicAuth
import json
import sys
sys.path.append("E:/Repos/techjotraining/bit-bucket")
from util.access_token import get_access_token

# ==============================
# CONFIGURATION
# ==============================
WORKSPACE = "techjotraini"       # Your workspace
REPO_NAME = "techjotrain"        # Your repository slug
token=get_access_token()
# Repository variables to create/update
repo_variables = [
    {"key": "MY_TEST_VAR", "value": "12345", "secured": True},
    {"key": "SECRET_API_KEY", "value": "abcd1234", "secured": True},
    {"key": "ENVIRONMENT", "value": "staging", "secured": False}
]

API_BASE_URL = f"https://api.bitbucket.org/2.0/repositories/{WORKSPACE}/{REPO_NAME}/pipelines_config/variables/"

# ==============================
# FUNCTIONS
# ==============================

def list_variables(token):
    response = requests.get(API_BASE_URL, headers={"Authorization": f"Bearer {token}"})
    if response.status_code == 200:
        data = response.json()
        variables = []
        for var in data.get("values", []):
            variables.append({
                "Key": var['key'],
                "Value": "****" if var['secured'] else var['value'],
                "Secured": var['secured'],
                "UUID": var['uuid']
            })
        return variables
    else:
        print(f"Failed to fetch variables: {response.status_code}, {response.text}")
        return []

def create_or_update_variable(token, variable):
    existing_vars = list_variables(token)
    existing_var = next((v for v in existing_vars if v["Key"] == variable["key"]), None)

    if existing_var:
        url = API_BASE_URL + existing_var["UUID"]
        response = requests.put(
            url,
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
            data=json.dumps(variable)
        )
        if response.status_code == 200:
            print(f"Variable '{variable['key']}' updated successfully.")
        else:
            print(f"Failed to update variable '{variable['key']}': {response.text}")
    else:
        response = requests.post(
            API_BASE_URL,
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
            data=json.dumps(variable)
        )
        if response.status_code == 201:
            print(f"Variable '{variable['key']}' created successfully.")
        else:
            print(f"Failed to create variable '{variable['key']}': {response.text}")

def print_variables(variables):
    if not variables:
        print("No repository variables found.")
        return
    for var in variables:
        print(f"Key: {var['Key']}, Value: {var['Value']}, Secured: {var['Secured']}")

# ==============================
# MAIN
# ==============================
if __name__ == "__main__":
    token = get_access_token()
    print(f"\nApplying repository variables to '{REPO_NAME}' in workspace '{WORKSPACE}'\n")

    for var in repo_variables:
        create_or_update_variable(token, var)

    print("\nFetching all repository variables...\n")
    variables = list_variables(token)
    print_variables(variables)
