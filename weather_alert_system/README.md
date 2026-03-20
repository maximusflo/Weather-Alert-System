# Weather Warning Notifier
A Python project that fetches alerts from the National Weather Service (NWS), logs new alerts to a CSV, and sends email notifications for specific severe events such as tornadoes and severe thunderstorms.

## Features
- Fetches live alerts from the NWS API.
- Logs alerts to a CSV (`data/storm_warnings.csv`) to keep a record of past alerts.
- Sends email notifications for new tornado and severe thunderstorm warnings.
- Highlights "Tornado Emergency" and "Observed" vs "Radar Indicated" tornado warnings.

## Requirements
- Packages in `requirements.txt`

## Setup
1. Clone the repository:
```bash
git clone <your-repo-url>
cd <your-repo-folder>
```
2. Install dependencies:
```bash  
pip install -r requirements.txt
```
3. Create a `.env` file in the project root with email credentials:  
```env
WEATHER_EMAIL=your_email@gmail.com  
WEATHER_PASS=your_email_app_password
```
4. Make sure `data/` folder exists:
```bash
mkdir data
```

## Usage
Run the project:   
```bash
python main.py
```  
- The script checks for new alerts every 60 seconds.
- Alerts will be appended to `data/storm_warnings.csv`
- Emails will be sent for any new tornado or severe thunderstorm warnings

## Notes
- The `.env` file should not be pushed to GitHub. Include in `.gitignore`.
- Generate a Gmail **App Password**, not your main password.

## Author 
Max Floren  
University of St. Thomas  
Computer Science