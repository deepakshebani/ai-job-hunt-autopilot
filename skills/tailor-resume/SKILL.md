---
name: tailor-resume
description: Write one tailored, ATS-friendly resume for a specific job ad using Google's X-Y-Z bullet formula and an ATS Hound score (80% minimum, aim 90%+), without inventing experience. Use when the user pastes a job description and says "tailor my resume", "make my CV fit this job", or "score my resume against this ad".
---

# Tailor Resume

1. Get the job ad (URL or text) and the user's facts: an existing `profiles/me.json` from the job-hunt-autopilot setup, or their current resume.
2. Pick the role type (`sdr`, `ae`, `am`, `mkt`, `field`) that matches the ad.
3. Pull 15-20 keywords from the ad: skills, tools, duties, seniority signals.
4. Write `jobs/<company>.json` in the format of `${CLAUDE_PLUGIN_ROOT}/resume_engine/jobs/sample_sdr.json`:
   - `summary` - 4-5 sentences, plain words, real numbers, written for this ad
   - `competencies` - 10-12 items using the ad's own terms where true
   - `keywords` - the list from step 3
   - `overrides` - optional per-bullet rewrites (`"<experience id>.<index>": "..."`) that echo the ad, still X-Y-Z and still true
5. Run `python ${CLAUDE_PLUGIN_ROOT}/resume_engine/tailor.py profiles/me.json jobs/<company>.json`.
6. Humanise the wording and score it with `ats_hound/ats_hound.py`. If the score is under 80%, add missing keywords only where the user genuinely has that skill; otherwise tell the user which gaps are real.
7. Return the file path, the score, and the 2-3 strongest lines for this job.

Rules: black text, one column, no visa status, no invented metrics, no jargon the user wouldn't say out loud.
