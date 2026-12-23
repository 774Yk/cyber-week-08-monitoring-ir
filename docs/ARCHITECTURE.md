# Architecture

```text
+----------------------+   local JSONL read   +-------------------------+
| irtool CLI            | -------------------> | synthetic event stream  |
+----------------------+                         +-------------------------+
          |
          v
+----------------------+   structured output  +-------------------------+
| parser + detections  | -------------------> | alerts + event timeline |
+----------------------+                         +-------------------------+
```

The engine reads newline-delimited JSON, validates required fields, applies
fixed rules, and returns a JSON timeline. It has no network client, scheduler,
response executor, or live telemetry integration.
