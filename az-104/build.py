#!/usr/bin/env python3
"""Build az-104/data.js from Microsoft/AZ-104_*.json. Run: python3 az-104/build.py"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOP_COMMENTS = 3


# "I passed!" posts collect many upvotes but explain nothing, so rank them last.
CHATTER = re.compile(r"\bpass(ed)?\b|\b(in|on|was in|came in) (my |the |today'?s? )?exam\b|\bcleared\b", re.I)


def votes(comment):
    return int(comment.get("upvote_count") or 0)


def rank(comment):
    return (not CHATTER.search(comment["content"]), votes(comment))


questions = {}
for path in sorted((HERE.parent / "Microsoft").glob("AZ-104_*.json")):
    try:
        page = json.loads(path.read_text(encoding="utf-8"))["pageProps"]
    except (ValueError, KeyError):
        print(f"skipped {path.name}: not question JSON")
        continue
    for q in page["questions"]:
        questions[q["id"]] = q

out = []
for q in sorted(questions.values(), key=lambda q: q["question_id"]):
    comments = sorted(q["discussion"] or [], key=rank, reverse=True)[:TOP_COMMENTS]
    out.append({
        "id": q["id"],
        "n": q["question_id"],
        "topic": int(q["topic"]),
        "tn": int(re.search(r"-question-(\d+)-", q["url"]).group(1)),
        "text": q["question_text"],
        "images": q["question_images"],
        "choices": dict(sorted((q.get("choices") or {}).items())),
        "answer": q["answer"],
        "answerImages": q["answer_images"],
        "why": q["answer_description"],
        "votes": q["answers_community"],
        # Usernames are deliberately left out.
        "comments": [{"v": votes(c), "t": c["content"]} for c in comments if votes(c) > 0],
        "url": q["url"],
    })


def js(value):
    text = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return text.replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


# Case-study scenarios are missing from the source files, so they are kept by hand in cases.json.
cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
(HERE / "data.js").write_text(f"window.QUESTIONS={js(out)};\nwindow.CASES={js(cases)};\n", encoding="utf-8")
print(f"wrote {len(out)} questions")
