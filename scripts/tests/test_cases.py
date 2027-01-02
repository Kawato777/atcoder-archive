"""scripts/cases のテスト（通信しない）。

    python3 -m unittest discover -s scripts/tests
"""

from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from test_gen_init import REPO_ROOT, gi, load, page

cases = load("cases")

SUM = "#include <bits/stdc++.h>\nint main(){int n;std::cin>>n;long long s=0,a;while(n--){std::cin>>a;s+=a;}std::cout<<s<<'\\n';}\n"
ARRAY = page("<var>N</var>\n<var>A_1</var> <var>\\ldots</var> <var>A_N</var>\n",
             ["<var>1 \\leq N \\leq 10^5</var>", "<var>1 \\leq A_i \\leq 10^9</var>"])


class CasesTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(dir=REPO_ROOT / "contest")
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.src = self.dir / "C.cpp"
        self.src.write_text(SUM)
        (self.dir / "C.gen.py").write_text(gi.GEN_HEADER + gi.body_from_html(ARRAY, "test"))

    def run_cases(self, *args: str) -> dict:
        r = subprocess.run([str(REPO_ROOT / "scripts" / "cases"), "--json", *args, str(self.src)], capture_output=True, text=True)
        self.assertTrue(r.stdout, r.stderr)
        return json.loads(r.stdout)

    def test_small_valid_varied_and_recorded(self) -> None:
        first = self.run_cases()
        self.assertEqual((first["type"], len(first["cases"])), ("cases", 20))
        shapes = set()
        for c in first["cases"]:
            head, row = c["input"].strip().split("\n")
            a = list(map(int, row.split()))
            self.assertTrue(len(a) == int(head) <= 6 and min(a) >= 1)
            self.assertEqual(c["actual"].strip(), str(sum(a)))
            self.assertEqual(c["verdict"], "RUN")  # 正解かどうかは判定しない
            shapes.add(cases.shape(row.split()))
        self.assertEqual(first["cases"][0]["input"].split()[0], "1")  # いちばん小さい入力は必ず入る
        self.assertTrue({"single", "same", "alternate", "up", "down"} <= shapes, shapes)

        # 同じ組は毎回同じ入力。別の組は重ならない。記録は末尾に足される
        history = self.dir / "C.cases.md"
        before = history.read_text()
        again, second = self.run_cases(), self.run_cases("--batch", "2")
        inputs = [[c["input"] for c in x["cases"]] for x in (first, again, second)]
        self.assertEqual(inputs[0], inputs[1])
        self.assertFalse(set(inputs[0]) & set(inputs[2]))
        after = history.read_text()
        self.assertTrue(after.startswith(before))
        self.assertEqual(after.count("\n## "), 3)
        self.assertEqual(after.count("\n### "), sum(map(len, inputs)))
        self.assertIn(inputs[2][-1].strip(), after)

    def test_runtime_error_and_infinite_loop(self) -> None:
        self.src.write_text("#include <bits/stdc++.h>\nint main(){int n;std::cin>>n;if(n>=2)for(;;);return n;}\n")
        r = self.run_cases()
        self.assertTrue(r["stopped"])
        self.assertEqual({c["verdict"] for c in r["cases"]}, {"RE", "TLE"})
        self.assertEqual([c["verdict"] for c in r["cases"]].count("TLE"), cases.MAX_TIMEOUTS)
        # 途中で止まった組は、直した後にもう一度選び直す
        self.src.write_text(SUM)
        self.assertEqual(len(self.run_cases()["cases"]), 20)

    def test_outputs_are_balanced(self) -> None:
        """ほとんどの入力で同じ答えになる問題でも、別の答えの入力を混ぜる"""
        self.src.write_text("#include <bits/stdc++.h>\nint main(){int n,a,s=0;std::cin>>n;while(std::cin>>a)s+=a;std::cout<<(s%7==0?\"Yes\":\"No\");}\n")
        outs = [c["actual"] for c in self.run_cases()["cases"]]
        self.assertGreaterEqual(outs.count("Yes"), 5, outs)

    def test_same_inputs_after_fixing_code_until_gen_changes(self) -> None:
        first = [c["input"] for c in self.run_cases()["cases"]]
        self.src.write_text(SUM.replace("s+=a", "s+=a*2"))
        self.assertEqual([c["input"] for c in self.run_cases()["cases"]], first)
        gen = self.dir / "C.gen.py"
        gen.write_text(gen.read_text().replace("10**9", "2"))
        self.assertTrue(all(max(map(int, c["input"].split("\n")[1].split())) <= 2 for c in self.run_cases()["cases"]))

    def test_refuses_unfinished_gen(self) -> None:
        gen = self.dir / "C.gen.py"
        gen.write_text(gi.GEN_HEADER + gi.FALLBACK_BODY)
        self.assertIn("例のまま", self.run_cases()["message"])
        gen.write_text(gi.GEN_HEADER + "print(1)\n# TODO: X を出力する\n")
        self.assertIn("手で書く行", self.run_cases()["message"])
        gen.unlink()
        self.assertIn("全問題の入力を用意", self.run_cases()["message"])
        self.assertFalse((self.dir / "C.cases.md").exists())

    def test_reports_constraints_left_out(self) -> None:
        html = ARRAY.replace("</ul>", "<li>答えがちょうど <var>1</var> つに決まる</li></ul>")
        (self.dir / "C.gen.py").write_text(gi.GEN_HEADER + gi.body_from_html(html, "test"))
        self.assertEqual(self.run_cases()["notes"],
                         ["答えがちょうど 1 つに決まる（直し方: 自分で書く（決まった型に当てはまらない））"])

    def test_old_gen_without_fixes_still_reports(self) -> None:
        text = gi.GEN_HEADER + "# TODO: 次は自動では反映していない\n#   - 条件1\n#   - 条件2\nprint(1)\n"
        (self.dir / "C.gen.py").write_text(text)
        self.assertEqual(cases.check_gen(self.dir / "C.gen.py"), ["条件1", "条件2"])


if __name__ == "__main__":
    unittest.main()
