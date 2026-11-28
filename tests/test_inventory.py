"""核对文件覆盖、真实调用入口和清单变更检测。"""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from inventory import inspect


BASE = Path(__file__).resolve().parents[1]
INPUTS = BASE / "inputs"


class InventoryTest(unittest.TestCase):
    def test_all_inputs_are_declared(self):
        actual = {p.relative_to(INPUTS).as_posix() for p in INPUTS.rglob("*") if p.is_file()}
        self.assertEqual(set(inspect(INPUTS)), actual - {"manifest.json"})

    def test_command_lists_inputs(self):
        process = subprocess.run(
            [sys.executable, str(BASE / "inventory.py"), str(INPUTS)],
            encoding="utf-8", capture_output=True, check=True,
        )
        self.assertEqual(process.stdout.splitlines(), list(inspect(INPUTS)))

    def test_changed_file_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            (directory / "manifest.json").write_text(json.dumps({"files": {"scene": "0" * 64}}), encoding="utf-8")
            (directory / "scene").write_text("changed", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "scene"):
                list(inspect(directory))
