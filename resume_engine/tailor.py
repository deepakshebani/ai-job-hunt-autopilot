"""Tailored, ATS-friendly resume generator.

Builds a one-column .docx resume for a specific job from two JSON files:
  - a candidate profile (facts only: roles, real metrics, skills)
  - a job spec (role type, summary, competencies, keywords, optional bullet overrides)

Rules baked in:
  * Every experience bullet follows Google's X-Y-Z formula:
    "Accomplished [X] as measured by [Y], by doing [Z]".
  * Bullets are chosen per role type (sdr / ae / am / mkt / field) so they echo the job.
  * Black text only, standard headings, no tables or columns (ATS-safe).
  * Nothing is invented: bullets come from the profile, the job spec only re-words emphasis.
  * The job's keywords are scored against the final text; aim for 90%+.

Usage:
  python tailor.py profiles/sample_profile.json jobs/sample_sdr.json
  python tailor.py profiles/sample_profile.json jobs/*.json --out ../output
"""
import argparse
import glob
import json
import os
import re
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, RGBColor, Cm

BLACK = RGBColor(0, 0, 0)


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------- scoring
def keyword_score(text, keywords):
    """Share of job keywords present in the resume (prefix match, hyphen-insensitive)."""
    t = text.lower().replace("-", " ")
    hit, miss = [], []
    for k in keywords:
        pat = r"\b" + re.escape(k.lower().replace("-", " "))
        (hit if re.search(pat, t) else miss).append(k)
    score = round(100 * len(hit) / max(1, len(keywords)))
    return score, miss


# ---------------------------------------------------------------- docx helpers
def _run(p, text, size=10.5, bold=False):
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = BLACK
    r.font.name = "Calibri"
    return r


def _heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    _run(p, text.upper(), size=11, bold=True)
    return p


def _bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    _run(p, text)
    return p


# ---------------------------------------------------------------- build
def build_resume(profile, job):
    kind = job["kind"]
    doc = Document()
    for s in doc.sections:
        s.left_margin = s.right_margin = Cm(1.8)
        s.top_margin = s.bottom_margin = Cm(1.5)

    name = doc.add_paragraph()
    name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _run(name, profile["name"].upper(), size=18, bold=True)
    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _run(contact, "  |  ".join(profile["contact"]), size=10)

    _heading(doc, "Professional Summary")
    _run(doc.add_paragraph(), job["summary"])

    _heading(doc, "Core Competencies")
    _run(doc.add_paragraph(), " | ".join(job["competencies"]))

    _heading(doc, "Professional Experience")
    overrides = job.get("overrides", {})
    for exp in profile["experience"]:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        _run(p, f"{exp['title']} | {exp['company']}", bold=True)
        _run(p, f"  |  {exp['dates']}")
        bullets = exp["bullets"].get(kind) or exp["bullets"]["default"]
        for i, b in enumerate(bullets):
            key = f"{exp['id']}.{i}"
            _bullet(doc, overrides.get(key, b))

    _heading(doc, "Education")
    for e in profile["education"]:
        _run(doc.add_paragraph(), e)

    _heading(doc, "Skills & Certifications")
    for line in profile["skills"]:
        _run(doc.add_paragraph(), line)

    if profile.get("achievements"):
        _heading(doc, "Achievements")
        for a in profile["achievements"]:
            _bullet(doc, a)

    text = "\n".join(p.text for p in doc.paragraphs)
    return doc, text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("profile")
    ap.add_argument("jobs", nargs="+", help="job spec JSON file(s); globs allowed")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "output"))
    ap.add_argument("--min-score", type=int, default=90)
    a = ap.parse_args()

    profile = load(a.profile)
    os.makedirs(a.out, exist_ok=True)
    paths = [p for pat in a.jobs for p in glob.glob(pat)]
    worst = 100
    for path in paths:
        job = load(path)
        doc, text = build_resume(profile, job)
        score, miss = keyword_score(text, job["keywords"])
        worst = min(worst, score)
        fname = f"{profile['file_prefix']}_{job['slug']}.docx"
        doc.save(os.path.join(a.out, fname))
        flag = "OK " if score >= a.min_score else "LOW"
        print(f"[{flag}] {score:3d}%  {fname}" + (f"   missing: {', '.join(miss)}" if miss else ""))
    sys.exit(0 if worst >= a.min_score else 1)


if __name__ == "__main__":
    main()
