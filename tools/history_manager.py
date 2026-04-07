#!/usr/bin/env python3
"""
Translation history manager.

Stores translation records in an append-only JSONL file for persistence.
Supports logging new translations, searching past records, and statistics.

Usage:
    python3 history_manager.py --action log --source-lang zh --target-lang en \
        --mode mode1 --source-text "原文" --result-summary "Translation" --terms "AI,ML"
    python3 history_manager.py --action search --query "GDPR"
    python3 history_manager.py --action search --source-lang zh --target-lang en
    python3 history_manager.py --action stats
    python3 history_manager.py --action recent --limit 10
    python3 history_manager.py --action clear
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

HISTORY_DIR = Path(__file__).resolve().parent.parent / "cache" / "history"
HISTORY_FILE = HISTORY_DIR / "translations.jsonl"


def ensure_dir() -> None:
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)


def text_hash(text: str) -> str:
    return hashlib.sha256(text.strip().encode()).hexdigest()[:16]


def load_all() -> list[dict]:
    if not HISTORY_FILE.exists():
        return []
    records = []
    for line in HISTORY_FILE.read_text(encoding="utf-8").strip().split("\n"):
        line = line.strip()
        if line:
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return records


def append_record(record: dict) -> None:
    ensure_dir()
    with HISTORY_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def action_log(
    source_lang: str,
    target_lang: str,
    mode: str,
    source_text: str,
    result_summary: str,
    terms: str = "",
) -> None:
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "source_text_hash": text_hash(source_text),
        "source_text_preview": source_text[:200],
        "result_preview": result_summary[:200],
        "source_lang": source_lang,
        "target_lang": target_lang,
        "mode": mode,
        "terms": [t.strip() for t in terms.split(",") if t.strip()] if terms else [],
    }
    append_record(record)
    print(json.dumps({"status": "logged", "hash": record["source_text_hash"]},
                     ensure_ascii=False, indent=2))


def action_search(
    query: Optional[str] = None,
    source_lang: Optional[str] = None,
    target_lang: Optional[str] = None,
    mode: Optional[str] = None,
    limit: int = 20,
) -> None:
    records = load_all()
    results = []

    for r in reversed(records):
        if source_lang and r.get("source_lang") != source_lang:
            continue
        if target_lang and r.get("target_lang") != target_lang:
            continue
        if mode and r.get("mode") != mode:
            continue
        if query:
            q = query.lower()
            searchable = (
                r.get("source_text_preview", "").lower()
                + " " + r.get("result_preview", "").lower()
                + " " + " ".join(r.get("terms", []))
            )
            if q not in searchable:
                continue
        results.append(r)
        if len(results) >= limit:
            break

    print(json.dumps({"count": len(results), "results": results},
                     ensure_ascii=False, indent=2))


def action_stats() -> None:
    records = load_all()
    if not records:
        print(json.dumps({"total": 0}, ensure_ascii=False, indent=2))
        return

    lang_pairs: dict[str, int] = {}
    modes: dict[str, int] = {}
    all_terms: dict[str, int] = {}

    for r in records:
        pair = f"{r.get('source_lang', '?')} → {r.get('target_lang', '?')}"
        lang_pairs[pair] = lang_pairs.get(pair, 0) + 1
        m = r.get("mode", "unknown")
        modes[m] = modes.get(m, 0) + 1
        for t in r.get("terms", []):
            all_terms[t] = all_terms.get(t, 0) + 1

    top_terms = sorted(all_terms.items(), key=lambda x: -x[1])[:20]

    print(json.dumps({
        "total": len(records),
        "lang_pairs": lang_pairs,
        "modes": modes,
        "top_terms": dict(top_terms),
        "first_record": records[0].get("timestamp", ""),
        "last_record": records[-1].get("timestamp", ""),
    }, ensure_ascii=False, indent=2))


def action_recent(limit: int = 10) -> None:
    records = load_all()
    recent = list(reversed(records[-limit:]))
    print(json.dumps({"count": len(recent), "results": recent},
                     ensure_ascii=False, indent=2))


def action_clear() -> None:
    if HISTORY_FILE.exists():
        count = len(load_all())
        HISTORY_FILE.unlink()
        print(json.dumps({"status": "cleared", "removed": count},
                         ensure_ascii=False, indent=2))
    else:
        print(json.dumps({"status": "empty"}, ensure_ascii=False, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="Translation history manager")
    parser.add_argument("--action", required=True,
                        choices=["log", "search", "stats", "recent", "clear"])
    parser.add_argument("--source-lang", help="Source language")
    parser.add_argument("--target-lang", help="Target language")
    parser.add_argument("--mode", help="Translation mode (mode1-5)")
    parser.add_argument("--source-text", help="Source text (for log)")
    parser.add_argument("--result-summary", help="Result summary (for log)")
    parser.add_argument("--terms", default="", help="Comma-separated terms (for log)")
    parser.add_argument("--query", help="Search query (for search)")
    parser.add_argument("--limit", type=int, default=20, help="Max results")

    args = parser.parse_args()

    if args.action == "log":
        if not all([args.source_lang, args.target_lang, args.mode, args.source_text]):
            print("Error: --source-lang, --target-lang, --mode, --source-text required for log",
                  file=sys.stderr)
            sys.exit(1)
        action_log(args.source_lang, args.target_lang, args.mode,
                   args.source_text, args.result_summary or "", args.terms)

    elif args.action == "search":
        action_search(args.query, args.source_lang, args.target_lang, args.mode, args.limit)

    elif args.action == "stats":
        action_stats()

    elif args.action == "recent":
        action_recent(args.limit)

    elif args.action == "clear":
        action_clear()


if __name__ == "__main__":
    main()
