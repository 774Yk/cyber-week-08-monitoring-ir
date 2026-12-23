# Week 8 — Security Monitoring and Incident Response

An offline monitoring exercise that parses synthetic JSONL events, applies
simple detection rules, and produces an incident timeline. It demonstrates
alert triage without collecting live telemetry or contacting external systems.

## Attribution

- Author: `Y_774`
- Telegram: `@Y_774`
- Instagram: `@Y.77.4`
- GitHub: [`774Yk`](https://github.com/774Yk)
- Email: `yassenalhajere@gmail.com`

## Safety boundary

The project reads only the local event file supplied to the CLI. All events are
synthetic. It does not monitor devices, connect to networks, execute response
actions, or attack systems. It contains no malware, credential theft,
persistence, DDoS, destructive exploit, or evasion capability.

## Quick start

```bash
python -m unittest discover -s tests -v
python tools/security_checks.py
python -m irtool.cli sample-data/events.jsonl
```

The sample produces alerts for repeated login failures, a simulated admin-role
change, a large simulated export, and a synthetic endpoint alert.

## Detection rules

- `IR-001` — three or more login failures by one actor in the event window.
- `IR-002` — an account receives the simulated admin role.
- `IR-003` — a simulated export contains at least 100 records.
- `IR-004` — a synthetic malware alert is emitted.

## Files

- `irtool/engine.py` — parser, rules, and timeline output.
- `irtool/cli.py` — local JSONL event CLI.
- `sample-data/events.jsonl` — synthetic event stream.
- `tests/` — parser and detection tests.
- `docs/ARCHITECTURE.md` — data flow and boundaries.
- `docs/THREAT_MODEL.md` — assets and abuse cases.
- `docs/SECURITY_ASSESSMENT.md` — assessment report.
- `.github/workflows/ci.yml` — CI and secret scanning.
- `CURRICULUM_PROGRESS.md` — curriculum status.

## Responsible disclosure and ethics

Collect and analyze telemetry only with authorization. Minimize personal data,
protect timelines and alerts, preserve evidence integrity, and route incidents
through the owner's response process. This repository contains synthetic events
and no real identities.

## Portfolio descriptions

**CV bullet:** Built an offline Python security-monitoring exercise that parses
synthetic events, detects repeated authentication failures and privilege
changes, and produces a structured incident timeline with CI checks.

**LinkedIn:** Completed Week 8 of a cybersecurity portfolio curriculum by
building a safe incident-response lab with synthetic telemetry, deterministic
detections, evidence timelines, threat modeling, and offline validation.

## License

Educational use only; see `LICENSE`.
