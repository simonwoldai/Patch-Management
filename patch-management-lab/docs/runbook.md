# Operator Runbook

## Prerequisites
Python 3.9 or newer. No external libraries are required.

## Baseline assessment
```bash
python src/patch_manager.py assess
```
Review `reports/assessment.csv` and `reports/assessment.json`. Prioritize critical/high overdue updates.

## Staged deployment simulation
```bash
python src/patch_manager.py deploy --ring workstation
```
The command marks missing updates on endpoints in the workstation ring as installed. It does not modify server records.

## Verify
```bash
python src/patch_manager.py assess
python -m unittest discover -s tests -v
```

## Reset sample data
Restore `data/updates.csv` from Git or unzip a clean copy of the lab. The deploy command updates this CSV in place.

## Troubleshooting
- `FileNotFoundError`: run commands from the repository root.
- Invalid date/status/severity: check the CSV values against the headers and allowed values in the script.
- No deployment candidates: verify that the chosen ring contains endpoints with `missing` updates.
