import requests

# Placeholder ServiceNow API helper (replace instance, user, pwd)
INSTANCE = "https://example.service-now.com"
USER = "user"
PWD = "password"

def get_incidents():
    url = INSTANCE + "/api/now/table/incident?sysparm_limit=100"
    resp = requests.get(url, auth=(USER, PWD))
    if resp.status_code == 200:
        return resp.json().get('result', [])
    return []
