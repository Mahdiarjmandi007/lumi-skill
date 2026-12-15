#!/usr/bin/env python3
"""Persistent JSON learning state, mastery estimation, and spaced-repetition scheduler."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any


def load_state(path: Path) -> dict[str, Any]:
    """Load an existing learning state file or raise FileNotFoundError."""
    if not path.is_file():
        raise FileNotFoundError(f"No learning state file found at {path}.")
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(path: Path, state: dict[str, Any]) -> None:
    """Persist learning state JSON to disk."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def init_state(path: Path, subject: str, objectives: list[str] | None = None) -> dict[str, Any]:
    """Create a new learning session state file."""
    state: dict[str, Any] = {
        "subject": subject,
        "objectives": objectives or [],
        "current_stage": "diagnostic",
        "topics": {},
    }
    save_state(path, state)
    return state


def record_review(
    path: Path,
    topic: str,
    rating: int,
    today: date | None = None,
    misconception: str | None = None,
) -> dict[str, Any]:
    """Record a confirmed review (rating 1=fail, 2=hard, 3=good, 4=easy) and update schedule."""
    if rating not in (1, 2, 3, 4):
        raise ValueError("Rating must be 1 (fail), 2 (hard), 3 (good), or 4 (easy).")

    cur_date = today or date.today()
    state = load_state(path) if path.is_file() else init_state(path, subject=topic)
    topics = state.setdefault("topics", {})
    entry = topics.setdefault(
        topic,
        {
            "reps": 0,
            "interval_days": 0,
            "ease": 2.5,
            "attempts": 0,
            "successes": 0,
            "estimated_mastery": 0.0,
            "misconceptions": [],
            "next_review": cur_date.isoformat(),
        },
    )

    entry["attempts"] += 1
    # ponytail: simplified SM-2 interval scheduler; swap in py-fsrs if full FSRS-5 weights are needed.
    if rating == 1:
        entry["reps"] = 0
        entry["interval_days"] = 1
        entry["ease"] = max(1.3, round(entry["ease"] - 0.2, 2))
    else:
        entry["successes"] += 1
        entry["reps"] += 1
        if entry["reps"] == 1:
            entry["interval_days"] = 1
        elif entry["reps"] == 2:
            entry["interval_days"] = 6
        else:
            factor = entry["ease"] * (0.85 if rating == 2 else (1.15 if rating == 4 else 1.0))
            entry["interval_days"] = max(1, round(entry["interval_days"] * factor))
        if rating == 2:
            entry["ease"] = max(1.3, round(entry["ease"] - 0.1, 2))
        elif rating == 4:
            entry["ease"] = round(entry["ease"] + 0.1, 2)

    entry["estimated_mastery"] = round(entry["successes"] / entry["attempts"], 2)
    entry["last_reviewed"] = cur_date.isoformat()
    entry["next_review"] = (cur_date + timedelta(days=entry["interval_days"])).isoformat()

    if misconception and misconception not in entry["misconceptions"]:
        entry["misconceptions"].append(misconception)

    save_state(path, state)
    return entry


def due_topics(path: Path, today: date | None = None) -> list[str]:
    """Return topics whose next_review date is on or before today."""
    cur_date = (today or date.today()).isoformat()
    state = load_state(path)
    return [
        name
        for name, info in state.get("topics", {}).items()
        if str(info.get("next_review", "")) <= cur_date
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage Lumi persistent learning state.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Initialize a learning state file.")
    p_init.add_argument("--file", default=".lumi-state.json")
    p_init.add_argument("--subject", required=True)
    p_init.add_argument("--objective", action="append", default=[])

    p_rev = sub.add_parser("record-review", help="Record a confirmed review outcome.")
    p_rev.add_argument("--file", default=".lumi-state.json")
    p_rev.add_argument("--topic", required=True)
    p_rev.add_argument("--rating", type=int, required=True, choices=[1, 2, 3, 4])
    p_rev.add_argument("--misconception", default=None)

    p_status = sub.add_parser("status", help="Show current learning state.")
    p_status.add_argument("--file", default=".lumi-state.json")

    p_due = sub.add_parser("due", help="List topics due for review.")
    p_due.add_argument("--file", default=".lumi-state.json")

    args = parser.parse_args()
    state_path = Path(args.file)

    try:
        if args.cmd == "init":
            print(json.dumps(init_state(state_path, args.subject, args.objective), indent=2))
        elif args.cmd == "record-review":
            print(json.dumps(record_review(state_path, args.topic, args.rating, misconception=args.misconception), indent=2))
        elif args.cmd == "status":
            print(json.dumps(load_state(state_path), indent=2))
        elif args.cmd == "due":
            print(json.dumps({"due": due_topics(state_path)}, indent=2))
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
