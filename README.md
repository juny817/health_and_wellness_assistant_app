# Health and Wellness Assistant App

## Author
Ng Jun Yong – ngjy-wm23@student.tarc.edu.my

## Project Overview
The Health and Wellness Assistant App is a Tkinter-based desktop application that allows users to track healthy habits, and have many useful features such as BMI & Calories Calculator, medication reminder, and etc. It is designed to promote healthier lifestyle habits by visualizing trends and encouraging consistency.

## Features
- BMI & Calorie Calculator
- Medication Reminder
- Daily Wellness Log (Hydration, Meals, Mood, Sleep)
- Step Counter Log
- Mental Health Journal

## Screenshots
<img src="assets/screenshots/dwl_menu.png" alt="Daily Wellness Log - Menu" width="400"/>
<img src="assets/screenshots/mood_record.png" alt="Daily Wellness Log - Mood Record" width="400"/>
<img src="assets/screenshots/mood_history.png" alt="Daily Wellness Log - Mood History" width="400"/>

## Project Structure
```text
.  
├── app/                # Core application modules  
├── assets/             # Images, icons, and other static files  
├── config/             # Configuration files (e.g., settings)  
├── data/               # Local data storage (e.g., user logs)  
├── logs/               # Test result and logs are recorded in logs/app.log  
├── tests/              # Unit tests for various modules  
├── utils/              # Helper and logging utilities  
└── main.py             # Application entry point
```

## Installation Requirements
This project uses only Python standard libraries (e.g., tkinter, unittest). No third-party packages are required.

## How to Run the Application
1. Go to the root directory.
2. Run this command `python main.py`

## How to run unit test
1. Go to the root directory
2. run this command `python -m unittest discover -s tests -p "test_*.py`

## Logging
- To **disable file logging**, open `config/settings.py` and set `AppInfo.LOG_TO_FILE = False`.
- To **suppress debug-level messages**, set `AppInfo.DEBUG = False`. This will display only messages at `INFO` level and above.
