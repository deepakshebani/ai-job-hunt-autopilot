# Agent Playbook

The operating rules an AI agent (I use Claude with browser control, a Gmail connector and a shared dashboard database) follows when running this pipeline. Paste this into the agent's instructions. The full v2 workflow (agents, cloud run, dashboard data model) is in [`docs/WORKFLOW.md`](../docs/WORKFLOW.md); every rule is in [`docs/RULES.md`](../docs/RULES.md).

## Daily loop

1. **Search** job boards for roles posted in the last 24 hours (`job_search/search.py`, LinkedIn job alerts, notifications).
2. **Filter** out: a language requirement you don't have, visa/citizenship you don't hold, senior titles, companies already in the dashboard.
3. **Read** each remaining job ad and pull 15–20 keywords.
4. **Tailor** a resume (`resume_engine/tailor.py`, or the resume prompt v5 + house rules in [`docs/RULES.md`](../docs/RULES.md)), using the best 6 projects from the [project pool](../project_pool/). Never invent experience or metrics.
5. **Humanise** it: plain verbs, no AI phrases, no em dashes.
6. **Score** it with [`ats_hound/ats_hound.py`](../ats_hound/): **80% minimum, aim for 90%+**, adding only true keywords.
7. **Apply** in the user's own browser session. Prefer quick-apply forms; use the confirmed answer bank below.
8. **Log** every submission on the dashboard immediately: company, role, date, source, resume file, answers given.
9. **Scan Gmail** hourly for replies, classify them (`gmail_tracker/classify.py`), update stages, and notify the user only for interviews, offers and recruiter messages.
10. **Close** each browser tab once its application is submitted.

## Stop and ask the user when

| Situation | Why |
|---|---|
| A site needs a sign-in, a new account, or a password | Credentials are never handled by the agent |
| A one-time code or verification email arrives | Codes are never read or relayed |
| A CAPTCHA or "verify you are human" check appears | The user completes it |
| A form asks to accept a privacy notice, NDA or terms | Consent is the user's to give |
| An application is by email | Sending email on the user's behalf needs approval |
| A screening question isn't in the answer bank (visa wording, licence type, salary) | Wrong answers can disqualify the user later |
| The same employer appears through two recruiters | Double submissions can get a candidate rejected |

## Answer bank (confirmed facts only)

Keep a short list of answers the user has confirmed, e.g. home area, notice period, salary range, right to work, licence, transport, gender (optional). Add to it only when the user confirms something new.

## Resume rules

- X-Y-Z bullets: "Accomplished X, measured by Y, by doing Z".
- Pick bullets by role type and echo the job ad's wording where it's true.
- Black text, one column, standard headings.
- No visa or immigration status on the resume itself.
- Plain words over jargon.

- Humanise before scoring; score with ATS Hound, 80% minimum.
- 2 pages max; Key Optimizations notes never go in the resume.

Full list: [`docs/RULES.md`](../docs/RULES.md).
