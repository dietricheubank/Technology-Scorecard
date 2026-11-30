# Changelog

## 1.0.0 (2026-11-30)

First stable release. Turn a handful of service KPIs into an honest executive scorecard, with each KPI judged in the direction that's good for it.

### What's in 1.0
- Status against target for metrics where higher is better and where lower is better.
- Trend across snapshots, with each change marked as an improvement or not.
- Units read naturally: "99.91%" stays tight, "3.2 hours" gets a space.
- A browser demo, now with a fix so the delete button removes the row it sits on: https://dietricheubank.github.io/demos/technology-scorecard/

### Run it
```bash
python cli.py examples/fictional-metrics.json
python -m unittest discover -s tests -v
```
Python 3.11 or newer, no third-party packages.

### Limits
The browser demo shows one period; trends are in Python only. All metrics are fictional.
