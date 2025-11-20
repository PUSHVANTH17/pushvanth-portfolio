import smtplib
from email.mime.text import MIMEText

def send_email(subject, message, to_addrs=['ops@example.com']):
    msg = MIMEText(message)
    msg['Subject'] = subject
    msg['From'] = 'noreply@example.com'
    msg['To'] = ', '.join(to_addrs)
    # Note: configure SMTP server for real use
    print(f"send_email simulated: {subject} -> {to_addrs}")
