# Technical College Help Desk

An Arabic web app where staff and students at a technical college report broken equipment, and IT admins track and resolve the reports.

Built with **Flask**, **SQLAlchemy** and **Flask-Login**, with a right-to-left Arabic interface and a **Plotly** chart of problem types for admins.

## Features

**For staff and students**
- Sign up and log in (passwords are hashed with Werkzeug)
- Report a problem: where it is (office, lab or lecture hall) and its number, the equipment type (desktop computer, projector or printer), a description and an optional photo
- Follow each request's status and message the IT team about it

**For admins**
- See every request in one dashboard
- Bar chart of requests by equipment type (Plotly)
- Reply on a request and mark it solved

## How it works

```mermaid
flowchart LR
    U[Staff / student] -->|report + photo| F[Flask routes<br/>Flask-WTF forms]
    A[Admin] --> F
    F --> L[Flask-Login<br/>sessions]
    F --> DB[(SQLite via SQLAlchemy<br/>User, Request, Message)]
    F --> UP[static/uploads<br/>photos]
    DB --> P[pandas + Plotly<br/>problem-type chart]
    P --> A
```

## Run it locally

```bash
git clone https://github.com/mohammed-elhaj/technical_college_helpdesk.git
cd technical_college_helpdesk
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

export SECRET_KEY=change-me              # signs session cookies
export ADMIN_PASSWORD=choose-a-password  # demo admin account, created on first run
python app.py
```

Open http://127.0.0.1:5000. The database (`helpdesk.db`) and the uploads folder are created on first run. The admin signs in as `admin@college.edu` (or `ADMIN_EMAIL`) with `ADMIN_PASSWORD`, which defaults to `admin123` if you don't set it.

## Tech stack

Python · Flask · Flask-SQLAlchemy · Flask-Login · Flask-WTF · SQLite · pandas · Plotly · Jinja2 · JavaScript

## Project structure

```
technical_college_helpdesk/
├── app.py          # app factory, login manager, first-run admin account
├── config.py       # settings (secret key and admin login from the environment)
├── models.py       # User, Request, Message
├── forms.py        # sign-up, login and request forms
├── routes.py       # pages, request handling, admin chart
├── templates/      # Arabic Jinja2 templates
└── static/         # CSS, admin JS, uploaded photos
```
