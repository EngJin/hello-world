# Loan Reminder

A Python tool to remind you about upcoming BA and loan payments via WhatsApp and desktop popup.

## Features

- Supports **monthly**, **quarterly**, and **yearly** payment schedules
- Choose how many **days before** the due date to send the reminder
- Sends via **WhatsApp** (opens WhatsApp Web) and/or **desktop popup**

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### 1. Add a loan

```bash
python add_loan.py
```

Follow the prompts to enter:
- Loan name (e.g. Car Loan - Maybank)
- Amount (RM)
- Frequency: `monthly` / `quarterly` / `yearly`
- First due date (e.g. `2026-07-15`)
- How many days before to remind (e.g. `3`)
- WhatsApp phone number (e.g. `+60123456789`)
- Reminder channel: `whatsapp`, `popup`, or both

### 2. Check reminders

Run this every morning to check if any reminders are due:

```bash
python check_reminders.py
```

If a payment is due within your chosen reminder window, it will:
- Send a WhatsApp message via WhatsApp Web
- Show a desktop popup notification

## Loan data

All loans are stored in `loans.json`. You can edit this file directly if needed.

## WhatsApp note

WhatsApp reminders use [pywhatkit](https://github.com/Ankit404butfound/PyWhatKit), which opens WhatsApp Web in your browser. Make sure you are logged in to WhatsApp Web before running the check.
