import tempfile
import unittest
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import clock
import console
import recovery


class ClockTests(unittest.TestCase):
    def setUp(self):
        settings = dict(name="Test", duration=720, count=2, limit=5, pause=True)
        self.match = clock.start(settings, 1000)

    def test_silent_timer(self):
        match = self.match
        self.assertEqual(clock.check(match, 1299), [])
        self.assertEqual(clock.check(match, 1300), [])
        self.assertEqual(clock.check(match, 1301), [])
        self.assertEqual(clock.check(match, 1600), [])

    def test_scores(self):
        match = self.match
        for value in ("", "-1", "2.5", "6", "abc"):
            clock.enter(match, value, 1001)
        clock.enter(match, "0", 1002)
        clock.enter(match, "5", 1003)
        clock.enter(match, "2", 1004)
        self.assertEqual(match["scores"], [0, 5])
        self.assertEqual(match["status"], "Completed")

    def test_expiration(self):
        match = self.match
        match["duration"] = 600
        messages = clock.enter(match, "3", 1600)
        self.assertEqual(messages[0], "Time Over!")
        self.assertEqual(match["status"], "Expired")
        self.assertEqual(match["scores"], [3])
        self.assertEqual(clock.check(match, 1601), [])
        clock.enter(match, "4", 1602)
        self.assertEqual(match["status"], "Completed")

    def test_pause(self):
        match = self.match
        clock.enter(match, "pause", 1100)
        clock.enter(match, "3", 2100)
        self.assertEqual(match["scores"], [])
        clock.enter(match, "resume", 2200)
        self.assertEqual(clock.check(match, 2399), [])
        self.assertEqual(clock.check(match, 2400), [])
        self.assertEqual(match["elapsed"], 300)

    def test_no_pause(self):
        self.match["pause"] = False
        clock.enter(self.match, "pause", 1050)
        self.assertEqual(self.match["status"], "Running")
        clock.enter(self.match, "finish", 1060)
        self.assertEqual(self.match["status"], "Finished")

    def test_sequential_scores(self):
        with patch('builtins.input', side_effect=['3', '4']) as ask:
            with patch('recovery.save'), patch('sys.stdout', StringIO()):
                console.play(self.match, lambda: 1721)
        self.assertEqual([c.args[0] for c in ask.call_args_list], ['Shot 1: ', 'Shot 2: '])
        self.assertEqual(self.match['scores'], [3, 4])
        self.assertEqual(self.match['status'], 'Completed')

    def test_invalid_session(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            with patch.object(recovery, "path", Path(folder) / "session.json"):
                for data in ("null", '{"status": "Unknown"}'):
                    recovery.path.write_text(data, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        recovery.load()
                    self.assertEqual(recovery.path.read_text(encoding="utf-8"), data)

    def test_recovery(self):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            with patch.object(recovery, "path", Path(folder) / "session.json"):
                self.assertIsNone(recovery.load())
                clock.enter(self.match, "4", 1002)
                recovery.save(self.match)
                match = recovery.load()
                self.assertEqual(match, self.match)
                self.assertEqual(clock.check(match, 1800), ["Time Over!"])
                self.assertEqual(match["elapsed"], 720)
                self.assertEqual(match["status"], "Expired")


if __name__ == "__main__":
    unittest.main()
