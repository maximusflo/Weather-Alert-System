import os
import requests
import pandas as pd
from utils import define_tornado

unique_ids = set()

def get_alerts(csv_path):                # https://api.weather.gov/alerts/active?status=actual&message_type=alert <- use for all US alerts
    try:                                 # https://api.weather.gov/alerts/active/area/MN <- use this for MN alerts or replace /MN with any state's abbreviation
        response = requests.get(
            'https://api.weather.gov/alerts/active?status=actual&message_type=alert',
            headers={'user-agent': 'weather-alert-project'}, 
            timeout=10
        )
    except requests.RequestException:
        return []
    
    if response.status_code != 200:
        print(f'{response.status_code} Error')
        return []

    data = response.json()
    alerts = data.get('features', [])
    fullmessage = []

    if os.path.exists(csv_path):
        storm_warnings_data = pd.read_csv(csv_path)
        unique_ids.update(storm_warnings_data['ID'].tolist())
    else:
        storm_warnings_data = pd.DataFrame(columns=['NAME', 'ID', 'TIME', 'SEVERITY', 'CERTAINTY', 'HEADLINE', 'DESCRIPTION'])
        storm_warnings_data.to_csv(csv_path, index=False)

    target_events = {
        'Tornado Warning',
        'Severe Thunderstorm Warning'
    }


    for a in alerts:
        alert_id = a['id']

        if alert_id in unique_ids:
            continue

        props = a['properties']

        if props['event'] not in target_events:
            continue

        alert_name = str(props['event']).upper()
        headline_lower = props.get('headline', 'NA').lower()
        description_lower = props.get('description', 'NA').lower()

        tornado = define_tornado(headline_lower, description_lower)

        if props['event'] == 'Tornado Warning':
            alert_name = tornado.upper() + ' ' + alert_name
        if tornado == 'TORNADO EMERGENCY':
            alert_name = tornado

        body = ''
        body += alert_name + '\n'

        if props['event'] == 'Severe Thunderstorm Warning':
            param = props.get('parameters', {})
            wind = str(param.get('maxWindGust', 'Unknown')).replace("['", '').replace("']", '')
            hail = str(param.get('maxHailSize', 'Unknown')).replace("['", '').replace("']", '')
            body += '- Wind: ' + wind + '\n'
            body += '- Hail: ' + hail + '"\n'

        body += '- Affected Areas: ' + props.get('areaDesc', 'Unknown') + '\n'
        body += '- Description:\n' + props.get('description', 'Unknown').replace('\n', ' ').replace('*', '\n\n*')

        if alert_id not in storm_warnings_data['ID'].values:
            fullmessage.append({
                'event': alert_name,
                'body': body
            })
            unique_ids.add(alert_id)

            df = pd.DataFrame([{
                'NAME' : props['event'],
                'ID' : a['id'],
                'TIME' : props['effective'],
                'SEVERITY' : props['severity'],
                'CERTAINTY' : props['certainty'],
                'HEADLINE' : props['headline'],
                'DESCRIPTION' : props['description']
            }])
            df.to_csv(csv_path, mode='a', header=False, index=False)
                
    return fullmessage