<p align="center">
  <img src="assets/logo.png" alt="Cyber Legends official logo" width="220">
</p>

<h1 align="center">ISO 27001 Access Review Auditor</h1>

<p align="center">Audit user access reviews: stale accounts, dormant privileged access, orphans and pending reviewer decisions (A.5.15, A.5.18, A.8.2).</p>

<p align="center"><strong>Cyber Legends, Lahore</strong> | Imagin The Possibility | <a href="https://cyberlegends.org">cyberlegends.org</a></p>

![Example output overview](assets/overview.svg)

## Why this exists

Access reviews fail audits when privileged accounts sit dormant and reviewers rubber stamp. This tool scores every account and lists exactly which ones need revocation or a decision.

## Features

- Stale account detection with a tighter window for privileged access
- Orphan accounts with no manager or owner
- Pending reviewer decisions and disabled-but-privileged flags
- Per-account risk score and recommended action
- Pure Python standard library, no network calls, no data leaves your machine
- Library API (`analyze`) plus a command line interface
- Bundled sample data and a runnable example

## Mapping

ISO/IEC 27001:2022 Annex A.5.15 (access control), A.5.18 (access rights), A.8.2 (privileged access rights).

## Install

```bash
git clone <this-repository>
cd iso27001-access-review-auditor
pip install -e .
```

Python 3.9 or newer. No third party dependencies.

## Usage

```bash
PYTHONPATH=src python -m iso27001_access_review examples/sample.json
# or, after install:
iso27001-access-review-auditor examples/sample.json --output results.json
# or run the bundled example:
python examples/run_example.py
```

Library use:

```python
import json
from iso27001_access_review import analyze

data = json.load(open("examples/sample.json"))
print(analyze(data))
```

## Input format

`{"accounts": [{"username": "a.admin", "privileged": true, "enabled": true, "last_login_days_ago": 120, "manager": "CISO", "review_decision": "pending"}]}`. Optional thresholds: stale_days (90), privileged_stale_days (30).

See `examples/sample.json` for a complete worked example.

## Output

JSON with flagged accounts, risk scores, recommended actions and summary counts.

## Tests

```bash
python -m unittest discover -s tests -v
# or, if pytest is installed:
python -m pytest
```

## Security

See [SECURITY.md](SECURITY.md). Report vulnerabilities privately to
info@cyberlegends.org.

## License

MIT. See [LICENSE](LICENSE).

## About Cyber Legends

Built by Cyber Legends, Lahore, a cybersecurity training, services and
solutions provider. Explore trainings and services at
[cyberlegends.org](https://cyberlegends.org). #CyberLegends
