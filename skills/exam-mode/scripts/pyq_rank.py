#!/usr/bin/env python3
"""
pyq_rank.py — find the questions that keep coming back in previous year papers.

Usage:
  python3 pyq_rank.py paper1.txt paper2.txt paper3.txt      ranked list
  python3 pyq_rank.py papers/*.txt --json                   JSON
  python3 pyq_rank.py papers/*.txt --min 2                  only repeated questions
  cat paper.txt | python3 pyq_rank.py -                     read stdin as one paper

Each file = one question paper as plain text (copy from PDF, or OCR a photo first).
Questions are clustered by meaning-bearing keywords, so "Explain deadlock with an
example [5M]" and "What is deadlock? Explain." count as the same question.
Pure Python 3 standard library.
"""
from __future__ import annotations

import json
import re
import sys

QUESTION_START = re.compile(
    r"""^\s*(?:
        (?:Q(?:uestion)?\.?\s*)?\d{1,2}\s*[.)\]:-]?\s*(?:\(?[a-hivx]{1,4}[.)\]]\s*)?   # 1.  1)  Q1  2. a)  3(b)
      | \(?[a-hivx]{1,4}[.)\]]\s+                                                     # a)  (b)  ii.
    )""", re.I | re.X)
MARKS_RE = re.compile(r"[\[(]\s*(\d{1,2})\s*(?:m|marks?|mks)\s*[\])]|\b(\d{1,2})\s*marks?\b", re.I)
NOISE_RE = re.compile(r"\[(?:CO|BL|L|K|PO)\s*\d*[^\]]*\]|\((?:CO|BL|L|K)\s*\d+\)|\b(?:CO|BL)\s*\d\b", re.I)
SKIP_LINE = re.compile(
    r"^\s*(?:or|\(or\)|part\s*[-–]?\s*[ab]|section\s*[-–]?\s*[a-z]|unit\s*[-–]?\s*[ivx\d]+|answer\s+(?:all|any)|"
    r"time\s*:|max(?:imum)?\.?\s*marks|code\s*no|r\d{2}|b\.?\s*tech|hall\s*ticket|note\s*:|\*+)", re.I)

STOP = set("""
a an the of to in on for and or with by is are was were be been it its this that these those as at from into
what why how which when where who whom explain describe define discuss write short note notes briefly brief detail
detailed details neat diagram diagrams example examples suitable relevant illustrate give list state mention
elaborate outline justify answer following any two three four five various different between about using use
also its their your marks mark question questions sketch draw elucidate enumerate significance concept concepts
""".split())
VS_WORDS = {"differentiate", "difference", "differences", "compare", "comparison", "distinguish", "versus", "vs"}


def stem(w: str) -> str:
    for suf in ("ization", "isation", "ations", "ation", "ings", "ing", "ies", "es", "ed", "s"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)] + ("y" if suf == "ies" else "")
    return w


def keywords(text: str) -> frozenset:
    words = re.findall(r"[a-z0-9+#]+", text.lower())
    out = set()
    for w in words:
        if w in VS_WORDS:
            out.add("<vs>")
        elif w not in STOP and len(w) > 1 and not w.isdigit():
            out.add(stem(w))
    return frozenset(out)


def split_questions(text: str) -> list:
    """Return list of (question_text, marks or None)."""
    questions, current = [], []

    def flush():
        if current:
            q = " ".join(current).strip()
            q = NOISE_RE.sub(" ", q)
            m = MARKS_RE.search(q)
            marks = int(m.group(1) or m.group(2)) if m else None
            q = MARKS_RE.sub(" ", q)
            q = re.sub(r"\s+", " ", q).strip(" .:-")
            if len(keywords(q)) >= 1 and len(q) >= 6:
                questions.append((q, marks))
            current.clear()

    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if SKIP_LINE.match(line):
            flush()
            continue
        m = QUESTION_START.match(line)
        if m and m.end() < len(line):
            flush()
            current.append(line[m.end():])
        elif current:
            current.append(line)
        else:
            current.append(line)
    flush()
    return questions


def similar(a: frozenset, b: frozenset) -> bool:
    if not a or not b:
        return False
    inter = len(a & b)
    jaccard = inter / len(a | b)
    containment = inter / min(len(a), len(b))
    return jaccard >= 0.5 or (containment >= 0.8 and min(len(a), len(b)) >= 2)


def rank(papers: dict) -> list:
    """papers: {name: text}. Returns clusters sorted by #papers then occurrences."""
    clusters = []
    for name, text in papers.items():
        for q, marks in split_questions(text):
            kw = keywords(q)
            for c in clusters:
                if similar(kw, c["kw"]):
                    c["papers"].add(name)
                    c["count"] += 1
                    c["variants"].append(q)
                    if marks:
                        c["marks"].add(marks)
                    c["kw"] = c["kw"] | kw if len(c["kw"]) < 6 else c["kw"]
                    break
            else:
                clusters.append({"kw": kw, "papers": {name}, "count": 1, "variants": [q],
                                 "marks": {marks} if marks else set()})
    out = []
    for c in clusters:
        n = len(c["papers"])
        out.append({
            "question": min(c["variants"], key=len),
            "papers": n,
            "occurrences": c["count"],
            "marks_seen": sorted(c["marks"]),
            "tag": "🔥 hot" if n >= 3 else "⭐ repeated" if n == 2 else "· once",
            "variants": c["variants"][:5],
            "seen_in": sorted(c["papers"]),
        })
    out.sort(key=lambda x: (-x["papers"], -x["occurrences"], x["question"]))
    return out


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or "-h" in args or "--help" in args:
        print(__doc__)
        return 0 if args else 2
    as_json = "--json" in args
    min_papers = 1
    if "--min" in args:
        i = args.index("--min")
        min_papers = int(args[i + 1])
        del args[i:i + 2]
    files = [a for a in args if a != "--json"]
    papers = {}
    for f in files:
        if f == "-":
            papers["stdin"] = sys.stdin.read()
        else:
            try:
                with open(f, encoding="utf-8", errors="ignore") as fh:
                    papers[f] = fh.read()
            except OSError as exc:
                print(f"error: {exc}", file=sys.stderr)
                return 2
    ranked = [r for r in rank(papers) if r["papers"] >= min_papers]
    if as_json:
        print(json.dumps({"papers": len(papers), "questions": ranked}, indent=2, ensure_ascii=False))
        return 0
    print(f"📊 {len(papers)} paper(s) analysed · {len(ranked)} distinct question(s)\n")
    for i, r in enumerate(ranked, 1):
        marks = f" [{'/'.join(str(m) for m in r['marks_seen'])}M]" if r["marks_seen"] else ""
        print(f"{i:>3}. {r['tag']:<12} {r['papers']}/{len(papers)} papers{marks}  {r['question']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
