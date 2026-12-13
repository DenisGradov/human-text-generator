from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
pkg = runpy.run_path(str(ROOT / "install.py"))


class ScreenChecks(unittest.TestCase):
    def test_upgrade_and_contrast(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            dest = project / ".agents/skills" / pkg["NAME"]
            old = pkg["LICENSED_FILES"]
            for name in old:
                path = dest / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes((pkg["SRC"] / name).read_bytes())
            (dest / pkg["STAMP"]).write_text(pkg["fingerprint"](dest, old))
            guide = dest / "references/screens.md"
            guide.write_text("custom")
            with self.assertRaises(ValueError):
                pkg["install"](project, update=True)
            self.assertEqual(guide.read_text(), "custom")
            guide.unlink()
            pkg["install"](project, update=True)
            self.assertEqual(guide.read_bytes(), (pkg["SRC"] / "references/screens.md").read_bytes())
            cmd = [sys.executable, str(dest / "scripts/contrast.py"), "#ffffff"]
            for args, code in [(["#000000"], 0), (["767676"], 0), (["777777"], 1),
                               (["777777", "--large"], 0), (["ffffff80"], 2)]:
                result = subprocess.run(cmd + args, text=True, capture_output=True)
                self.assertEqual(result.returncode, code, result.stdout)
