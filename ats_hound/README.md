# ATS Hound

A CVWolf-style ATS score for one resume against one job description. It uses the same maths as the scorer built into the dashboard, so a score on the laptop matches the score on the phone.

```bash
python ats_hound.py examples/resume.md examples/job.txt --title "Sales Development Representative"
# ATS Hound 81%  [PASS]  (80% minimum, aim 90%+)
#   Technical 13/19  Abilities 5/7  Other 5/6
#   Title found (Sales Development Representative)  Degree ok  Words 100
#   Missing (add only if true): Marketing, Account management, Saas, Prospecting, ...
```

It exits with `0` at 80% or more and `1` below that, so it can gate a script. `--json` prints the full breakdown. No packages are needed beyond the standard library.

## How the score is built

| Part | What counts | Weight |
|---|---|---|
| **Technical** | Hard skills in [`dictionary.json`](dictionary.json) `tech` (230 terms) that appear in the job ad. Each is counted up to the number of times the ad uses it. | 1.278 |
| **Abilities** | Soft skills in `abilities` (51 terms), counted the same way | 1.0 |
| **Other** | Any other word the ad repeats 3+ times (not a stopword, not in the dictionary) | 0.083 |
| **Title** | The job title (or a standard title the ad uses) appears in the resume | +2.01 |
| **Degree** | The ad doesn't ask for a bachelor's, or the resume shows one (BSc, BA) | +10.2 |

```
pooled  = (1.278·tech_hits + ability_hits + 0.083·other_hits) / (same, with the ad's totals)
overall = clamp(24.73 + 64.02·pooled + 2.01·title_found + 10.2·degree_ok, 0, 100)
```

Matching is whole-word and case-insensitive, and multi-word terms allow any spacing. The `## Key Optimizations Summary` section and Markdown symbols are removed before scoring.

## Humanise check

The same run lists any AI-sounding words (`ai_words` in the dictionary, for example *spearheaded, leveraged, seamless, results-driven*) and em dashes. Remove them unless the job ad itself uses the word.

## In the workflow

1. Score the humanised resume.
2. **80% minimum, aim for 90%+.**
3. Under that, add **only true** missing keywords in the job ad's exact wording, then re-score. The automatic loop runs up to 2 rounds and keeps a rewrite only if it scores higher.
4. Over 760 words probably means more than 2 pages: cut.

See [`../docs/RULES.md`](../docs/RULES.md) for every rule. The example files are fictional.
