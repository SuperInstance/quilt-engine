"""An installed quilt_engine must carry the data files it reads."""

import fnmatch
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestPackageData(unittest.TestCase):
    def test_every_data_file_is_declared(self):
        config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        declared = config["tool"]["setuptools"].get("package-data", {})
        missing = []
        for path in (ROOT / "quilt_engine").rglob("*"):
            if not path.is_file() or path.suffix in (".py", ".pyc"):
                continue
            package = ".".join(path.parent.relative_to(ROOT).parts)
            if not any(fnmatch.fnmatch(path.name, p) for p in declared.get(package, [])):
                missing.append(f"{package}: {path.name}")
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
