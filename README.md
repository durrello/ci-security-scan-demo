# ci-security-scan-demo

A small Flask service and a GitHub Actions workflow that scans it and publishes the results as SARIF code scanning alerts. Built for a conference talk, "Adding a Security Scan to CI Without Drowning in Alerts".

## What is in here

- `app/main.py`: three routes (`/health`, `/greet`, `/uptime`).
- `tests/`: two pytest tests.
- `.github/workflows/security-scan.yml`: runs tests, then Trivy (dependencies and Dockerfile) and Bandit (Python source), and uploads both as SARIF.
- `docs/triage.md`: the routine for deciding what to fix first.

## Intentional findings

This repo contains two deliberate weak spots so the scan has something to report:

- `requirements.txt` pins an older Flask release.
- `/uptime` calls a shell with `shell=True`.

They are there for the demo. Do not copy them into real code.

## Run locally

Use Python 3.12. The pinned older Flask does not import on Python 3.14.

```
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -q
bandit -r app
```

## Notes

- Alerts appear under Security, Code scanning, on the repository page, after the workflow has run on GitHub. Code scanning on private repositories needs GitHub Advanced Security, so keep this repo public.
- The scan reports only. It does not block merges (`exit-code: "0"`). See `docs/triage.md` for when to turn enforcement on.
- No claims are made about the number of findings. Run it and read the results.
