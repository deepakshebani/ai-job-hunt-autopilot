# Agents

Nine agents run the pipeline. Each one logs its runs to `agent_runs` and its warnings, errors and bugs to `agent_events`, so the dashboard can show who is working, what failed and what is still open.

| Agent | Department | Job |
|---|---|---|
| **Coordinator** | Command | Picks up phone requests, decides what runs, writes the heartbeat |
| **Scout** | Sourcing | Finds fresh jobs: LinkedIn, Indeed, ATS boards |
| **Screener** | Sourcing | Filters, checks duplicates, reads the JD, scores fit |
| **Resume Writer** | Resume Studio | Writes the tailored resume from true facts |
| **Resume QA** | Resume Studio | Humanise, keyword score, 2 pages, fix list |
| **ATS Hound** | Resume Studio | CVWolf-compatible ATS score and keyword gaps ([`ats_hound/`](../ats_hound/)) |
| **Tracker** | Operations | Dashboard rows, scores, git push, status |
| **Inbox Monitor** | Operations | Gmail replies: interview, rejection, action needed |
| **Outreach Drafter** | Outreach | Referral notes and cold emails (drafts only) |

## Hand-offs

```mermaid
flowchart LR
    CO[Coordinator] --> SC[Scout] --> SR[Screener] --> RW[Resume Writer] --> QA[Resume QA]
    QA <--> AH[ATS Hound]
    QA -- fix list --> RW
    QA --> TR[Tracker]
    CO --> IM[Inbox Monitor] --> TR
    CO --> TR
    TR --> OD[Outreach Drafter]
```

## Routing a typed task

The HQ view sends a plain-words task to an agent by keyword. The first match wins:

| Words in the task | Agent | Request type |
|---|---|---|
| gmail, email reply, inbox, reply, rejection, interview | Inbox Monitor | `scan_gmail` |
| referral, cold email, outreach, recruiter, connection note | Outreach Drafter | `custom` |
| ats, cvwolf, score | ATS Hound | `custom` |
| resume, cv, tailor | Resume Writer | `custom` |
| screen, fit, jd, job description | Screener | `custom` |
| find, search, jobs, scan, linkedin, indeed | Scout | `find_jobs` |
| applied, status, track, log, push | Tracker | `custom` |
| anything else | Coordinator | `custom` |

Choosing a department overrides the match and sends the task to that department's first agent.

## Status shown on the dashboard

- **Running**: the latest run has `status: running` (with `step` and `progress` %).
- **Errors**: an open `error` event, or the latest run `failed`.
- **Warnings**: the latest run `warn`, or an open `bug`.
- **OK**: the latest run finished.
- **Idle**: no runs yet.

Errors and bugs can be marked fixed from the agent's dashboard (`status: fixed`, `fix`, `fixed_at`). Each agent also has a chat. Its answers come only from its own logged runs and events, plus the team's current status, and it never makes up runs, scores or companies.
