"""Tests for the offline monitoring and incident-response engine.

Author: Y_774 | Telegram: @Y_774 | Instagram: @Y.77.4 | GitHub: 774Yk
Contact: yassenalhajere@gmail.com
"""
import tempfile
import unittest
from pathlib import Path
from irtool.engine import analyze, detect, parse_events

class MonitoringTests(unittest.TestCase):
    def test_sample_events_generate_expected_alerts(self):
        result = analyze(Path("sample-data/events.jsonl"))
        self.assertEqual(result["event_count"], 6)
        self.assertEqual({a["rule_id"] for a in result["alerts"]}, {"IR-001", "IR-002", "IR-003", "IR-004"})

    def test_malformed_event_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.jsonl"
            path.write_text('{"timestamp":"now"}\n')
            with self.assertRaises(ValueError):
                parse_events(path)

    def test_no_alerts_for_benign_event(self):
        events = [{"timestamp":"2026-12-23T20:00:00Z", "event":"login_success", "actor":"alice", "source":"test"}]
        self.assertEqual(detect(events), [])

if __name__ == "__main__":
    unittest.main()
