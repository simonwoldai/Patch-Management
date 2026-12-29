# Patch Policy (Lab)

## Purpose
Define severity-based remediation targets and controlled deployment rings for the simulated environment.

## SLAs
- Critical: 7 calendar days
- High: 7 calendar days
- Medium: 30 calendar days
- Low: 90 calendar days

## Rings
- Workstation: routine user endpoints, Saturday 02:00–04:00.
- Server: infrastructure workloads, Sunday 01:00–03:00; requires a separate approved deployment.

## Controls
- Assess before deployment.
- Deploy in a limited ring first.
- Review service health and application compatibility.
- Preserve a report before and after deployment.
- Escalate overdue critical/high updates.
- Production changes require an owner, approval, maintenance window, backup validation, and rollback plan.

This policy is illustrative and should be adapted to organizational risk and regulatory requirements.
