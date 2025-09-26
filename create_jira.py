from flask import Flask,request
import requests
from requests.auth import HTTPBasicAuth
import json
import os
from dotenv import load_dotenv

load_dotenv()
app= Flask(__name__)

@app.route("/createJIRA", methods = ['POST'])
def createJIRA():
    #github payload
    payload = request.json
    action = payload.get("action")
    comment = payload.get("comment", {}).get("body", "").strip()

    issue = payload.get("issue", {})
    issue_title = issue.get("title")
    issue_url = issue.get("html_url")

    #env params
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
                "text": "You've got a ticket from github issues for "+ issue_title + "Please check here for more details "+ issue_url,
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
        "summary": issue_title,
        
    },
    "update": {}
    } )
    if action == "created" and comment == "/jira":
        response = requests.request(
        "POST",
        url,
        data=payload,
        headers=headers,
        auth=auth
        )

        return json.dumps(json.loads(response.text), sort_keys=True, indent=4, separators=(",", ": "))
    else:         
        return {"message": "No action taken"}, 200
app.run(debug=True)