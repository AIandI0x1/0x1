import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from posture_manifest_check import validate_manifest


class ValidateManifestTests(unittest.TestCase):
    def test_complete_synthetic_manifest(self):
        value = {"claim": "synthetic claim", "command": "synthetic command", "output": "synthetic output"}
        self.assertEqual(validate_manifest(value), [])

    def test_missing_and_blank_fields_are_reported(self):
        errors = validate_manifest({"claim": "   ", "command": 7})
        self.assertIn("claim must be non-empty text", errors)
        self.assertIn("command must be a string", errors)
        self.assertIn("output must be a string", errors)

    def test_non_object_is_rejected(self):
        self.assertEqual(validate_manifest(["synthetic"]), ["top-level JSON value must be an object"])

    def test_command_is_inert_text(self):
        # If this were evaluated, it would raise; validation treats it only as data.
        text = "raise RuntimeError('the command field must not run')"
        value = {"claim": "synthetic", "command": text, "output": "synthetic"}
        self.assertEqual(validate_manifest(value), [])

    def test_cli_reports_structure_only(self):
        value = {"claim": "SYNTHETIC", "command": "SYNTHETIC", "output": "SYNTHETIC"}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manifest.json"
            path.write_text(json.dumps(value), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(Path(__file__).with_name("posture_manifest_check.py")), str(path)],
                check=False, capture_output=True, text=True,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("STRUCTURE COMPLETE", result.stdout)
        self.assertIn("No command executed", result.stdout)

    def test_cli_rejects_malformed_json(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text("{not json", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(Path(__file__).with_name("posture_manifest_check.py")), str(path)],
                check=False, capture_output=True, text=True,
            )
        self.assertEqual(result.returncode, 1)
        self.assertIn("INCOMPLETE", result.stderr)


if __name__ == "__main__":
    unittest.main()
