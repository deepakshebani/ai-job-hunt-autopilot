# Workflow (v2)

How every application runs today, from search to reply. The October version (90% keyword match, laptop only) is still described in the main README. This page adds what came after: a humanise step, the **ATS Hound** score with an 80% floor, nine agents, an hourly cloud run, and a phone-first dashboard.

Rules for each step are in [`RULES.md`](RULES.md). Projects come from the [project pool](../project_pool/). Resumes are written with [`RESUME_PROMPT_v5.md`](RESUME_PROMPT_v5.md) plus the house rules.

## At a glance

```mermaid
flowchart TD
    A[1. Find jobs<br/>LinkedIn · Indeed · ATS boards · career sites] --> B[2. Shortlist<br/>English only · right level · not applied before]
    B --> C[3. Read the job description<br/>must-haves · how to apply]
    C --> D[4. Build tailored resume<br/>prompt v5 + house rules · true facts only]
    P[(Project pool<br/>pick 6)] --> D
    R[(Resume prompt v5<br/>+ house rules)] --> D
    D --> E[5. Humanise the wording<br/>plain words · no AI phrases · no em dashes]
    E --> F{6. ATS Hound score<br/>80% minimum, aim 90%+}
    F -- under 80%: add true keywords --> D
    F -- pass --> G((7. You review<br/>when you ask to))
    G --> H((8. You apply on the company portal<br/>agent fills, you handle sign-ins and CAPTCHAs))
    H --> I[9. Log on the dashboard<br/>follow-up in 7 days]
    I --> J[10. Monitor Gmail replies<br/>interview · rejection · offer]
    J --> I
    I -. checks for duplicates .-> B
```

Grey steps are done by Claude. Steps 7 and 8 need the human.

## The 10 steps

