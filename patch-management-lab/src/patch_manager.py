#!/usr/bin/env python3
"""Safe CSV-based patch management lab simulator."""
import argparse
import csv
import json
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENDPOINTS = ROOT / "data" / "endpoints.csv"
UPDATES = ROOT / "data" / "updates.csv"
REPORTS = ROOT / "reports"
SLA_DAYS = {"Critical": 7, "High": 7, "Medium": 30, "Low": 90}
VALID_STATUS = {"installed", "missing"}

def load_csv(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save_csv(path, rows):
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

def assess(today=None):
    today = today or date.today()
    endpoints = {e["hostname"]: e for e in load_csv(ENDPOINTS)}
    results = []
    for update in load_csv(UPDATES):
        host = update["hostname"]
        if host not in endpoints:
            raise ValueError(f"Unknown endpoint: {host}")
        severity = update["severity"]
        if severity not in SLA_DAYS:
            raise ValueError(f"Invalid severity: {severity}")
        if update["status"] not in VALID_STATUS:
            raise ValueError(f"Invalid status: {update['status']}")
        released = date.fromisoformat(update["release_date"])
        age = (today - released).days
        sla = SLA_DAYS[severity]
        missing = update["status"] == "missing"
        results.append({
            **update,
            "role": endpoints[host]["role"],
            "ring": endpoints[host]["ring"],
            "age_days": age,
            "sla_days": sla,
            "overdue": str(missing and age > sla).lower(),
            "compliant": str(not missing or age <= sla).lower(),
        })
    REPORTS.mkdir(exist_ok=True)
    save_csv(REPORTS / "assessment.csv", results)
    (REPORTS / "assessment.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    total = len(results)
    installed = sum(r["status"] == "installed" for r in results)
    overdue = sum(r["overdue"] == "true" for r in results)
    summary = {"assessed": total, "installed": installed, "missing": total-installed,
               "overdue": overdue, "compliance_percent": round((total-overdue)/total*100, 1) if total else 100.0}
    print(json.dumps(summary, indent=2))
    return results, summary

def deploy(ring):
    endpoints = {e["hostname"]: e for e in load_csv(ENDPOINTS)}
    updates = load_csv(UPDATES)
    changed = []
    for row in updates:
        if row["hostname"] not in endpoints:
            raise ValueError(f"Unknown endpoint: {row['hostname']}")
        if endpoints[row["hostname"]]["ring"] == ring and row["status"] == "missing":
            row["status"] = "installed"
            changed.append(f'{row["hostname"]}: {row["kb_id"]}')
    save_csv(UPDATES, updates)
    print(f"Simulated deployment ring={ring}; installed={len(changed)}")
    for item in changed:
        print(f"  - {item}")
    return changed

def main():
    parser = argparse.ArgumentParser(description="Patch management lab simulator")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("assess", help="Assess patch compliance and export reports")
    d = sub.add_parser("deploy", help="Simulate deployment to a ring")
    d.add_argument("--ring", choices=["workstation", "server"], required=True)
    args = parser.parse_args()
    if args.command == "assess":
        assess()
    elif args.command == "deploy":
        deploy(args.ring)

if __name__ == "__main__":
    main()
