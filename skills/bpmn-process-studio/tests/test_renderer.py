import pathlib
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]

class RendererTests(unittest.TestCase):
    def test_examples(self):
        for name in ("approvazione-acquisto", "collaborazione"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                out = pathlib.Path(tmp) / "diagram.svg"
                cmd = [sys.executable, str(ROOT / "scripts/render_bpmn.py"), str(ROOT / "examples" / (name + ".json")), "--out", str(out), "--strict"]
                result = subprocess.run(cmd, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertTrue(out.exists())
                self.assertEqual(ET.parse(out).getroot().tag, "{http://www.w3.org/2000/svg}svg")
    def test_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = pathlib.Path(tmp) / "invalid.json"
            src.write_text("{", encoding="utf-8")
            result = subprocess.run([sys.executable, str(ROOT / "scripts/render_bpmn.py"), str(src), "--out", str(pathlib.Path(tmp) / "out.svg")], capture_output=True)
            self.assertNotEqual(result.returncode, 0)

if __name__ == "__main__":
    unittest.main()
