"""Classify job-application emails and turn them into dashboard updates.

Input: a JSON list of emails ({"from", "subject", "snippet", "date", "url"}), e.g. exported
from the Gmail API or fetched by an AI agent through a Gmail connector.
Output: one update per email, matched to an application by company name:
  {"company", "tone": positive|negative|neutral, "status", "summary", "email_date", "email_url"}

Run:  python classify.py sample_emails.json applications.json
"""
import json
import re
import sys

POSITIVE = [
    r"\binterview\b", r"next (step|stage|round)s?\b", r"\bassessment\b", r"\bshortlisted\b",
    r"would (love|like) to (chat|speak|meet)", r"\boffer\b", r"selected as the best candidate",
    r"schedule a (call|time)", r"move forward with your application",
]
NEGATIVE = [
    r"\bunfortunately\b", r"not (be )?(moving|move) forward", r"decided not to", r"not been selected",
    r"other candidates", r"won'?t be (moving|progressing)", r"position has been filled", r"regret to inform",
]
NEUTRAL = [r"thank(s| you) for (applying|your application)", r"application (was )?(received|submitted|sent)", r"was viewed by"]
# Never surface one-time codes or login links
SENSITIVE = [r"\b(otp|verification code|one[- ]time (pass)?code|security code)\b", r"reset your password"]


def tone_of(text):
    t = text.lower()
    if any(re.search(p, t) for p in SENSITIVE):
        return None
    if any(re.search(p, t) for p in NEGATIVE):
        return "negative"
    if any(re.search(p, t) for p in POSITIVE):
        return "positive"
    if any(re.search(p, t) for p in NEUTRAL):
        return "neutral"
    return None


def status_for(tone, text):
    t = text.lower()
    if tone == "negative":
        return "rejected"
    if tone == "positive":
        return "offer" if re.search(r"\boffer\b|best candidate", t) else "interview"
    return None  # neutral mail never changes the stage


def match_company(email, apps):
    blob = (email.get("from", "") + " " + email.get("subject", "") + " " + email.get("snippet", "")).lower()
    best = None
    for a in apps:
        first = re.sub(r"[^a-z0-9 ]", "", a["company"].lower()).split()
        if first and first[0] in blob and len(first[0]) > 2:
            best = a
            break
    return best


def classify(emails, apps):
    out = []
    for e in emails:
        text = f"{e.get('subject','')} {e.get('snippet','')}"
        tone = tone_of(text)
        if tone is None:
            continue
        app = match_company(e, apps)
        if not app:
            continue
        upd = {"id": app["id"], "company": app["company"], "tone": tone,
               "summary": e.get("snippet", "")[:140], "email_date": e.get("date"), "email_url": e.get("url")}
        st = status_for(tone, text)
        if st and app.get("status") not in ("offer",):
            upd["status"] = st
        out.append(upd)
    return out


if __name__ == "__main__":
    emails = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "sample_emails.json", encoding="utf-8"))
    apps = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "sample_applications.json", encoding="utf-8"))
    for u in classify(emails, apps):
        badge = {"positive": "+", "negative": "-", "neutral": "~"}[u["tone"]]
        print(f"[{badge}] {u['company']:<22} {u.get('status','(no stage change)'):<18} {u['summary'][:70]}")
