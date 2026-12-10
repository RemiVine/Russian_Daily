#!/usr/bin/env python3
"""Send the same dated exercise set that is available in the standalone app.
No external libraries. SMTP credentials are read from environment variables.
Use --dry-run to preview without opening a network connection.
"""
import argparse
import datetime as dt
import json
import os
import smtplib
import ssl
from email.message import EmailMessage
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]

def get_daily(bank, day):
    index = (day - dt.date.fromisoformat(bank['epoch'])).days % len(bank['plans'])
    by_id = {q['id']: q for q in bank['questions']}
    return [by_id[i] for i in bank['plans'][index]]

def daily_link(url, day):
    parts = urlsplit(url)
    if parts.scheme != 'https' or not parts.netloc or parts.username or parts.password:
        raise ValueError('QUIZ_URL must be a public HTTPS URL with no credentials.')
    args = [(k, v) for k, v in parse_qsl(parts.query) if k != 'day']
    args.append(('day', day.isoformat()))
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(args), ''))

def body_for(bank, day, url):
    questions = get_daily(bank, day)
    lines = [f'Доброе утро! — Good morning!', '',
             f'Your Russian practice for {day.strftime("%A, %d %B %Y")}:',
             '10 short activities · about 10–15 minutes, plus listening replay time.', '',
             'Open your exact daily set:', daily_link(url, day), '',
             'A little preview (answers are in the app):']
    preview = [questions[0], next(q for q in questions if q['mode'] == 'Grammar')]
    for i, q in enumerate(preview, 1):
        lines += ['', f'{i}. {q["q"]}']
        if q['type'] == 'mcq':
            lines += [f'   {chr(65+j)}. {opt}' for j, opt in enumerate(q['options'])]
    writing = next(q for q in questions if q['mode'] == 'Writing')
    lines += ['', f'Writing mini-challenge: {writing["q"]}', '',
              'Today’s two listening questions use the same original recording. Internet is required for source audio; open the app to listen, answer and review. If the recording is unavailable, you may replace it without penalty.', '',
              'Удачи! — Good luck!', 'Русский каждый день']
    return '\n'.join(lines)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--date', help='ISO date (YYYY-MM-DD), defaults to today in the app time zone')
    parser.add_argument('--dry-run', action='store_true', help='Print message, do not send email')
    args = parser.parse_args()
    bank = json.loads((ROOT / 'bank.json').read_text(encoding='utf-8'))
    day = dt.date.fromisoformat(args.date) if args.date else dt.datetime.now(ZoneInfo(bank['timezone'])).date()
    dry_run = args.dry_run or os.environ.get('DRY_RUN', '').lower() == 'true'
    url = os.environ.get('QUIZ_URL') or ('https://example.github.io/russian-daily/' if dry_run else '')
    if not url:
        raise SystemExit('Set QUIZ_URL before enabling email delivery.')
    subject = f'Русский каждый день · {day.isoformat()}'
    body = body_for(bank, day, url)
    if dry_run:
        print('DRY RUN — NO EMAIL SENT\nSubject:', subject, '\n\n' + body)
        return
    required = ['SMTP_HOST', 'SMTP_PORT', 'SMTP_USER', 'SMTP_PASSWORD', 'MAIL_TO']
    missing = [k for k in required if not os.environ.get(k)]
    if missing:
        raise SystemExit('Missing configuration: ' + ', '.join(missing))
    host = os.environ['SMTP_HOST']; port = int(os.environ['SMTP_PORT'])
    user = os.environ['SMTP_USER']; password = os.environ['SMTP_PASSWORD']; target = os.environ['MAIL_TO']
    msg = EmailMessage(); msg['Subject'] = subject; msg['From'] = user; msg['To'] = target; msg.set_content(body)
    context = ssl.create_default_context()
    if port == 465:
        with smtplib.SMTP_SSL(host, port, context=context, timeout=30) as client:
            client.login(user, password)
            client.send_message(msg)
    elif port == 587:
        with smtplib.SMTP(host, port, timeout=30) as client:
            client.ehlo(); client.starttls(context=context); client.ehlo()
            client.login(user, password)
            client.send_message(msg)
    else:
        raise SystemExit('Use port 465 (TLS) or 587 (STARTTLS). Unencrypted SMTP is not supported.')
    print('SMTP server accepted daily reminder for', day.isoformat())

if __name__ == '__main__':
    main()
