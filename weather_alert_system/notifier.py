import smtplib
from email.mime.text import MIMEText

def send_email(email, email_pass, alerts):
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(email, email_pass)
        for alert in alerts:
            msg = MIMEText(alert['body'])
            msg['Subject'] = alert['event']
            msg['From'] = email
            msg['To'] = email
            smtp.send_message(msg)
            print(f'  *Email sent for new {alert["event"]}')