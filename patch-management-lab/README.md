# Patch Management Lab

A portfolio-ready, **safe simulation** of an enterprise patch-management workflow. It inventories endpoints, evaluates patch compliance against a baseline, identifies missing updates, applies a simulated deployment policy, and exports audit-friendly reports.

> **Lab scope:** This project uses sample endpoint and update data. It does not connect to real machines, download updates, or install patches. The simulation makes the workflow reproducible without changing your computer or network.

## Scenario
You are the systems administrator for a small organization with Windows and Linux endpoints. Security policy requires critical and high-severity updates to be installed within 7 days, medium updates within 30 days, and low updates within 90 days. Servers are placed in a maintenance window and workstations are eligible for the standard deployment ring.

## Features
- Endpoint inventory and update catalog in CSV
- Compliance evaluation by severity and patch age
- Deployment-ring and maintenance-window policy checks
- Simulated patch deployment with before/after status
- CSV and JSON reports
- Unit tests and a generated dashboard screenshot

## Quick start
Requires Python 3.9+; no third-party packages required.

```bash
python src/patch_manager.py assess
python src/patch_manager.py deploy --ring workstation
python src/patch_manager.py assess
python -m unittest discover -s tests -v
```

Reports are written to `reports/`. The initial assessment should identify overdue/missing updates. The simulated workstation deployment changes eligible records to `installed`; server records are not touched by that ring.

## Repository map
```text
patch-management-lab/
├── data/                 # Sample endpoint and update data
├── docs/                 # Project write-up, runbook, and policy
├── reports/              # Example generated reports
├── screenshots/          # Dashboard evidence
├── src/                  # CLI and patch-management logic
├── tests/                # Unit tests
└── README.md
```

## Evidence
See `screenshots/compliance_dashboard.png` and the example reports in `reports/`.

## Security and operational notes
- Validate updates in a test ring before production.
- Back up critical systems and confirm recovery procedures.
- Use change tickets, maintenance windows, staged rollouts, and rollback plans.
- This lab is a simulation; production deployment requires an approved patch platform (for example, Intune, WSUS, Configuration Manager, or an enterprise Linux management service).

## Author
Your Name — replace this line with your name and add your own lab date/results before publishing.
