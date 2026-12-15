<div align="center">

<img src="docs/images/banner.png" alt="AI Job Hunt Autopilot: 40 applications in 2 days" width="100%">

# AI Job Hunt Autopilot

**An AI-assisted pipeline that finds fresh jobs, writes a tailored ATS-ready resume for each one, tracks every application on a live dashboard, and reads your inbox for replies, with a human approving every submit.**

![Python](https://img.shields.io/badge/Python-3.10+-1e4d3b?logo=python&logoColor=white)
![python-docx](https://img.shields.io/badge/python--docx-resumes-22a35a)
![HTML/JS](https://img.shields.io/badge/Dashboard-HTML%20%2B%20JS-1d4f86)
![Claude](https://img.shields.io/badge/Agent-Claude-56307d)
![License](https://img.shields.io/badge/License-MIT-a2431f)

**[My results](#my-real-results) · [What's new in v2](#whats-new-in-v2) · [Features](#dashboard-features) · [Quick start](#quick-start) · [Claude skill](#use-it-as-a-claude-skill)**

<img src="docs/images/my-results.png" alt="My real Job Hunt Autopilot dashboard" width="900">

<sub>My real dashboard after 2 days (employer names hidden)</sub>

</div>

---

## Why I built this

Job hunting in sales and marketing is a volume game, but generic CVs get filtered out by ATS screening. Tailoring a resume, filling the form, logging it and checking replies takes 20–30 minutes per role. I wanted the quality of a hand-tailored application at the speed of automation, without fabricating anything and without giving up control.

**In 2 days it helped me send 40+ applications in Dublin, each with its own resume scoring 90%+ against the job ad. It checks my Gmail regularly, so every reply (interview, rejection or confirmation) lands on the dashboard without me lifting a finger.**

## My real results

<img src="docs/images/my-results-kpis.png" alt="40 applications sent, 1 interview, 1 offer, 30 awaiting reply" width="900">

| Metric | After 2 days |
|---|---|
| Applications sent | **40** (each with its own tailored resume) |
| Average resume keyword match | **90%+** (every resume checked before sending) |
| Interview stage | **1** |
| Offers | **1** |
| Awaiting reply | **30** |
| Rejections logged automatically from Gmail | **8** |
| Resumes ready, waiting on a sign-in or my decision | **10** |
| Roles filtered out (language, visa, seniority, duplicate) | **6 dropped + dozens skipped at search** |

| Board | Analytics |
|---|---|
| ![My board](docs/images/my-results-board.png) | ![My analytics](docs/images/my-results-analytics.png) |

> Screenshots from my own tracker with employer names replaced. Everything else in this README uses fictional demo data.

## What it does

| | Module | What it automates |
|---|---|---|
| 🔎 | [`job_search/`](job_search/) | Searches LinkedIn, IrishJobs, Jobs.ie and Indeed for roles posted in the last 24–48h, then drops roles needing a language you don't speak, a visa you don't hold, far-too-senior titles, and companies you've already applied to. |
| 📝 | [`resume_engine/`](resume_engine/) | Generates a one-column, ATS-safe `.docx` per job. Bullets follow Google's **X-Y-Z** formula, are chosen per role type (SDR, AE, account manager, marketing, field sales) and echo the job ad's wording. Scores keyword coverage and flags anything under 90%. |
| 📊 | [`dashboard/`](dashboard/) | A single-file web app: stat cards, weekly activity, reminders, drag-and-drop board, calendar, analytics, contacts, follow-up email drafts and 4 accent themes. Runs on claude.ai with a shared database, or locally in demo mode. |
| 📬 | [`gmail_tracker/`](gmail_tracker/) | Checks Gmail on a regular schedule (hourly by default), classifies application emails as positive / rejection / confirmation, maps them to the right application and moves its stage (Applied → Interview → Offer / Rejected). Ignores one-time codes and login links by design. |
| 🤖 | [`agent/PLAYBOOK.md`](agent/PLAYBOOK.md) | The operating rules the AI agent follows: what it may do on its own, and when it must stop and ask. |

## What's new in v2

The pipeline has grown from a laptop script into a 10-step workflow run by nine agents, with an hourly cloud run and a phone-first dashboard.

| | What | Where |
|---|---|---|
| 🧭 | **10-step workflow**: find, shortlist, read the JD, build, humanise, score, review, apply, log, monitor | [`docs/WORKFLOW.md`](docs/WORKFLOW.md) |
| 📏 | **All the rules** in one place: shortlist filters, resume house rules, humanise, scoring, applying, never-do list, inbox, outreach | [`docs/RULES.md`](docs/RULES.md) |
| 🐕 | **ATS Hound**: a CVWolf-style ATS score plus an AI-wording check. **80% minimum, aim for 90%+**, true keywords only | [`ats_hound/`](ats_hound/) |
| 🗂️ | **Project pool**: the only projects a resume may feature; the 6 best fits are picked per job | [`project_pool/`](project_pool/) |
| ✍️ | **Resume prompt v5**: the meta-prompt behind every tailored resume (the house rules override it) | [`docs/RESUME_PROMPT_v5.md`](docs/RESUME_PROMPT_v5.md) |
| 🤖 | **Nine agents**: Coordinator, Scout, Screener, Resume Writer, Resume QA, ATS Hound, Tracker, Inbox Monitor, Outreach Drafter | [`docs/AGENTS.md`](docs/AGENTS.md) |
| ☁️ | **Cloud run**: hourly checks, a daily full run, phone requests queue, Run now, run history | [`docs/WORKFLOW.md#cloud-run`](docs/WORKFLOW.md#cloud-run) |
| 📱 | **Phone dashboard**: quick resume from a job link, Word preview and download, find jobs, outreach drafts, inspiration resumes, agents HQ | [`docs/WORKFLOW.md#dashboard-views`](docs/WORKFLOW.md#dashboard-views) |

> The v2 figures and rules supersede the 90% keyword target described below for v1.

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

## Dashboard features

Open `dashboard/index.html` to try every feature with demo data (no install, no build step).

### Overview
| Feature | What it does | |
|---|---|---|
| **Stat cards** | Applications sent, interview stage, offers and awaiting reply, with numbers that count up. Click a card to filter the list. | ![Stat cards](docs/images/features/stat-cards.png) |
| **Weekly activity** | Mon–Sun capsule bars for this week's applications, today highlighted. | ![Weekly chart](docs/images/features/weekly-chart.png) |
| **Reminders** | Next interview (with an "Open email" button) or the most urgent follow-up. | ![Reminders](docs/images/features/reminders.png) |
| **Latest applications** | The most recent roles with their stage pill. | ![Latest](docs/images/features/latest.png) |
| **Inbox replies** | Every employer email from the Gmail scan, coloured by positive / rejection / confirmation. | ![Inbox](docs/images/features/inbox.png) |
| **Response progress** | Half-donut of how many applications got a reply. | ![Gauge](docs/images/features/response-gauge.png) |
| **Focus session timer** | Start, pause and stop a timer for time spent applying today. | ![Timer](docs/images/features/focus-timer.png) |
| **Weekly goal** | Progress against your weekly target, always in the sidebar. | ![Goal](docs/images/features/goal-card.png) |

### Applications
| Feature | What it does |
|---|---|
| **Drag-and-drop board** | To apply → Applied → Interview → Offer → Closed. Drag a card to change its stage, with Undo. Filter by SDR/BDR, Account/Sales, Marketing. |
| ![Board](docs/images/board.png) | |
| **List view** | Every application in a sortable table: fit score, source, applied date, follow-up date and latest email. |
| ![List view](docs/images/features/list-view.png) | |
| **Detail panel** | Click any application for a timeline (applied, follow-up, reply, interview, offer), an edit form, and an AI-drafted follow-up email. |
| ![Detail panel](docs/images/features/detail-drawer.png) | |
| **Add application** | Pop-up form over a blurred background; the counters update instantly. |
| ![Add modal](docs/images/features/add-modal.png) | |

### Finding things fast
| Feature | |
|---|---|
| **Search (Ctrl K)** · type a company or role, use arrow keys and Enter to open it | ![Search](docs/images/features/search.png) |
| **Notifications** · interviews, positive replies and follow-ups due | ![Notifications](docs/images/features/notifications.png) |

### Calendar
Month grid with applied dates, follow-ups, interviews and replies, plus an "on this day / coming up" agenda.

![Calendar](docs/images/calendar.png)

### Analytics
| Feature | |
|---|---|
| **KPIs** · reply rate, positive outcomes, typical days to a reply, this week vs goal | ![KPIs](docs/images/features/analytics-kpis.png) |
| **Applications per day** · last 30 days vs the previous 30, hover for daily counts and 7-day average | ![Trend](docs/images/features/trend-chart.png) |
| **By source** · which job boards your applications came from | ![Source](docs/images/features/source-donut.png) |
| **Activity heatmap** · 16 weeks of applying | ![Heatmap](docs/images/features/heatmap.png) |
| **Outcome by role type** · positive / rejected / waiting per role family; click to filter | ![Roles](docs/images/features/role-outcomes.png) |

### Contacts, settings and devices
| Feature | |
|---|---|
| **Contacts** · recruiters and hiring managers, with copy-email and a link to their application | ![Contacts](docs/images/features/contacts.png) |
| **Accent themes** · Forest, Ocean, Plum and Ember re-colour everything; light, dark or system theme | ![Settings](docs/images/settings.png) |
| **Dark mode** | ![Dark](docs/images/dashboard-dark.png) |
| **Phone layout** · sidebar becomes a bottom tab bar | <img src="docs/images/mobile.png" width="240"> |
| **Export CSV** · one click from the sidebar | |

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

## Use it as a Claude skill

This repo is also a **Claude Code plugin** with two skills:

| Skill | What it does |
|---|---|
| `job-hunt-autopilot` | Runs the full loop: set up your profile and answer bank, search fresh roles, tailor resumes, help you apply, log to the dashboard, track Gmail replies. |
| `tailor-resume` | Paste a job ad, get one tailored X-Y-Z resume with its keyword score. |

**Install in Claude Code:**

```
/plugin marketplace add deepakshebani/ai-job-hunt-autopilot
/plugin install job-hunt-autopilot@ai-job-hunt-autopilot
```

Then just say *"help me apply for SDR jobs in Dublin"* or *"tailor my resume to this job ad"*.

**Or as plain skills:** copy `skills/job-hunt-autopilot` and `skills/tailor-resume` into `~/.claude/skills/` (keep the repo next to them so the scripts are available), or zip a skill folder and upload it in Claude's Skills settings.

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
├── ats_hound/            ats_hound.py · dictionary.json · examples/ (ATS score + humanise check)
├── project_pool/         project_pool.json · README.md
├── docs/                 WORKFLOW.md · RULES.md · AGENTS.md · RESUME_PROMPT_v5.md
├── agent/                PLAYBOOK.md (agent operating rules)
├── skills/               Claude skills: job-hunt-autopilot · tailor-resume
├── .claude-plugin/       plugin + marketplace manifests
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
