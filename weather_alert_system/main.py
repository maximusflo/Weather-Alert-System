import os
import time
from dotenv import load_dotenv
from alerts import get_alerts
from notifier import send_email

BASE_DIR = os.path.dirname(__file__)
CSV_PATH = os.path.join(BASE_DIR, 'data', 'storm_warnings.csv')

load_dotenv()
EMAIL = os.getenv("WEATHER_EMAIL")
EMAIL_PASS = os.getenv("WEATHER_PASS")

def run():
    warnings = get_alerts(CSV_PATH)
    if warnings:
        try:
            send_email(EMAIL, EMAIL_PASS, warnings)
        except Exception as e:
            print('Failed to send email.')
    else:
        print(' No new warnings')

if __name__ == '__main__':
    while True:
        print(f'\n{time.ctime()}\n Checking for warnings...\n')
        run()
        time.sleep(60)