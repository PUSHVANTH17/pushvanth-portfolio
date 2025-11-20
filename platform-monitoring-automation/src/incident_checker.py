from servicenow_api import get_incidents
from email_notifier import send_email

def detect_high_priority_incidents():
    incidents = get_incidents()
    high_priority = [i for i in incidents if str(i.get('priority','')) in ('1','P1')]
    if high_priority:
        send_email(
            subject="URGENT: Critical Incident Detected",
            message=f"{len(high_priority)} high priority incidents found."
        )

if __name__ == "__main__":
    detect_high_priority_incidents()
