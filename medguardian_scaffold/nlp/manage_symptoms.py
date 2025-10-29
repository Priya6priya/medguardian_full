#!/usr/bin/env python3
"""
Simple CLI to manage nlp/symptoms.json

Usage:
  python manage_symptoms.py list
  python manage_symptoms.py add "new symptom"
  python manage_symptoms.py remove "symptom"
  python manage_symptoms.py validate
  python manage_symptoms.py reset

The script edits the file next to this script (nlp/symptoms.json).
"""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from typing import List

DEFAULT_SYMPTOMS = [
    "fever",
    "cough",
    "headache",
    "sore throat",
    "diarrhea",
    "vomiting",
    "nausea",
    "shortness of breath",
    "breathless",
    "fatigue",
    "loss of smell",
    "anosmia",
]

SYMPTOMS_PATH = Path(__file__).resolve().parent / "symptoms.json"


def load_symptoms() -> List[str]:
    if SYMPTOMS_PATH.exists():
        try:
            with SYMPTOMS_PATH.open("r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list) and all(isinstance(x, str) for x in data):
                # normalize whitespace
                return [x.strip() for x in data if x.strip()]
            else:
                print("symptoms.json is invalid (must be a JSON array of strings)")
                return []
        except Exception as e:
            print("Error reading symptoms.json:", e)
            return []
    return DEFAULT_SYMPTOMS.copy()


def save_symptoms(items: List[str]) -> None:
    # write pretty JSON
    try:
        with SYMPTOMS_PATH.open("w", encoding="utf-8") as f:
            json.dump(items, f, indent=2, ensure_ascii=False)
        print(f"Saved {len(items)} symptoms to {SYMPTOMS_PATH}")
    except Exception as e:
        print("Failed to write symptoms.json:", e)


def list_cmd(args: argparse.Namespace) -> int:
    items = load_symptoms()
    if not items:
        print("(no symptoms found)")
        return 0
    for i, s in enumerate(items, 1):
        print(f"{i}. {s}")
    return 0


def add_cmd(args: argparse.Namespace) -> int:
    if not args.symptom or not args.symptom.strip():
        print("Please provide a non-empty symptom to add.")
        return 2
    items = load_symptoms()
    key = args.symptom.strip()
    if key in items:
        print(f'\"{key}\" already present.')
        return 0
    items.append(key)
    save_symptoms(items)
    return 0


def remove_cmd(args: argparse.Namespace) -> int:
    if not args.symptom or not args.symptom.strip():
        print("Please provide a non-empty symptom to remove.")
        return 2
    items = load_symptoms()
    key = args.symptom.strip()
    if key not in items:
        print(f'\"{key}\" not found.')
        return 0
    items = [x for x in items if x != key]
    save_symptoms(items)
    return 0


def validate_cmd(args: argparse.Namespace) -> int:
    items = load_symptoms()
    if not items:
        print("No symptoms loaded (file missing or invalid).")
        return 1
    dup = set(x for x in items if items.count(x) > 1)
    if dup:
        print("Duplicate symptoms found:", ", ".join(sorted(dup)))
        return 2
    print(f"symptoms.json looks valid ({len(items)} entries).")
    return 0


def reset_cmd(args: argparse.Namespace) -> int:
    save_symptoms(DEFAULT_SYMPTOMS.copy())
    return 0


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="manage_symptoms.py")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("list", help="List symptoms")

    p_add = sub.add_parser("add", help="Add a symptom")
    p_add.add_argument("symptom", help="Symptom text to add")

    p_remove = sub.add_parser("remove", help="Remove a symptom")
    p_remove.add_argument("symptom", help="Symptom text to remove")

    sub.add_parser("validate", help="Validate symptoms.json")
    sub.add_parser("reset", help="Reset symptoms.json to defaults")

    args = parser.parse_args(argv)
    if args.cmd == "list":
        return list_cmd(args)
    if args.cmd == "add":
        return add_cmd(args)
    if args.cmd == "remove":
        return remove_cmd(args)
    if args.cmd == "validate":
        return validate_cmd(args)
    if args.cmd == "reset":
        return reset_cmd(args)
    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
