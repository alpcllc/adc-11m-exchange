"""Mock Gmail and Google Calendar dashboard.

This first version is intentionally read-only and uses local sample data only.
It does not connect to Gmail, Google Calendar, or any external service.
"""

from datetime import date

import streamlit as st


TODAYS_EVENTS = [
    {
        "time": "9:00 AM",
        "title": "Product standup",
        "attendees": "Alex, Morgan, Priya",
        "location": "Google Meet",
    },
    {
        "time": "11:30 AM",
        "title": "Client onboarding review",
        "attendees": "ADC team, Client success",
        "location": "Conference Room B",
    },
    {
        "time": "3:00 PM",
        "title": "Calendar dashboard planning",
        "attendees": "Engineering",
        "location": "Zoom",
    },
]

IMPORTANT_EMAILS = [
    {
        "from": "Dana Lee",
        "subject": "Contract review needed before Friday",
        "received": "8:12 AM",
        "summary": "Requests final review of revised terms and highlights two sections needing approval.",
    },
    {
        "from": "Operations Team",
        "subject": "Service window confirmation",
        "received": "10:04 AM",
        "summary": "Confirms the proposed maintenance window and asks for acknowledgement.",
    },
]

EMAILS_NEEDING_RESPONSE = [
    {
        "from": "Jordan Smith",
        "subject": "Can we move tomorrow's sync?",
        "priority": "Medium",
        "recommended_action": "Confirm availability and propose two alternate times.",
    },
    {
        "from": "Finance Desk",
        "subject": "Missing invoice details",
        "priority": "High",
        "recommended_action": "Send the project code and billing contact.",
    },
]

FOLLOW_UP_ITEMS = [
    "Send meeting notes from the client onboarding review.",
    "Check whether Dana approved the contract language.",
    "Confirm the maintenance window with Operations Team.",
    "Prepare agenda for tomorrow's product review.",
]

SUGGESTED_DRAFT_REPLIES = [
    {
        "to": "Jordan Smith",
        "subject": "Re: Can we move tomorrow's sync?",
        "draft": "Hi Jordan, tomorrow still works on my side, but I can also do 10:30 AM or 2:00 PM if either is better for you. Let me know what works best.",
    },
    {
        "to": "Finance Desk",
        "subject": "Re: Missing invoice details",
        "draft": "Hi Finance Team, thanks for the reminder. The project code is ADC-2026-DASH, and the billing contact is billing@example.com. Please let me know if you need anything else.",
    },
]


def render_email_card(email: dict[str, str]) -> None:
    """Render a simple read-only email summary card."""
    with st.container(border=True):
        st.subheader(email["subject"])
        st.caption(f"From: {email['from']}")
        if "received" in email:
            st.caption(f"Received: {email['received']}")
        if "priority" in email:
            st.caption(f"Priority: {email['priority']}")
        if "summary" in email:
            st.write(email["summary"])
        if "recommended_action" in email:
            st.write(f"Recommended action: {email['recommended_action']}")


def main() -> None:
    st.set_page_config(page_title="Mail & Calendar Dashboard", page_icon="📬", layout="wide")

    st.title("📬 Mail & Calendar Dashboard")
    st.caption("Mock read-only dashboard for Gmail and Google Calendar data.")
    st.info(
        "This prototype uses sample data only. It does not connect to Gmail, "
        "Google Calendar, or any external API yet."
    )

    st.header(f"Today's calendar events — {date.today().strftime('%B %d, %Y')}")
    for event in TODAYS_EVENTS:
        with st.container(border=True):
            st.subheader(f"{event['time']} — {event['title']}")
            st.write(f"Attendees: {event['attendees']}")
            st.write(f"Location: {event['location']}")

    left, right = st.columns(2)

    with left:
        st.header("Important emails")
        for email in IMPORTANT_EMAILS:
            render_email_card(email)

        st.header("Follow-up items")
        for item in FOLLOW_UP_ITEMS:
            st.checkbox(item, value=False, disabled=True)

    with right:
        st.header("Emails needing response")
        for email in EMAILS_NEEDING_RESPONSE:
            render_email_card(email)

        st.header("Suggested draft replies")
        for draft in SUGGESTED_DRAFT_REPLIES:
            with st.container(border=True):
                st.subheader(draft["subject"])
                st.caption(f"To: {draft['to']}")
                st.text_area("Draft reply", draft["draft"], height=120, disabled=True)


if __name__ == "__main__":
    main()
