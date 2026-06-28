"""Check all loans and send reminders if due soon."""

import json
import os
from datetime import date, datetime
from dateutil.relativedelta import relativedelta

try:
    import pywhatkit
    WHATSAPP_AVAILABLE = True
except ImportError:
    WHATSAPP_AVAILABLE = False

try:
    from plyer import notification
    POPUP_AVAILABLE = True
except ImportError:
    POPUP_AVAILABLE = False

LOANS_FILE = os.path.join(os.path.dirname(__file__), "loans.json")


def load_loans():
    with open(LOANS_FILE) as f:
        return json.load(f)


def next_due_date(start_date_str, frequency):
    """Calculate the next due date from today."""
    start = datetime.strptime(start_date_str, "%Y-%m-%d").date()
    today = date.today()

    if frequency == "monthly":
        delta = relativedelta(months=1)
    elif frequency == "quarterly":
        delta = relativedelta(months=3)
    elif frequency == "yearly":
        delta = relativedelta(years=1)
    else:
        return None

    due = start
    while due <= today:
        due += delta
    return due


def send_whatsapp(phone, message):
    if not WHATSAPP_AVAILABLE:
        print("  [WhatsApp] pywhatkit not installed. Run: pip install pywhatkit")
        return
    now = datetime.now()
    # Send 1 minute from now
    hour = now.hour
    minute = now.minute + 2
    if minute >= 60:
        minute -= 60
        hour += 1
    print(f"  [WhatsApp] Opening WhatsApp Web to send to {phone}...")
    pywhatkit.sendwhatmsg(phone, message, hour, minute, wait_time=15, tab_close=True)


def send_popup(title, message):
    if not POPUP_AVAILABLE:
        print("  [Popup] plyer not installed. Run: pip install plyer")
        print(f"  [Popup] Message: {message}")
        return
    notification.notify(
        title=title,
        message=message,
        app_name="Loan Reminder",
        timeout=10,
    )
    print(f"  [Popup] Notification sent.")


def check_and_remind():
    loans = load_loans()
    today = date.today()
    reminded = 0

    print(f"\nChecking reminders for {today}...\n")

    for loan in loans:
        due = next_due_date(loan["start_date"], loan["frequency"])
        if due is None:
            continue

        days_until = (due - today).days
        remind_when = loan["remind_days_before"]

        print(f"Loan     : {loan['name']}")
        print(f"Due date : {due} ({days_until} days away)")

        if days_until <= remind_when:
            message = (
                f"Reminder: Your {loan['frequency']} loan payment for "
                f"'{loan['name']}' (RM {loan['amount']:,.2f}) is due on {due} "
                f"({days_until} day(s) away). Please make your payment on time!"
            )
            print(f"Sending reminder via: {', '.join(loan['channel'])}")

            if "whatsapp" in loan["channel"]:
                send_whatsapp(loan["phone"], message)

            if "popup" in loan["channel"]:
                send_popup(f"Loan Due Soon: {loan['name']}", message)

            reminded += 1
        else:
            print(f"No reminder needed yet (remind at {remind_when} days before).")

        print()

    if reminded == 0:
        print("No reminders to send today.")
    else:
        print(f"Done. {reminded} reminder(s) sent.")


if __name__ == "__main__":
    check_and_remind()
