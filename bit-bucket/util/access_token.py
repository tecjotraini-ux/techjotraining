import requests
from requests.auth import HTTPBasicAuth

OAUTH_KEY = "fJGM4vR4rJ9Ze5hmQR"
OAUTH_SECRET = "cCkzQnBk9nS78zv6x37y7smpeSNkAHad"

def get_access_token():
    """Obtain OAuth2 access token"""
    url = "https://bitbucket.org/site/oauth2/access_token"
    response = requests.post(
        url,
        auth=HTTPBasicAuth(OAUTH_KEY, OAUTH_SECRET),
        data={"grant_type": "client_credentials"}
    )
    if response.status_code == 200:
        return response.json()["access_token"]
    else:
        raise Exception(f"Failed to get access token: {response.text}")
