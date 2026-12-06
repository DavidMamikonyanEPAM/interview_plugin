#!/usr/bin/env python3
"""Read the interview questions (data/questions.json). Standard library only.

This file has no expected answers. Mentors keep those in the separate mentor plugin.

Commands:
  skills                                         list skills with question counts
  questions --skills A,B [--difficulty Basic,Core]
"""
import argparse
import json
import os
import sys

DEFAULT_FILE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "questions.json"
)


def split(value):
    return [x.strip().lower() for x in value.split(",") if x.strip()]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--file", default=os.environ.get("INTERVIEW_QUESTIONS", DEFAULT_FILE))
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("skills")
    q = sub.add_parser("questions")
    q.add_argument("--skills", required=True)
    q.add_argument("--difficulty", default="")
    args = p.parse_args()

    with open(args.file, encoding="utf-8") as f:
        items = json.load(f)

    if args.cmd == "skills":
        out = {}
        for it in items:
            s = out.setdefault(it["skill"], {"skill": it["skill"], "total": 0, "Basic": 0, "Core": 0, "Stretch": 0})
            s["total"] += 1
            if it["difficulty"] in s:
                s[it["difficulty"]] += 1
        result = sorted(out.values(), key=lambda s: (-s["total"], s["skill"]))
    else:
        skills = split(args.skills)
        diffs = split(args.difficulty)
        known = {it["skill"].lower() for it in items}
        unknown = [s for s in skills if s not in known]
        if unknown:
            sys.exit("Unknown skill(s): %s" % ", ".join(unknown))
        result = [
            it for it in items
            if it["skill"].lower() in skills and (not diffs or it["difficulty"].lower() in diffs)
        ]

    json.dump(result, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == "__main__":
    main()
