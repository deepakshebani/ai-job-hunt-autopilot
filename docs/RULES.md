# Rules

Every rule the agents follow, in one place. These rules sit **on top of** the resume prompt ([`RESUME_PROMPT_v5.md`](RESUME_PROMPT_v5.md)). Where the two disagree, these rules win. The main example is that the prompt says "craft new experiences", and these rules say true facts only.

## 1. Search and shortlist

- English-only roles. Drop anything that needs another language.
- Drop roles that need a residency or citizenship status the candidate does not hold (for example EU-only or permanent-residency-only roles).
- Drop 5+ years required, senior, lead, director and head-of titles.
- Drop closed roles.
- No duplicates: check the dashboard before shortlisting, and watch for the same employer coming through two recruiters.
- Target families: SDR/BDR, account executive, account manager, ad sales, inside sales, customer success, digital marketing.
- Shortlist with links; the human picks what to apply for.

## 2. Resume house rules

1. **True facts only.** Never invent tools, metrics, clients or experience. Every fact comes from the candidate's fact sheet or approved resumes.
2. **Real job titles and dates**, word for word. After each title add **one short bracket** in the job ad's language that is true to that role, for example `Senior Ad Sales Account Manager (Strategic Client Partnerships)`. Pick it fresh for every job. Never imply a seniority, team size or manager role that wasn't real.
3. **Summary:** 40 words or fewer, no "I", aimed at the target title.
4. **Key skills:** exactly 3 groups, built from the job's keywords.
5. **Bullets:** a fixed number per job in the candidate's history (more for the most relevant roles, 1–2 for older ones). Each bullet uses Google's X-Y-Z form: *accomplished X, measured by Y, by doing Z*. No action verb is used more than twice.
6. **Projects:** the 6 best fits from the [project pool](../project_pool/), in 3 groups × 2 lines, 15 words or fewer each, with group names in the job ad's language.
7. **Education:** degree names and institutions unchanged. Write "Recently completed" before any degree finished within 12 months.
8. **Never** mention visa, immigration or work-authorisation status on the resume.
9. **Format:** black text, one column, standard headings, **2 pages maximum**, and no heading left alone at the bottom of a page.
10. **Key Optimizations Summary** (3–5 notes on what was changed and what to confirm) stays in the `.md` file only, never in the resume.
11. **File name:** `<Name>_Resume_<ShortCompany>.docx`. No role codes, no "final".

## 3. Humanise (before scoring)

- Plain everyday verbs: ran, built, grew, sold, booked, cut, won.
- None of these unless the job ad itself uses them: *spearheaded, leveraged, utilised, synergy, seamless, robust, dynamic, results-driven, passionate, orchestrated, championed, fostered, elevated, empowered, impactful, pivotal, streamlined, harnessed, cutting-edge, best-in-class*.
- No em dashes: use commas or full stops.
- Vary how bullets start and how long they are; no opener more than twice.
- Specific numbers over adjectives.
- Read it aloud: it should sound like the candidate explaining their work to a hiring manager.
- `ats_hound/ats_hound.py` flags these words and em dashes automatically.

## 4. Score before submitting

- Score every resume with **ATS Hound** ([`ats_hound/`](../ats_hound/)), and optionally with CVWolf (country set to the job's country).
- **80% minimum, aim for 90%+.**
- Under the target, add only missing keywords that are **true**, in the job ad's exact wording, then re-score. The automatic loop runs up to 2 rewrite rounds and keeps a rewrite only if it scores higher.
- Log each final score (`scores.csv` locally, the `score` field on the dashboard).

## 5. Apply

- Apply on the company's own application page where possible, in the human's own browser session.
- Upload the tailored resume, then fill in contact details and education.
- Answer screening questions only from the **answer bank** (confirmed answers the human has given). A question that isn't in the bank goes to the human.
- **Cover letters:** when there's a field or upload for one, always write a tailored letter of 220–300 words. It needs a reason for wanting this company that comes from the job ad, 2–3 real results with numbers, and the named recruiter if there is one. Never just a short note.
- Tick required consents only; leave marketing, SMS and job-alert opt-ins unticked.
- If a portal gets stuck, skip it and move on.

## 6. Never (the human always does these)

- Sign in, create accounts, or handle passwords or one-time codes.
- Solve CAPTCHAs or "verify you are human" checks.
- Accept terms, privacy notices or NDAs on the human's behalf.
- **Send emails.** Outreach and follow-ups are saved as Gmail drafts only; the human reviews and sends.
- Submit an application that needs any of the above until the human has done their part.

## 7. Log and follow up

- Confirm the thank-you or confirmation page, then log the application at once: company, role, link, resume, fit, answers given, status, and a follow-up date 7 days out.
- Close the finished browser tab.
- Save any new rule or confirmed answer for next time.
- Follow-ups are flagged 7 days after applying, unless a positive or negative reply has already come in.

## 8. Inbox

- Gmail is read-only through the connector. It never needs an app password.
- Classify replies as interview, assessment, offer, rejection or confirmation, then update the dashboard (status, summary, date, link).
- Ignore one-time codes and login links by design.
- Push-notify only for interviews, assessments, offers, or a recruiter asking the candidate to act.

## 9. Outreach

- Referral requests come first at top companies.
- LinkedIn connection notes are 300 characters or fewer. Messages to existing connections are 90 words or fewer and make it easy to say no.
- Cold emails to recruiters are 120 words or fewer: who he is, 2 real results, availability, one clear ask, and the tailored resume attached.
- Same humanise rules, no flattery, facts only from the fact sheet.
- Every draft is logged (drafted, then sent, then replied).
