"""Pull submissions from the Apps Script web app, snapshot the private CSV, write public creatures.json.

Env: SHEET_URL (Apps Script /exec URL), SHEET_TOKEN.
Usage: python scripts/sync.py --csv ../data_private/submissions.csv --json data/creatures.json
"""
import argparse
import csv
import io
import json
import os
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

import requests

TZ = ZoneInfo("America/New_York")


def fnv1a(s: str) -> int:
    h = 0x811C9DC5
    for b in s.encode():
        h ^= b
        h = (h * 0x01000193) & 0xFFFFFFFF
    return h


def iso_week(ts: str) -> str:
    d = datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(TZ)
    y, w, _ = d.isocalendar()
    return f"{y}-W{w:02d}"


def fetch_rows() -> list[dict]:
    url, token = os.environ.get("SHEET_URL"), os.environ.get("SHEET_TOKEN")
    if not url or not token:
        sys.exit("SHEET_URL and SHEET_TOKEN required")
    r = requests.get(url, params={"token": token}, timeout=30)
    r.raise_for_status()
    if not r.text.startswith("timestamp"):
        sys.exit(f"unexpected response: {r.text[:80]!r}")
    return list(csv.DictReader(io.StringIO(r.text)))


def build(rows: list[dict]) -> list[dict]:
    # latest submission per (week, username-lowercase) wins
    latest: dict[tuple, dict] = {}
    for row in sorted(rows, key=lambda x: x["timestamp"]):
        try:
            plw = int(float(row["plw"]))
        except (ValueError, KeyError):
            continue
        user = row["username"].strip()
        if not user or plw < 1:
            continue
        wk = iso_week(row["timestamp"])
        latest[(wk, user.lower())] = {"user": user, "plw": plw}
    weeks: dict[str, list] = {}
    for (wk, _), e in latest.items():
        weeks.setdefault(wk, []).append(e)
    return [
        {"week": wk, "seed": fnv1a(wk), "entries": sorted(es, key=lambda e: (-e["plw"], e["user"].lower()))}
        for wk, es in sorted(weeks.items(), reverse=True)
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    rows = fetch_rows()
    with open(a.csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["timestamp", "username", "plw"], extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    out = build(rows)
    with open(a.json, "w") as f:
        json.dump(out, f, indent=1)
    print(f"{len(rows)} rows -> {len(out)} weeks")


if __name__ == "__main__":
    main()
