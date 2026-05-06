# Mail Calendar Dashboard

codex/review-repository-structure-3pua60
This folder contains the first simple version of a future read-only Gmail and Google Calendar dashboard.

The current app is a Python Streamlit prototype that uses sample/mock data only. It does not connect to Gmail, Google Calendar, Google APIs, or any external service yet.

## What it shows

- Today's calendar events
- Important emails
- Emails needing response
- Follow-up items
- Suggested draft replies

## Run locally

From this folder:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Or from the repository root:

```bash
pip install -r mail_calendar_dashboard/requirements.txt
streamlit run mail_calendar_dashboard/app.py
```

## Current limitations

- Uses hard-coded mock data only.
- Read-only UI; it does not send emails, update events, or mark tasks complete.
- No OAuth, Gmail API, or Google Calendar API integration has been added yet.

This folder is reserved for a future read-only Gmail and Google Calendar dashboard.

The planned dashboard will provide a separate interface for viewing Gmail messages and Google Calendar events without modifying, sending, deleting, or otherwise changing user data.

No application code has been built here yet.
main 
