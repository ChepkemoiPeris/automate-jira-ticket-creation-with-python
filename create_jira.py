from flask import Flask
import requests
from requests.auth import HTTPBasicAuth
import json
import os
from dotenv import load_dotenv

load_dotenv()
app= Flask(__name__)

@app.route("/createJIRA", methods = ['POST'])
def createJIRA():
    domain = os.getenv("JIRA_DOMAIN")
    api_token = os.getenv("JIRA_API_TOKEN")
    email = os.getenv("JIRA_EMAIL")
    
    url = "https://"+domain+".atlassian.net/rest/api/3/issue"

    auth = HTTPBasicAuth(email, api_token)

    headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
    }

    payload = json.dumps( {
    "fields": {
        
        
        "description": {
        "content": [
            {
            "content": [
                {
                "text": "My hosted Jira ticket",
                "type": "text"
                }
            ],
            "type": "paragraph"
            }
        ],
        "type": "doc",
        "version": 1
        },
        
        "issuetype": {
        "id": "10004"
        },
        
        "project": {
        "key": "KAN"
        },    
        "summary": "Hosted on AWS JIRA ticket from Peris",
        
    },
    "update": {}
    } )

    response = requests.request(
    "POST",
    url,
    data=payload,
    headers=headers,
    auth=auth
    )

    return json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": "))

app.run()