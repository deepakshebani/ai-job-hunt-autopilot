<div align="center">

# AI Job Hunt Autopilot

**An AI-assisted pipeline that finds fresh jobs, writes a tailored ATS-ready resume for each one, tracks every application on a live dashboard, and reads your inbox for replies, with a human approving every submit.**

![Python](https://img.shields.io/badge/Python-3.10+-1e4d3b?logo=python&logoColor=white)
![python-docx](https://img.shields.io/badge/python--docx-resumes-22a35a)
![HTML/JS](https://img.shields.io/badge/Dashboard-HTML%20%2B%20JS-1d4f86)
![Claude](https://img.shields.io/badge/Agent-Claude-56307d)
![License](https://img.shields.io/badge/License-MIT-a2431f)

<img src="docs/images/dashboard.png" alt="Job Hunt Autopilot dashboard" width="900">

</div>

---

## Why I built this

Job hunting in sales and marketing is a volume game, but generic CVs get filtered out by ATS screening. Tailoring a resume, filling the form, logging it and checking replies takes 20–30 minutes per role. I wanted the quality of a hand-tailored application at the speed of automation, without fabricating anything and without giving up control.

**In 2 days it helped me send 40+ applications in Dublin, each with its own resume scoring 90%+ against the job ad. It checks my Gmail regularly, so every reply (interview, rejection or confirmation) lands on the dashboard without me lifting a finger.**

## What it does

| | Module | What it automates |
|---|---|---|
| 🔎 | [`job_search/`](job_search/) | Searches LinkedIn, IrishJobs, Jobs.ie and Indeed for roles posted in the last 24–48h, then drops roles needing a language you don't speak, a visa you don't hold, far-too-senior titles, and companies you've already applied to. |
| 📝 | [`resume_engine/`](resume_engine/) | Generates a one-column, ATS-safe `.docx` per job. Bullets follow Google's **X-Y-Z** formula, are chosen per role type (SDR, AE, account manager, marketing, field sales) and echo the job ad's wording. Scores keyword coverage and flags anything under 90%. |
| 📊 | [`dashboard/`](dashboard/) | A single-file web app: stat cards, weekly activity, reminders, drag-and-drop board, calendar, analytics, contacts, follow-up email drafts and 4 accent themes. Runs on claude.ai with a shared database, or locally in demo mode. |
| 📬 | [`gmail_tracker/`](gmail_tracker/) | Checks Gmail on a regular schedule (hourly by default), classifies application emails as positive / rejection / confirmation, maps them to the right application and moves its stage (Applied → Interview → Offer / Rejected). Ignores one-time codes and login links by design. |
| 🤖 | [`agent/PLAYBOOK.md`](agent/PLAYBOOK.md) | The operating rules the AI agent follows: what it may do on its own, and when it must stop and ask. |

## How it works

```mermaid
flowchart LR
    A[Job boards<br/>last 24-48h] -->|search.py| B{Filter<br/>language · visa ·<br/>seniority · duplicates}
    B --> C[Read job ad<br/>extract keywords]
    C -->|tailor.py| D[Tailored resume<br/>X-Y-Z bullets]
    D --> E{Keyword score<br/>≥ 90%?}
    E -- no --> C
    E -- yes --> F[Agent fills form<br/>in your browser]
    F --> G((You approve<br/>sign-ins · consent ·<br/>CAPTCHA))
    G --> H[Dashboard<br/>logs application]
    I[Gmail] -->|classify.py| H
    H --> J[Follow-ups · reminders<br/>analytics]
```

## Screenshots

| Dashboard | Applications board |
|---|---|
| ![Dashboard](docs/images/dashboard.png) | ![Board](docs/images/board.png) |
| **Calendar** | **Analytics** |
| ![Calendar](docs/images/calendar.png) | ![Analytics](docs/images/analytics.png) |
| **Dark mode + accent themes** | **Phone** |
| ![Dark](docs/images/dashboard-dark.png) | <img src="docs/images/mobile.png" width="260"> |

> All screenshots use fictional demo data.

## Quick start

```bash
git clone https://github.com/<your-username>/ai-job-hunt-autopilot.git
cd ai-job-hunt-autopilot
pip install -r requirements.txt

# 1. Generate tailored resumes from the sample profile + jobs
cd resume_engine
python tailor.py profiles/sample_profile.json "jobs/*.json"
#   [OK ] 100%  Sam_Rivera_Resume_Example_SaaS_SDR.docx
#   [OK ] 100%  Sam_Rivera_Resume_Example_Agency_Account_Manager.docx

# 2. Classify sample application emails
cd ../gmail_tracker
python classify.py
#   [+] Northwind SaaS   interview   Hi Sam, thanks for applying. We'd love to schedule a call...
#   [-] Bluepeak         rejected    ...we've decided not to move forward with your application...

# 3. Open the dashboard (demo mode, data stays in your browser)
open ../dashboard/index.html          # or double-click it
#   deep links: index.html#board, #cal, #ana, #ana-dark, #dash-plum
```

To use your own data, copy `resume_engine/profiles/sample_profile.json` to `profiles/me.json` (git-ignored) and add one JSON file per job in `resume_engine/jobs/`.

## The resume rules

Every generated resume follows rules I learned the hard way:

1. **X-Y-Z bullets.** "Achieved 108% of quota on a €4M+ portfolio of 50+ clients **by** running daily outbound calls, emails and LinkedIn messages against clear activity targets."
2. **Echo the job ad.** Bullets switch by role type, and per-job overrides reuse the ad's own words where they're true.
3. **Never invent.** The job spec can re-word emphasis but every number comes from the profile.
4. **ATS-safe.** One column, standard headings, black text, no tables or images.
5. **Score before sending.** Keyword coverage is measured; anything under 90% gets reworked.

## Human in the loop, on purpose

The agent drives the browser for the repetitive parts, but some steps are always yours:

- 🔐 Passwords, sign-ins, account creation and one-time codes
- 🤖 CAPTCHAs and human-verification checks
- ✅ Accepting privacy notices, NDAs or terms
- ✉️ Sending emails on your behalf
- ❓ Any screening answer that isn't already a confirmed fact (visa status, licence type, salary)

See [`agent/PLAYBOOK.md`](agent/PLAYBOOK.md) for the full rules.

## Project structure

```
ai-job-hunt-autopilot/
├── resume_engine/        tailor.py · profiles/ · jobs/
├── dashboard/            index.html (single file, demo mode built in)
├── gmail_tracker/        classify.py · sample emails
├── job_search/           search.py (Firecrawl API)
├── agent/                PLAYBOOK.md (agent operating rules)
├── docs/images/          screenshots
└── output/               generated resumes (git-ignored)
```

## Tech

Python · python-docx · vanilla HTML/CSS/JS (no build step) · SVG charts · Firecrawl search API · Gmail API / connector · Claude as the browser agent and copywriter.

## Author

**Deepak Shebani** · Sales & digital marketing, Dublin · [LinkedIn](https://www.linkedin.com/in/deepak-shebani)

If this helps your job search, a ⭐ is appreciated. Issues and PRs welcome.

## License

[MIT](LICENSE)
