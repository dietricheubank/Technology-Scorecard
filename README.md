# Technology Scorecard

[![Python tests](https://github.com/dietricheubank/Technology-Scorecard/actions/workflows/test.yml/badge.svg)](https://github.com/dietricheubank/Technology-Scorecard/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Turn a handful of service KPIs into an honest executive scorecard: what's on target, what isn't, and which way each one is moving.

**The decision it supports:** where should leadership attention go this period? Scorecards often get this wrong in a quiet way, by treating every number as "higher is better". Restoration time going up is bad news. Each KPI here declares its direction, so the status and the trend are judged the right way round.

[![Interactive demo: three fictional KPIs, one on target and two flagged for review](docs/images/demo.png)](https://dietricheubank.github.io/demos/technology-scorecard/)

**[Try the live demo](https://dietricheubank.github.io/demos/technology-scorecard/)**. All metrics are fictional.

## Quick start

Python 3.11 or newer. No third-party packages.

```bash
git clone https://github.com/dietricheubank/Technology-Scorecard.git
cd Technology-Scorecard
python cli.py examples/fictional-metrics.json
python -m unittest discover -s tests -v
```

```text
$ python cli.py examples/fictional-metrics.json
TECHNOLOGY SCORECARD — 1/3 on target
Service availability: 99.91% / 99.9% [ON TARGET]
Median restoration time: 3.2 hours / 2 hours [AT RISK]
Milestones delivered: 87% / 90% [AT RISK]
```

Supply a nonempty JSON array. Each metric requires `name`, `actual`, and `target`. The optional `direction` defaults to `up` (higher is better). Set it to `down` for measures such as restoration time, where lower is better. A value equal to the target passes in either direction. Omit `unit` to display a plain number.

## Worked example: choosing the next investment

A fictional IT director has funding for one improvement this month. Run `python cli.py examples/modern-work.json` to score the [three service measures](examples/modern-work.json).

| Service | Evidence this month | Decision |
| --- | --- | --- |
| Clinical endpoints | The 90th-percentile sign-in took 68 seconds against a 45-second ceiling. Staff encounter this delay during shift changes. | Fund a pilot on the slowest workstations. Measure the same percentile at shift change before expanding the refresh. |
| Voice migration | The pilot passed 92% of acceptance checks. The cutover gate requires 100%. | Hold the next migration wave. Assign the failed checks to the voice team and rerun them before setting a cutover date. |
| Conference rooms | 98% of rooms passed their weekly check against a 95% target. | Repair the failing rooms from the maintenance budget and defer the fleet refresh. |

The scorecard flags two services for attention. The director funds the endpoint pilot because the delay already affects staff. The voice team can address its failed checks within the existing pilot budget. Those operating assumptions explain the funding choice.

## What it answers

- **Which KPIs need attention:** each actual is compared with its target in the right direction ([`app.py`](app.py)).
- **Which way things are moving:** successive snapshots show the change for each KPI and whether that change is an improvement ([`history.py`](history.py), [trend tests](tests/test_history.py)).

The [measurement workflow](docs/scorecard-workflow.md) shows where the scorecard fits: defining a KPI and its owner, validating data, explaining variances and assigning actions.

## Limits

- The browser demo shows a single period; trend analysis is in Python only for now.
- Real scorecards need documented data lineage, baselines and an owner for each metric. The examples have none of that because they're made up.

## How I built this

The scorecard reflects how I've run operational reviews for IT services. I set the rules and decide what goes in; I use AI assistants, including Claude, to draft code, tests and documentation. The test suite runs on every push and pull request.

## License

[MIT](LICENSE)
