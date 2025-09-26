# Automate JIRA Ticket Creation with Python
A Flask-based microservice that automates the creation of JIRA tickets whenever a GitHub issue is flagged or commented with /createJIRA.
This makes it easy to bridge GitHub issue tracking with JIRA project management.

## Features

- Listens for a webhook event from GitHub.

- Automatically creates a new JIRA ticket via JIRA’s REST API.

- Uses environment variables (.env) to securely store credentials.

- Simple setup using Python + Flask
## Prerequisites
- Python 3.8+  

- A JIRA account with API access

- GitHub repository (to configure webhook)
## Setup
1. Clone this repository
    ```bash
    git clone https://github.com/ChepkemoiPeris/automate-jira-ticket-creation-with-python.git
    cd automate-jira-ticket-creation-with-python

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv myenv
   source venv/bin/activate

3. Install dependencies:
    ```bash
    pip install -r requirements.txt

4. Configure environment variables
- Copy .env.example → .env

- Update with your credentials:
    ```bash
    JIRA_DOMAIN=your-domain
    JIRA_EMAIL=your-email@example.com
    JIRA_API_TOKEN=your-api-token

5. Run the Flask app
    ```bash
    python app.py

6. Setup GitHub Webhook
- Go to your GitHub repository → Settings → Webhooks → Add webhook

- Point it to your hosted Flask app URL (e.g., https://your-server.com/createJIRA)

- Choose application/json content type

- Configure it to trigger when issues are commented on

 