| # | Step | What happens | Output |
|---|---|---|---|
| 1 | **Find jobs** | Indeed connector, LinkedIn public listings (last 7 days, via Firecrawl search), Greenhouse, Ashby and Lever boards, company career sites. | Raw list |
| 2 | **Shortlist** | Filters from [RULES §1](RULES.md#1-search-and-shortlist). Duplicate check against the dashboard. | Shortlist with links and fit score (0–100) |
| 3 | **Read the job description** | Full JD from the board or careers page. Must-haves, years, languages, location, salary, work pattern, how to apply, and any sign-in or CAPTCHA steps flagged. Claude also pulls the 25 most important keywords and any blockers. | JD text, keywords, blockers |
| 4 | **Build tailored resume** | Starts from the closest approved resume (the one sharing most keywords). Prompt v5 plus house rules, the 6 best projects from the pool, and a fresh title bracket for each job. | Markdown resume |
| 5 | **Humanise** | Plain verbs, no AI words, no em dashes, varied bullet openings ([RULES §3](RULES.md#3-humanise-before-scoring)). | Same resume, human-sounding |
| 6 | **Score** | `ats_hound.py`. Under 80% it is rewritten with true missing keywords only (up to 2 rounds, a rewrite kept only if it scores higher). The word count is checked against 2 pages (760 words or fewer). | Score, missing keywords |
| 7 | **Review** | The human sees the final text and the claims to confirm, and approves when they asked to review. | Approved resume |
| 8 | **Apply** | The company's own portal, in the human's browser. The agent fills fields, uploads the `.docx` and writes the cover letter. The human does sign-ins, accounts and CAPTCHAs. | Submitted application |
| 9 | **Log** | Dashboard row: company, role, link, resume, fit, answers, status, follow-up date (+7 days). | `applications` document |
| 10 | **Monitor** | Gmail scan, every 30 min on a laptop and hourly as a cloud backup. Replies are classified and the stage moves. Push notifications for important replies only. | Updated status, inbox card |

## Quick resume (phone, no laptop needed)

On the dashboard's **Resumes** view you paste a job link, the JD text, or both:

1. **Read the job.** A normal page is read with Firecrawl. A LinkedIn link (LinkedIn blocks page reading) uses the title and company from the link to find the company's own posting. If only a job number is available, you paste the "About the job" text instead.
2. **Check fit and keywords.** Claude returns the company, role, exact title, 25 keywords, any real blockers, and a fit score.
3. **Pick a base.** The approved resume that shares the most keywords.
4. **Write.** House rules, tailoring rules (project picks and title brackets) and the fact sheet.
5. **Score with ATS Hound.** If it is under 88%, or AI words remain, it does up to 2 rewrite rounds with true keywords only (the second round aims for 85%).
6. **Save as a draft** in All resumes. Then **Download Word** (built in the browser with the same layout as `md2docx.py`), **Save to dashboard** (adds a "Resume ready" application), or **Open job**.

## Cloud run

A scheduled routine runs in the cloud, so the pipeline works with the laptop off.

| Setting | Default | Where it lives |
|---|---|---|
| Runs on or paused | On | `settings/cloud_control.paused` |
| Daily full run | 07:00 UTC (08:00 Dublin in winter) | `daily_hour_utc` (7–21) |
| Check your requests | Hourly | `check_every`: 1, 2, or 0 = daily run only |
| Phone notifications | Important only | `notify`: `important` or `off` |
| Run now | – | `run_now: {mode, requested_at}` |

- **Hourly check** (about :14 past, 07:00–21:00 UTC): reads `cloud_control`, picks up pending **requests**, starts any **Run now**, and scans Gmail if the laptop scan is over 45 minutes old.
- **Full run**: Gmail scan, then new jobs (up to 10 strong fits with tailored resumes), then rebuilding resumes edited in the app and pushing them to GitHub.
- **Modes**: `full`, `requests` (queued requests only), `gmail` (Gmail scan only).
- **Heartbeat**: every run writes `settings/cloud` (`last_run`, `ok`, `summary`, `last_check`). The dashboard shows Healthy, Late (over 3 h during the day) or Problem.
- **Run history**: one `cloud_runs` document per run: `started`, `mode`, `trigger` (`schedule` or `manual`), `ok`, `duration_min`, `summary`, `jobs_added[]`, `rejections[]`, `interviews[]`, `session_url`.

### Requests queue

Anything typed on the phone becomes a `requests` document, which the next cloud check picks up:

```json
{ "type": "find_jobs | scan_gmail | build_resume | rebuild_resumes | custom",
  "text": "Find ad sales jobs at Meta, TikTok and Google",
  "agent": "scout",
  "job": { "company": "", "role": "", "link": "", "source": "", "job_id": "" },
  "status": "pending | working | done | failed",
  "created": "ISO time", "result": "what the run did" }
```

## Dashboard data model

The dashboard is one HTML file with a shared database (published as a claude.ai artifact). Collections:

| Collection | One document per | Key fields |
|---|---|---|
| `applications` | application | `company, role, location, status, source, date, follow_up, followed_up, fit, priority, link, resume, contact_name, contact_email, iv_when, iv_format, email_date, email_tone, email_summary, email_url, offer_*, warning, notes` |
| `resumes` | tailored resume | `company, role, md, status (draft · edited · ok), updated, score, jd, jd_title, jd_link, source_file, source` |
| `requests` | phone request | see above |
| `cloud_runs` | cloud run | see above |
| `agent_runs` | agent run | `agent, trigger, started, ended, status (running · done · warn · failed), step, progress, processed, summary` |
| `agent_events` | agent event | `agent, ts, level (info · ok · warn · error · bug), msg, status (open · resolved · fixed), fix` |
| `outreach` | referral or email draft | `type (email · referral), company, role, person, email, subject, note, status (drafted · sent · replied), draft_url, app_id, created` |
| `inspirations` | resume of someone hired | `company, role, note, text, file_name, status, insights{headline, structure, patterns, keywords, metrics, tone, length, apply_tips}` |
| `contacts` | recruiter or manager | `name, company, role, email, last_contact, notes` |
| `workflow` | workflow layer, answers, prompt | layers `{order, title, goal, steps[], rules[]}`, `answers{items[]}`, `prompt{text, house_rules[]}` |
| `projects` | project in the pool | see [`project_pool/`](../project_pool/) |
| `settings/prefs` | – | `weekly_target` |
| `settings/cloud`, `settings/cloud_control` | – | heartbeat and controls |

Stages: `shortlisted → tailored (resume ready) → applied → interview → offer`, or `rejected / dropped / closed`.

## Dashboard views

| View | What it's for |
|---|---|
| **Dashboard** | Stat cards, this week's bars, reminders, latest applications, inbox replies, response gauge, focus timer, weekly goal |
| **Applications** | Drag-and-drop board or list. The detail drawer has a timeline, an edit form, an AI follow-up draft, and an outreach shortcut |
| **Find jobs** | LinkedIn (via Firecrawl) and Indeed search with quick presets. Shortlist, Build resume (queued to the cloud) or Outreach |
| **Resumes** | Quick resume, plus every resume with Preview (real Word page layout), Edit, Ask Claude, Score ATS, Improve score and Download .docx |
| **Inspiration** | Upload a resume of someone hired at a target company. Claude pulls out its style (never its facts) and can restyle one of your resumes to match |
| **Outreach** | Referral requests (LinkedIn connections, 2nd-degree, people search) and cold emails to recruiters, saved as Gmail drafts with the resume attached, plus a log |
| **Control** | Cloud run status, schedule and controls, Run now, run history, quick requests, request queue |
| **Calendar** | Applied dates, follow-ups, interviews and replies, with a day agenda |
| **Analytics** | Reply rate, positive outcomes, days to reply, week vs goal, 30-day trend, sources, 16-week heatmap, outcome by role type |
| **Contacts** | Recruiters and hiring managers |
| **Agents** | HQ (isometric office), Office (desks) and Diagram views of the [nine agents](AGENTS.md) |
| **Workflow** | These steps, the standard form answers, the resume prompt and the project pool |
| **Settings** | Accent, Glass or Classic look, theme, weekly goal |

There is also a pull-out **assistant** on the screen edge. It knows the data, can open views, start a quick resume, queue cloud requests, and score, improve or rewrite the resume on screen. It never sends emails or submits applications.
