"""scripts/install-extension.sh のテスト（本物の code の代わりに、同じメッセージを出す模型を使う）。

    python3 -m unittest discover -s scripts/tests
"""

from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

# 本物の動き: 無いプロファイルを指定すると、作らずに「Profile '...' not found.」と出して終了コード 1
FAKE_CODE = r"""#!/bin/bash
echo "$*" >> "$LOG"
name=""
while [[ $# -gt 0 ]]; do [[ "$1" == --profile ]] && name="$2"; shift; done
if [[ -n "${REMOTE:-}" && -n "$name" ]]; then echo "Ignoring option 'profile': not supported for code." >&2; name=""; fi
if [[ -n "$name" && ",$PROFILES," != *",$name,"* ]]; then echo "Profile '$name' not found." >&2; exit 1; fi
if [[ -n "${BROKEN:-}" ]]; then echo "disk full" >&2; exit 7; fi
echo "Extension 'atcoder-practice.vsix' was successfully installed."
"""


class InstallExtensionTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "scripts").mkdir()
        shutil.copy(REPO_ROOT / "scripts" / "install-extension.sh", self.root / "scripts")
        ext = self.root / "tools" / "vscode-atcoder"
        ext.mkdir(parents=True)
        (ext / "atcoder-practice.vsix").write_text("")
        (self.root / "bin").mkdir()
        for name, body in (("code", FAKE_CODE), ("npm", "#!/bin/bash\necho \"npm $*\"\n")):
            (self.root / "bin" / name).write_text(body)
            (self.root / "bin" / name).chmod(0o755)
        self.log = self.root / "log"

    def install(self, *args: str, profiles: str = "", **env: str) -> subprocess.CompletedProcess[str]:
        self.log.write_text("")
        return subprocess.run(
            [os.environ.get("TEST_BASH", "bash"), str(self.root / "scripts" / "install-extension.sh"), *args], capture_output=True, text=True,
            env={"PATH": f"{self.root / 'bin'}:{os.environ['PATH']}", "LOG": str(self.log), "PROFILES": profiles, **env})

    def calls(self) -> list[str]:
        """code に渡した --profile（無ければ空文字）"""
        return [line.partition("--profile ")[2] for line in self.log.read_text().splitlines()]

    def test_prefers_atcoder_profile(self) -> None:
        for args in ((), ("--install-only",)):
            r = self.install(*args, profiles="Work,Atcoder")
            self.assertEqual((r.returncode, self.calls()), (0, ["Atcoder"]), r.stderr)
            self.assertIn("プロファイル「Atcoder」", r.stdout)
        r = self.install("--install-only", profiles="AtCoder")
        self.assertIn("プロファイル「AtCoder」", r.stdout)

    def test_falls_back_to_default_without_the_profile(self) -> None:
        r = self.install("--install-only", profiles="Work")
        self.assertEqual((r.returncode, self.calls()), (0, ["Atcoder", "AtCoder", ""]), r.stderr)
        self.assertIn("既定のプロファイル", r.stdout)
        self.assertNotIn("not found", r.stdout + r.stderr)

    def test_explicit_profile_wins_and_never_falls_back(self) -> None:
        for args in (("--profile", "My Work"), ("--profile=My Work",)):
            r = self.install("--install-only", *args, profiles="Atcoder,My Work")
            self.assertEqual((r.returncode, self.calls()), (0, ["My Work"]), r.stderr)
            self.assertIn("プロファイル「My Work」", r.stdout)
        r = self.install("--install-only", "--profile", "Typo", profiles="Atcoder")
        self.assertEqual((r.returncode, self.calls()), (1, ["Typo"]))
        self.assertIn("「Typo」がありません", r.stderr)

    def test_other_failures_are_not_hidden(self) -> None:
        for profiles, calls in (("Atcoder", ["Atcoder"]), ("", ["Atcoder", "AtCoder", ""])):
            r = self.install("--install-only", profiles=profiles, BROKEN="1")
            self.assertEqual((r.returncode, self.calls()), (7, calls))
            self.assertIn("disk full", r.stdout + r.stderr)
            self.assertNotIn("インストールしました", r.stdout)

    def test_devcontainer_ignores_profile(self) -> None:
        r = self.install("--install-only", REMOTE="1")
        self.assertEqual((r.returncode, self.calls()), (0, ["Atcoder"]))
        self.assertIn("既定のプロファイル", r.stdout)

    def test_build_only_does_not_install(self) -> None:
        r = self.install("--build-only", profiles="Atcoder")
        self.assertEqual((r.returncode, self.calls()), (0, []), r.stderr)
        self.assertIn("npm run package", r.stdout)


if __name__ == "__main__":
    unittest.main()
