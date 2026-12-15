"""ATS Hound: a CVWolf-style ATS score for a resume against one job description.

Same maths as the scorer built into the dashboard, so a score here matches the
score shown on the phone app.

How the score works
  * Technical skills (dictionary.json "tech") found in the job ad are counted,
    capped at how often the ad uses them, and weighted 1.278.
  * Soft abilities ("abilities") are counted the same way, weight 1.0.
  * Other words the ad repeats 3+ times (not stopwords, not already in the
    dictionary) are counted with a small weight, 0.083.
  * The pooled match (0..1) maps to the final score:
        24.73 + 64.02 * pooled + 2.01 * title_found + 10.2 * degree_ok
    clamped to 0..100.
  * title_found: the job title (or a standard title the ad uses) appears in the resume.
  * degree_ok: the ad does not ask for a bachelor's degree, or the resume shows one.

Workflow thresholds: 80% minimum, aim for 90%+. Under 80% the resume goes back
for rework with true keywords only.

It also flags AI-sounding words and em dashes (the humanise check).

Usage:
  python ats_hound.py resume.md job.txt
  python ats_hound.py resume.md job.txt --title "Account Executive" --json
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "dictionary.json"), encoding="utf-8") as f:
    D = json.load(f)

AI_RE = re.compile(r"\b(" + "|".join(re.escape(w) for w in D["ai_words"]) + r")\b|—", re.I)


def norm(s):
    s = str(s).lower().replace("’", "'")
    s = re.sub("[–—]", "-", s)
    return re.sub(r"\s+", " ", s)


def count(term, text):
    pat = r"(?<![a-z0-9])" + re.escape(term.lower()).replace(r"\ ", r"\s+") + r"(?![a-z0-9])"
    return len(re.findall(pat, text))


def resume_text(md):
    """Drop the private notes section and Markdown symbols before scoring."""
    md = re.split(r"## Key Optimizations", str(md))[0]
    return re.sub(r"[#*`>]", "", md)


def _category(terms, cv, jd):
    got = tot = 0
    miss = []
    for term in terms:
        j = count(term, jd)
        if j:
            c = count(term, cv)
            got += min(c, j)
            tot += j
            if c < j:
                miss.append((term, j - c))
    return got, tot, miss


def hound(cv_text, jd_text, title=""):
    cv, jd = norm(cv_text), norm(jd_text)
    tg, tt, tm = _category(D["tech"], cv, jd)
    ag, at, am = _category(D["abilities"], cv, jd)

    dict_words = {t.lower() for t in D["tech"] + D["abilities"] if " " not in t}
    stop = set(D["stopwords"])
    freq = {}
    for w in re.findall(r"[a-z0-9][a-z0-9+#-]*[a-z0-9+#]|[a-z0-9]", jd):
        if len(w) < 3 or w in stop or w.isdigit() or w in dict_words:
            continue
        freq[w] = freq.get(w, 0) + 1
    og = ot = 0
    for w, n in freq.items():
        if n >= 3:
            og += min(count(w, cv), n)
            ot += n

    if title and count(title, jd):
        jt = title
    else:
        jt = next((t for t in D["titles"] if count(t, jd) or count(t + "s", jd)), "")
    title_hit = bool(jt and count(jt, cv))

    needs = re.search(r"bachelor|undergraduate degree|\bdegree\b[^.]{0,40}\brequired|\bba\b|\bbsc\b", jd)
    degree_ok = (not needs) or any(
        re.search(r"(?<![a-z.])" + re.escape(t) + r"(?![a-z.])", cv) for t in D["degree_tokens_bachelor"])

    num = 1.278 * tg + ag + 0.083 * og
    den = 1.278 * tt + at + 0.083 * ot
    pooled = num / den if den else 1
    overall = round(24.73 + 64.02 * pooled + 2.01 * title_hit + 10.2 * degree_ok)
    missing = [m[0] for m in sorted(tm + am, key=lambda m: -m[1])][:18]
    return {
        "overall": max(0, min(100, overall)),
        "technical": [tg, tt],
        "abilities": [ag, at],
        "other": [og, ot],
        "title": jt,
        "title_found": title_hit,
        "degree_ok": bool(degree_ok),
        "missing": missing,
        "ai_words": sorted({m.group(0).lower() for m in AI_RE.finditer(cv_text)}),
        "words": len(cv_text.split()),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("resume", help="resume as Markdown or plain text")
    ap.add_argument("job", help="job description as plain text")
    ap.add_argument("--title", default="", help="exact job title from the ad")
    ap.add_argument("--json", action="store_true", help="print JSON")
    a = ap.parse_args()
    with open(a.resume, encoding="utf-8") as f:
        cv = resume_text(f.read())
    with open(a.job, encoding="utf-8") as f:
        jd = f.read()
    s = hound(cv, jd, a.title)
    if a.json:
        print(json.dumps(s, indent=2))
        return
    verdict = "PASS" if s["overall"] >= 80 else "REWORK"
    print(f"ATS Hound {s['overall']}%  [{verdict}]  (80% minimum, aim 90%+)")
    print(f"  Technical {s['technical'][0]}/{s['technical'][1]}  Abilities {s['abilities'][0]}/{s['abilities'][1]}"
          f"  Other {s['other'][0]}/{s['other'][1]}")
    print(f"  Title {'found' if s['title_found'] else 'missing'}{' (' + s['title'] + ')' if s['title'] else ''}"
          f"  Degree {'ok' if s['degree_ok'] else 'missing'}  Words {s['words']}{' (may run over 2 pages)' if s['words'] > 760 else ''}")
    if s["missing"]:
        print("  Missing (add only if true): " + ", ".join(s["missing"][:12]))
    if s["ai_words"]:
        print("  Humanise: remove " + ", ".join(s["ai_words"]))
    sys.exit(0 if s["overall"] >= 80 else 1)


if __name__ == "__main__":
    main()
