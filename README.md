# Русский каждый день — Russian daily practice

## Version 2 · Real Russian voices

The synthetic recordings from version 1 have been removed. To update an existing GitHub repository, overwrite `index.html`, `bank.json`, `README.md` and the two scripts in `scripts/` with this package. The workflow and SMTP settings are unchanged. Keep your existing GitHub Pages URL and secrets. Export a progress backup before updating; the app retains its original browser-storage key and old question IDs. A different file path or site origin may need an import. Archived old synthetic listening items no longer enter new sessions. Do not upload the separate personal HTML containing supplied recordings to a public repository.

A personal, standalone course companion based on four Russian course summaries (Sep–Dec 2025, Jan–Mar 2026, Apr–Jul 2026, Fall 2026). Instructions are in English; exercise material is in Russian and English. Core practice is elementary with selected more demanding topics from the notes; this is not a formal level assessment.

## Start now — no account needed

Open `index.html` in a recent browser (Chrome, Firefox, Safari or Edge). The text exercises, vocabulary and grammar guide are self-contained. Original audio and video play from their source websites (internet required), and may be affected by the provider’s playback or regional restrictions. Third-party players load only when you request them. Some sources open in a separate tab. Your private files can be selected locally, and the separate personal HTML embeds eight excerpts for offline listening. No login or app server is required. On some devices, a file preview may not execute JavaScript; open the file in an actual browser, or use GitHub Pages.

Use **Today → Start daily practice**. A set has 10 activities: 3 vocabulary items, 3 grammar items, 2 listening questions on the same recorded excerpt, 1 reading question and 1 short writing exercise. On each question select/type an answer, check it, read the feedback and proceed. Writing uses a model and a self-assessment checklist rather than an automated grammar grader.

- **Practice:** select skill, topic, difficulty and session size (5–30).
- **Vocabulary:** search 412 words and expressions, look up exact human pronunciation recordings on Wikimedia Commons, flip flashcards, and add words to review. Exact recordings are not guaranteed for every word or phrase.
- **Grammar guide:** visual rules, examples, and links back to corresponding practice topics.
- **Progress:** review missed/due questions, inspect the writing journal and export/import progress. The review intervals are 1, 3, 7, 14 and 30 days after successive correct answers; a mistake is due again immediately. A marked word adds its typed recall item to the review queue.
- **Listening studio:** 42 source-based lessons and 115 original comprehension questions. Choose an original recorded excerpt, listen twice and answer, then check the explanation and source transcript if available. The first-year textbook *Между нами* uses its original SoundCloud players; Russian for Free opens at the source page; Business Russian uses original MP3 links; Easy Russian uses YouTube embeds. Direct audio and local recordings offer speed buttons. Provider-controlled players may have their own speed controls. If a recording cannot play, use the original source or replace the question with reading without penalty.
- **Word listening:** optional practice uses an exact-match lookup of human recordings on Wikimedia Commons (including Lingua Libre), with source and licence links; no synthetic fallback. If an exact recording is missing or blocked, skip it without penalty.
- **Private listening:** eight guided tasks based on the seven supplied video soundtracks and the first minute of the supplied song. These are self-assessed, with no fabricated transcripts or answer keys. The public app lets you select your own audio or video files locally. The personal edition includes the extracted audio. Private notes stay in browser storage and are not part of the original progress backup.
- **Typed responses:** punctuation, case, acute stress and ё/е differences are ignored; exact course forms are expected. Legitimate alternative translations or word orders may not be accepted. Open writing is self-assessed.
- **Storage:** all progress and writing are stored in the browser's local storage. They do not sync across devices; export/import a JSON backup. Clearing browser/site data deletes local progress. Do not commit your progress backup or writing journal to a public repo.

## Publish on GitHub Pages (recommended)

1. Create a repository named `russian-daily` (a public repo is simplest for GitHub Pages). It will contain the app but not the original course documents, email address or credentials.
2. Extract the ZIP and upload all contents into the repository root, including the hidden `.github/workflows/daily-russian.yml` and `.nojekyll`. Use the web UI's Add file → Upload files or Git from your computer; make sure the workflow is in its exact nested directory. Commit to your default branch (normally `main`).
3. Go to repository **Settings → Pages → Build and deployment → Source: Deploy from a branch**. Choose `main` and `/(root)`, then Save. Use the actual URL GitHub reports (for example `https://YOUR-USERNAME.github.io/russian-daily/`).
4. Open it on your phone or computer. Bookmark it or add it to your device home screen from your browser. The URL can include `?day=2026-12-10` to select that exact date's set.

If you only want the practice app, upload `index.html` alone and skip email setup. If you want the daily emails, upload the entire bundle.

GitHub documentation: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

## Optional daily email reminder (one-time setup)

The included workflow is scheduled for **08:15 Asia/Nicosia** every day and is **disabled for automatic delivery until you explicitly set `ENABLE_DAILY_EMAIL=true`**. It emails the exact date-specific practice link plus two sample questions and that day's writing prompt. The email does not contain solutions. No email has been sent yet.

The script uses authenticated SMTP over TLS and requires a sending account you control. A personal Gmail account with a separate app password is one option (subject to account eligibility). Your university mailbox can be the **recipient**, even if your sender is different. You do not need to use or disclose the password of the recipient mailbox.

### Configure GitHub secrets and variables

