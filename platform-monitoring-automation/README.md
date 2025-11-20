# platform-monitoring-automation

Platform Monitoring & Early Incident Detection Automation

This project automatically scans application logs and ServiceNow incidents using Python and triggers alerts via Microsoft Teams webhook and email when anomalies are detected. It is a demonstrative, GitHub-ready repo to showcase monitoring, automation, and integrations relevant to operational excellence roles.

## Structure
- src/ - Python scripts (ServiceNow API helper, incident checker, notifier)
- dashboards/ - placeholder for Power BI file (add .pbix if available)
- docs/ - architecture and workflow diagrams (placeholder PNGs)
- requirements.txt - Python dependencies

## How to run (local demo)
1. Install requirements: `pip install -r requirements.txt`
2. Configure ServiceNow credentials in `src/servicenow_api.py`
3. Run: `python src/incident_checker.py`

## Skills showcased
- ServiceNow REST API integration
- Alerting workflows, email/Teams webhook
- Monitoring & observability basics
