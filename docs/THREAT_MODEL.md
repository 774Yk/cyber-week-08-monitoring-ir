# Threat model

## Scope

The target is the synthetic `sample-data/events.jsonl` stream. The operator is
authorized to analyze the local file.

## Assets and threats

| Asset | Threat | Control |
|---|---|---|
| Event data | Personal-data exposure | Synthetic data and local-only input |
| Alert timeline | Altered evidence | Deterministic parsing and indexed events |
| Detection rules | False positives or misses | Tests and documented limits |
| Response process | Unsafe automated action | No response executor exists |

## Response workflow

1. Preserve the input file and generated timeline.
2. Review the alert context and event indexes.
3. Confirm scope with the asset owner.
4. Record containment and recovery decisions separately.
5. Close the incident with lessons learned.

The tool does not disable accounts, isolate hosts, delete data, or contact any
system.
