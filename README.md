# Google Forms Data Extractor (Drive + Forms API)

This project uses Google APIs to:
- List Google Forms from Google Drive
- Read form structure (questions) using Google Forms API
- Extract form responses using linked Google Sheets
- Export all data into structured JSON



## Features

- List all Google Forms in Google Drive
- Extract form metadata (title, ID, timestamps)
- Read form questions automatically
- Fetch form responses from linked Google Sheets
- Export results into JSON format



## Setup Instructions

### 1. Clone the project

```bash
git clone <repo-url>
cd forms-project
```

### 2. Create virtual environment
```bash 
python3 -m venv venv
```

### 3. Activate virtual environment (Linux)
```bash
source venv/bin/activate
```

### 5. Install dependencies
```bash
pip install google-auth google-auth-oauthlib google-api-python-client
```

### 6. Run the project
```bash
python3 main.py
```
