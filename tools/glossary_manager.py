#!/usr/bin/env python3
"""
Persistent glossary cache manager.

Stores verified terminology translations in domain-keyed JSON files.
Cache-first: lookup before searching the web; add after verification.

Usage:
    python3 glossary_manager.py --action lookup --term "GDPR" --domain legal
    python3 glossary_manager.py --action add --term "GDPR" --translation "通用数据保护条例" \
        --domain legal --source-url "https://..."
    python3 glossary_manager.py --action list --domain legal
    python3 glossary_manager.py --action export --domain legal --output /tmp/legal_glossary.json
    python3 glossary_manager.py --action list-domains
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

CACHE_DIR = Path(__file__).resolve().parent.parent / "cache" / "glossary"


def ensure_cache_dir() -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)


def domain_path(domain: str) -> Path:
    safe = domain.lower().replace(" ", "_").replace("/", "_")
    return CACHE_DIR / f"{safe}.json"


def load_domain(domain: str) -> list[dict]:
    p = domain_path(domain)
    if not p.exists():
        return []
    return json.loads(p.read_text(encoding="utf-8"))


def save_domain(domain: str, entries: list[dict]) -> None:
    ensure_cache_dir()
    p = domain_path(domain)
    p.write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")


def action_lookup(term: str, domain: str = "general") -> None:
    entries = load_domain(domain)
    needle = term.lower().strip()
    hits = [e for e in entries if e.get("source_term", "").lower() == needle]

    if not hits and domain != "general":
        general = load_domain("general")
        hits = [e for e in general if e.get("source_term", "").lower() == needle]

    if hits:
        print(json.dumps({"status": "hit", "term": term, "domain": domain, "entries": hits},
                         ensure_ascii=False, indent=2))
    else:
        print(json.dumps({"status": "miss", "term": term, "domain": domain},
                         ensure_ascii=False, indent=2))


def action_add(
    term: str,
    translation: str,
    domain: str = "general",
    source_url: str = "",
    confidence: str = "high",
    notes: str = "",
) -> None:
    entries = load_domain(domain)
    needle = term.lower().strip()

    existing = [e for e in entries if e.get("source_term", "").lower() == needle
                and e.get("target_term", "").lower() == translation.lower().strip()]
    if existing:
        existing[0]["updated_at"] = datetime.now(timezone.utc).isoformat()
        if source_url and source_url not in existing[0].get("source_urls", []):
            existing[0].setdefault("source_urls", []).append(source_url)
        save_domain(domain, entries)
        print(json.dumps({"status": "updated", "term": term, "domain": domain},
                         ensure_ascii=False, indent=2))
        return

    new_entry = {
        "source_term": term,
        "target_term": translation,
        "domain": domain,
        "confidence": confidence,
        "source_urls": [source_url] if source_url else [],
        "notes": notes,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }
    entries.append(new_entry)
    save_domain(domain, entries)
    print(json.dumps({"status": "added", "term": term, "domain": domain, "entry": new_entry},
                     ensure_ascii=False, indent=2))


def action_list(domain: str = "general") -> None:
    entries = load_domain(domain)
    if not entries:
        print(json.dumps({"domain": domain, "count": 0, "entries": []},
                         ensure_ascii=False, indent=2))
        return
    print(json.dumps({"domain": domain, "count": len(entries), "entries": entries},
                     ensure_ascii=False, indent=2))


def action_list_domains() -> None:
    ensure_cache_dir()
    domains = []
    for p in sorted(CACHE_DIR.glob("*.json")):
        entries = json.loads(p.read_text(encoding="utf-8"))
        domains.append({"domain": p.stem, "count": len(entries)})
    print(json.dumps({"domains": domains}, ensure_ascii=False, indent=2))


def action_export(domain: str, output: str) -> None:
    entries = load_domain(domain)
    Path(output).write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "exported", "domain": domain, "count": len(entries), "path": output},
                     ensure_ascii=False, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="Glossary cache manager")
    parser.add_argument("--action", required=True,
                        choices=["lookup", "add", "list", "list-domains", "export"])
    parser.add_argument("--term", help="Source term to look up or add")
    parser.add_argument("--translation", help="Verified translation (for add)")
    parser.add_argument("--domain", default="general", help="Domain key (e.g., legal, medical, tech)")
    parser.add_argument("--source-url", default="", help="Reference URL")
    parser.add_argument("--confidence", default="high", choices=["high", "medium", "low"])
    parser.add_argument("--notes", default="", help="Additional notes")
    parser.add_argument("--output", help="Output file path (for export)")

    args = parser.parse_args()

    if args.action == "lookup":
        if not args.term:
            print("Error: --term required for lookup", file=sys.stderr)
            sys.exit(1)
        action_lookup(args.term, args.domain)

    elif args.action == "add":
        if not args.term or not args.translation:
            print("Error: --term and --translation required for add", file=sys.stderr)
            sys.exit(1)
        action_add(args.term, args.translation, args.domain,
                   args.source_url, args.confidence, args.notes)

    elif args.action == "list":
        action_list(args.domain)

    elif args.action == "list-domains":
        action_list_domains()

    elif args.action == "export":
        if not args.output:
            print("Error: --output required for export", file=sys.stderr)
            sys.exit(1)
        action_export(args.domain, args.output)


if __name__ == "__main__":
    main()
