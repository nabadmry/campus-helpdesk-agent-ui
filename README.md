# Campus Helpdesk Agent (UI Enhanced)

This is an AI-powered campus helpdesk agent with improved UI/UX.

## Features
- Chat bubbles (user/agent)
- Quick action buttons
- Dark mode toggle
- Knowledge base with timetable, events, faculty, FAQ

## Run Locally
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export FLASK_APP=app.py
export FLASK_DEBUG=1
flask run --port=8000
```

Visit http://127.0.0.1:8000
