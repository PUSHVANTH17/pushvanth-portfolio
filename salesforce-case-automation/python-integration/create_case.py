import requests

# Placeholder for Salesforce REST API integration (use OAuth in production)
SF_INSTANCE = "https://yourinstance.salesforce.com"
SF_TOKEN = "YOUR_TOKEN"

def create_case(subject, description, priority='Medium'):
    url = SF_INSTANCE + "/services/data/vXX.X/sobjects/Case/"
    headers = {
        "Authorization": f"Bearer {SF_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "Subject": subject,
        "Description": description,
        "Priority": priority
    }
    # Simulated request
    print("Simulated create_case:", payload)

if __name__ == '__main__':
    create_case("Sample case", "This is a test case created by script.")
