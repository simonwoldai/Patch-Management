# Project Write-up: Patch Management and Compliance Lab

## 1. Objective
Build a repeatable patch-management workflow that inventories endpoints, checks update status against a severity-based service-level objective (SLA), stages deployments by ring, and produces evidence for review.

## 2. Business problem
Unpatched endpoints increase exposure to known vulnerabilities and create inconsistent system states. Administrators need a consistent way to identify missing updates, prioritize remediation, avoid disruptive deployments, and demonstrate compliance.

## 3. Lab design
The sample environment contains five endpoints: three workstations and two servers across Windows and Ubuntu. Each endpoint belongs to a deployment ring and has a defined maintenance window. A CSV update catalog records update ID, severity, release date, and installation state.

## 4. Patch policy
| Severity | Target installation window |
|---|---:|
| Critical | 7 days |
| High | 7 days |
| Medium | 30 days |
| Low | 90 days |

A missing update is marked overdue when its age exceeds the SLA for its severity. Deployment is simulated only for the selected ring. Server updates are kept separate from workstation updates to support controlled rollout.

## 5. Implementation
`src/patch_manager.py` provides:
- `assess`: calculates update age, SLA, overdue state, endpoint compliance, and exports CSV/JSON.
- `deploy --ring`: simulates installation of eligible missing updates in one ring.
- Input validation for unknown endpoints, invalid dates, severities, and statuses.

## 6. Validation and test plan
1. Run the initial assessment and confirm missing updates are identified.
2. Run the workstation deployment.
3. Re-run assessment and confirm eligible workstation updates are installed.
4. Confirm server records remain unchanged.
5. Run the unit tests and inspect the generated reports.

## 7. Results
The included dataset is intentionally mixed: some updates are installed, some are missing, and some are overdue. This creates a realistic compliance baseline. The screenshot and report files in this repository are example evidence generated from the included sample data.

## 8. Limitations
This is a local simulation, not a production patch orchestration product. It does not scan devices, authenticate to endpoints, retrieve vendor advisories, or install operating-system updates. Dates and update IDs are illustrative lab data.

## 9. Recommended production improvements
- Integrate endpoint management APIs and authenticated inventory collection.
- Add maintenance-window enforcement using an approved scheduler.
- Add pre-deployment health checks, backup verification, and rollback workflows.
- Add approval gates, change-ticket references, and notification integrations.
- Store signed, timestamped reports in a central audit repository.

## 10. Conclusion
The lab demonstrates the core patch-management lifecycle: inventory, assess, prioritize, deploy in rings, and report. It provides a safe starting point for explaining patch governance and automation in a GitHub portfolio.
