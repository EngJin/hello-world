"""Add or remove loans interactively."""

import json
import os
from datetime import datetime

LOANS_FILE = os.path.join(os.path.dirname(__file__), "loans.json")


def load_loans():
    with open(LOANS_FILE) as f:
        return json.load(f)


def save_loans(loans):
    with open(LOANS_FILE, "w") as f:
        json.dump(loans, f, indent=2)


def list_loans(loans):
    if not loans:
        print("No loans saved yet.")
        return
    print("\n--- Your Loans ---")
    for i, loan in enumerate(loans, 1):
        print(f"{i}. {loan['name']}")
        print(f"   Amount     : RM {loan['amount']:,.2f}")
        print(f"   Frequency  : {loan['frequency'].capitalize()}")
        print(f"   Start date : {loan['start_date']}")
        print(f"   Remind     : {loan['remind_days_before']} days before due")
        print(f"   Phone      : {loan['phone']}")
        print(f"   Channel    : {', '.join(loan['channel'])}")
        print()


def add_loan():
    print("\n--- Add New Loan ---")
    name = input("Loan name (e.g. Car Loan - Maybank): ").strip()
    amount = float(input("Loan amount (RM): ").strip())

    print("Frequency options: monthly / quarterly / yearly")
    frequency = input("Frequency: ").strip().lower()
    while frequency not in ("monthly", "quarterly", "yearly"):
        frequency = input("Please enter monthly, quarterly, or yearly: ").strip().lower()

    start_date = input("First due date (YYYY-MM-DD, e.g. 2026-07-15): ").strip()
    try:
        datetime.strptime(start_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Loan not saved.")
        return

    remind_days = int(input("Remind how many days before due? (e.g. 3): ").strip())

    phone = input("WhatsApp phone number with country code (e.g. +60123456789): ").strip()

    print("Channel options: whatsapp, popup (or both, comma-separated)")
    channel_input = input("Channel(s): ").strip().lower()
    channel = [c.strip() for c in channel_input.split(",") if c.strip() in ("whatsapp", "popup")]
    if not channel:
        channel = ["popup"]

    loan = {
        "name": name,
        "amount": amount,
        "start_date": start_date,
        "frequency": frequency,
        "remind_days_before": remind_days,
        "phone": phone,
        "channel": channel,
    }

    loans = load_loans()
    loans.append(loan)
    save_loans(loans)
    print(f"\nLoan '{name}' saved successfully!")


def remove_loan():
    loans = load_loans()
    list_loans(loans)
    if not loans:
        return
    try:
        choice = int(input("Enter loan number to remove: ").strip())
        removed = loans.pop(choice - 1)
        save_loans(loans)
        print(f"Removed '{removed['name']}'.")
    except (ValueError, IndexError):
        print("Invalid choice.")


def main():
    while True:
        print("\n=== Loan Reminder Manager ===")
        print("1. List loans")
        print("2. Add loan")
        print("3. Remove loan")
        print("4. Exit")
        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            list_loans(load_loans())
        elif choice == "2":
            add_loan()
        elif choice == "3":
            remove_loan()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
