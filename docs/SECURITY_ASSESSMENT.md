# Security assessment report

**Assessment:** Offline security monitoring and incident-response exercise  
**Scope:** Synthetic JSONL events only  
**Authorization:** Local educational use  
**Date:** 2026-12-23

## Executive summary

The engine validates synthetic events, applies four deterministic rules, and
creates a timeline for analyst review. The bundled stream generated the four
expected alert types. No live collection or response action is implemented.

## Findings from the synthetic stream

| Rule | Severity | Result |
|---|---|---|
| IR-001 | High | Repeated login failures detected |
| IR-002 | High | Simulated admin-role change detected |
| IR-003 | Medium | Large simulated export detected |
| IR-004 | Critical | Synthetic endpoint alert detected |

These findings describe seeded training data and do not describe a real system.

## Evidence and limitations

- 3 automated tests passed.
- Repository safety checks passed.
- Malformed events are rejected.
- Detection windows, enrichment, deduplication, storage, and human triage are
  simplified for the exercise.