On your repository go to **Settings → Secrets and variables → Actions**. Under **Secrets**, click **New repository secret** for each of the following (do not add these to code):

| Repository secret | Value |
| --- | --- |
| `SMTP_USER` | Sender's email address or SMTP login (e.g., your personal Gmail address) |
| `SMTP_PASSWORD` | Sender's dedicated app password or SMTP credential (never your normal password) |
| `MAIL_TO` | Your preferred recipient address (the address you provided) |

Under **Variables**, click **New repository variable** for each:

| Repository variable | Value |
| --- | --- |
| `QUIZ_URL` | Actual GitHub Pages URL, e.g. `https://YOUR-USERNAME.github.io/russian-daily/` |
| `SMTP_HOST` | `smtp.gmail.com` for Gmail, otherwise the approved SMTP host from your provider |
| `SMTP_PORT` | `465` for TLS, or `587` for STARTTLS |
| `ENABLE_DAILY_EMAIL` | `false` initially; change to `true` after a successful test |

For Gmail: enable 2-step verification, then create an app password at https://myaccount.google.com/apppasswords if your account permits it. Google may restrict app passwords for managed or protected accounts. Prefer a separate account/credential for this task, revoke the password when no longer needed, and never put it in a public repo. If your provider does not allow SMTP authentication, use a supported SMTP service; the workflow is not an OAuth mail client. See https://support.google.com/accounts/answer/185833.

### Test and enable

1. Go to **Actions → Daily Russian practice email → Run workflow** on the default branch. Keep `dry_run` checked. The log shows the email content with the chosen date and URL but sends nothing. Confirm that the link opens the correct daily set.
2. Run the workflow again, this time uncheck `dry_run`. Verify that the message arrives (check spam). SMTP acceptance is not a guarantee of inbox delivery.
3. Set `ENABLE_DAILY_EMAIL` to `true` under repository variables. The scheduled job will now send one reminder per scheduled run. The same daily set is chosen deterministically by date on all devices, not by browser state. Review items are local to the device and are not emailed.
4. To stop email delivery, set `ENABLE_DAILY_EMAIL=false` or disable the workflow in Actions. To change the time, edit `cron` and optionally `timezone` in `.github/workflows/daily-russian.yml`. `15 8 * * *` means 08:15 in the configured time zone. If you change the timezone, change `timezone` in `bank.json` and run the rebuild script so both app and email use the same calendar. GitHub schedules can run late and scheduled workflows in inactive public repositories may be disabled after 60 days without repository activity. You may need to re-enable them.

GitHub schedule docs: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onschedule

## What's inside

| File | Purpose |
| --- | --- |
| `index.html` | Browser app (HTML, CSS, JS, question data, source players) |
| `bank.json` | Editable question bank and 365 date-indexed practice sets; also read by the mail script |
| `.github/workflows/daily-russian.yml` | Optional scheduled and manual reminder workflow |
| `scripts/send_daily.py` | Standard-library Python SMTP mailer; dry-run mode |
| `scripts/rebuild_html.py` | Copies changes in bank.json into index.html, validates media and daily plan references |
| `.nojekyll` | Keeps Pages publishing simple |

The active bank has 2,304 exercises: 1,310 vocabulary, 361 grammar, 72 reading, 115 source-based listening, 412 optional word listening and 34 open writing. In addition, eight private guided tasks and eight extended source activities are available in Listening studio. The 88 former synthetic passage listening/dictation exercises are archived (IDs retained for progress compatibility); 452 synthetic audio files were removed. All 365 dated sets contain ten questions, including two questions from the same original recording (39 rotating core excerpts). Three longer or more advanced sources remain in the optional studio. Each of the 16 topic sections identifies its course source. Minor source typos or oversimplified grammar rules are clarified in the Grammar guide.

## Make changes later

Edit `bank.json` in a text editor. It contains `topics`, `vocab`, `questions`, `plans`, `epoch`, and `timezone`. A multiple-choice question uses `answer` as a zero-based index into `options`; a typed question has an `answers` list; a writing prompt has a `model` and `explain` (checklist). Preserve stable `id` values so existing progress and daily links still work. New exercise IDs can be used in custom practice automatically; add them to the `plans` arrays to include them in the fixed daily sessions. New source-based listening questions have `mediaId`, referencing an entry in `media`. Each media entry has a `kind` (`soundcloud`, `audio`, `page`, or `youtube`), a source URL and its question IDs. Respect recording licences and use publisher-provided players or links. Do not rehost third-party material without permission. New words need unique IDs and matching exercise IDs if you want Review buttons to work.

Run `python3 scripts/rebuild_html.py` from the repository folder to update the standalone HTML after changing the bank. Commit both files. To preview email locally without credentials:

```bash
python3 scripts/send_daily.py --dry-run --date 2026-12-10
```

Optional reference resources are in the app's grammar guide (OpenRussian, Russian for Everyone, Russian for Free, and the A1 grammar outline).

## Audio verification and limitations

The original source pages, transcripts and available player references were researched. Live playback of external hosts and exact Commons vocabulary coverage could not be tested from the restricted build environment. The browser interface, question navigation, source URL construction, no-penalty replacement, shared excerpt across successive questions, storage and local audio playback were tested in isolated Chromium with simulated storage. External recordings may change or become unavailable. Source links are provided as a fallback. The personal audio excerpts are for personal study; the public ZIP contains no supplied media or copied online recording files. The song is a listening challenge, not an elementary dialogue.
