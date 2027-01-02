"""scripts/gen-init と scripts/stress のテスト（通信しない）。

    python3 -m unittest discover -s scripts/tests

問題ページの代わりに、AtCoder と同じ形の HTML を組み立てて渡す。
"""

from __future__ import annotations

import contextlib
import importlib.machinery
import importlib.util
import io
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parents[2]


def load(name: str):
    loader = importlib.machinery.SourceFileLoader(name.replace("-", "_"), str(REPO_ROOT / "scripts" / name))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    sys.modules[loader.name] = module
    loader.exec_module(module)
    return module


gi = load("gen-init")


def page(input_pre: str, constraints: list[str]) -> str:
    """問題ページの日本語部分と同じ形の HTML"""
    lis = "".join(f"<li>{c}</li>" for c in constraints)
    return (f'<span class="lang-ja"><h3>制約</h3><ul>{lis}</ul><h3>入力</h3>'
            f"<p>入力は以下の形式で標準入力から与えられる。</p><pre>{input_pre}</pre><h3>出力</h3></span>")


def body(html: str) -> str:
    gi.fetch = lambda _url: html
    return gi.generate_body("https://atcoder.jp/contests/abc999/tasks/abc999_c")


def run_gen(code: str, seeds: range = range(100)) -> list[str]:
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "gen.py"
        path.write_text(gi.GEN_HEADER + code)
        outs = []
        for seed in seeds:
            r = subprocess.run([sys.executable, str(path), str(seed)], capture_output=True, text=True, check=True)
            outs.append(r.stdout)
        return outs


class GenInitTest(unittest.TestCase):
    def test_array_with_bounds(self) -> None:
        b = body(page("<var>N</var>\n<var>A_1</var> <var>A_2</var> <var>\\ldots</var> <var>A_N</var>\n",
                      ["<var>2 \\leq N \\leq 3 \\times 10^5</var>", "<var>1 \\leq A_i \\leq N</var>"]))
        self.assertIn("N = size(2, 3*10**5)", b)
        self.assertIn("A = [val(1, N) for i in range(1, N + 1)]", b)
        for out in run_gen(b):
            n, *rest = out.split("\n")
            a = list(map(int, rest[0].split()))
            self.assertTrue(2 <= int(n) <= 9)
            self.assertEqual(len(a), int(n))
            self.assertTrue(all(1 <= x <= int(n) for x in a))

    def test_rows_and_strict_chain(self) -> None:
        b = body(page("<var>N</var> <var>K</var>\n<var>u_1</var> <var>v_1</var>\n<var>\\vdots</var>\n<var>u_K</var> <var>v_K</var>\n",
                      ["<var>1\\le K\\lt N\\le2\\times10 ^ 5</var>", "<var>1 \\leq u_i \\lt v_i \\leq N</var>"]))
        self.assertIn("K = size(1, N-1)", b)
        self.assertIn("大小関係", b)  # u_i < v_i は TODO に残る
        for out in run_gen(b):
            lines = out.strip().split("\n")
            n, k = map(int, lines[0].split())
            self.assertTrue(1 <= k < n)
            self.assertEqual(len(lines) - 1, k)

    def test_grid_and_string(self) -> None:
        b = body(page("<var>H</var> <var>W</var>\n<var>S_{1,1}S_{1,2}\\dots S_{1,W}</var>\n<var>\\vdots</var>\n"
                      "<var>S_{H,1}S_{H,2}\\dots S_{H,W}</var>\n<var>T</var>\n",
                      ["<var>1 \\leq H,W \\leq 10^3</var>", "<var>S_{i,j}</var> は <code>#</code> か <code>.</code>",
                       "<var>T</var> は英小文字からなる長さ <var>1</var> 以上 <var>10</var> 以下の文字列"]))
        self.assertIn("S = grid(H, W, '#.')", b)
        self.assertIn("T = string(size(1, 10), 'abc')", b)
        for out in run_gen(b):
            lines = out.strip().split("\n")
            h, w = map(int, lines[0].split())
            self.assertEqual(len(lines), h + 2)
            self.assertTrue(all(len(row) == w and set(row) <= set("#.") for row in lines[1 : h + 1]))

    def test_unknown_lines_become_todo(self) -> None:
        b = body(page("<var>Q</var>\n<var>\\mathrm{query}_1</var>\n<var>\\vdots</var>\n<var>\\mathrm{query}_Q</var>\n",
                      ["<var>1 \\leq Q \\leq 10^5</var>", "各クエリは以下のいずれかの形式"]))
        self.assertIn("# TODO", b)
        self.assertIn("for _ in range(Q):", b)

    def test_text_notes_are_kept(self) -> None:
        b = body(page("<var>N</var>\n<var>A_1</var> <var>\\ldots</var> <var>A_N</var>\n",
                      ["<var>1 \\leq N \\leq 10</var>", "<var>A_i \\neq A_j</var> (<var>i \\neq j</var>)",
                       "<var>1 \\leq A_i \\leq 10^9</var>", "入力は全て整数"]))
        self.assertIn("#   - A_i \\neq A_j", b)
        self.assertNotIn("入力は全て整数", b)


    def test_fixed_rows_grid(self) -> None:
        """\\vdots を使わず、2 行とも書いてある盤面（ABC490 C の形）"""
        b = body(page("<var>W</var>\n<var>S_{1,1}S_{1,2}\\ldots S_{1,W}</var>\n<var>S_{2,1}S_{2,2}\\ldots S_{2,W}</var>\n",
                      ["<var>1 \\leq W \\leq 2 \\times 10^5</var>", "<var>W</var> は整数",
                       "<var>S_{i,j}</var> は <code>.</code> または <code>#</code> <var>(1 \\leq i \\leq 2, 1 \\leq j \\leq W)</var>"]))
        self.assertNotIn("TODO", b)
        self.assertIn("W = size(1, 2*10**5)", b)
        self.assertIn("S = grid(2, W, '.#')", b)

    def test_conditions_are_satisfied(self) -> None:
        b = body(page("<var>N</var> <var>M</var>\n<var>A_1</var> <var>\\ldots</var> <var>A_N</var>\n<var>P_1</var> <var>\\ldots</var> <var>P_N</var>\n"
                      "<var>U_1</var> <var>V_1</var>\n<var>\\vdots</var>\n<var>U_M</var> <var>V_M</var>\n",
                      ["<var>2 \\leq N \\leq 10^5</var>", "<var>1 \\leq M \\leq 10^5</var>", "<var>-10^9 \\leq A_i \\leq 10^9</var>",
                       "<var>A_i \\neq 0</var>", "<var>A_i</var> は相異なる", "<var>(P_1,\\dots,P_N)</var> は <var>(1,\\dots,N)</var> の順列",
                       "<var>1 \\leq U_i, V_i \\leq N</var> <var>(1 \\leq i \\leq M)</var>", "<var>U_i \\neq V_i</var>"]))
        self.assertNotIn("TODO", b)
        for out in run_gen(b, range(30)):
            rows = [list(map(int, x.split())) for x in out.strip().split("\n")]
            n, m = rows[0]
            self.assertTrue(len(set(rows[1])) == n and 0 not in rows[1])
            self.assertEqual(sorted(rows[2]), list(range(1, n + 1)))
            self.assertEqual(len(rows), m + 3)
            self.assertTrue(all(u != v and 1 <= min(u, v) and max(u, v) <= n for u, v in rows[3:]))

    def test_lengths_of_several_strings(self) -> None:
        b = body(page("<var>S</var>\n<var>T</var>\n", ["<var>S, T</var> は英小文字からなる文字列", "<var>S, T</var> の長さは <var>1</var> 以上 <var>10</var> 以下"]))
        self.assertNotIn("TODO", b)
        self.assertEqual(b.count("string(size(1, 10), 'abc')"), 2)

    def test_digits_below_base_and_hint(self) -> None:
        """ABC491 C の形: 使う数字が B で決まる。「0 以外を含む」は直し方を付けて TODO に残す"""
        b = body(page("<var>S</var>\n<var>B</var>\n",
                      ["<var>S</var> の長さは <var>2</var> 以上 <var>8</var> 以下", "<var>2 \\leq B \\leq 9</var>",
                       "<var>S</var> は <var>0</var> 以上 <var>B - 1</var> 以下の数字のみからなる文字列",
                       "<var>S</var> は <var>0</var> 以外の数字を少なくとも <var>1</var> つ含む", "<var>B</var> は整数"]))
        fix = "assert set(S) != {'0'}"
        self.assertEqual(b.count("#   - "), 1)
        self.assertIn(f"#     直し方: {fix}\n", b)
        for out in run_gen(b, range(60)):
            s, base = out.split()
            self.assertTrue(2 <= len(s) <= 8 and all(int(c) < int(base) for c in s))
        compile(fix, "fix", "exec")

    def test_distinct_across_columns(self) -> None:
        """ABC491 E の形: L_1, R_1, ..., L_N, R_N がすべて異なる（1..2N をちょうど使い切る）"""
        distinct = "<var>L_1,R_1,L_2,R_2,\\dots,L_N,R_N</var> は全て異なる"
        rows = "<var>N</var>\n<var>L_1</var> <var>R_1</var>\n<var>\\vdots</var>\n<var>L_N</var> <var>R_N</var>\n"
        for bound, ordered in (("1\\le L_i&lt; R_i\\le 2N", True), ("1\\le L_i, R_i\\le 2N", False)):
            b = body(page(rows, ["<var>1\\le N\\le 2\\times 10^5</var>", f"<var>{bound}</var>", distinct]))
            self.assertNotIn("TODO", b)
            for out in run_gen(b, range(40)):
                n, *v = map(int, out.split())
                self.assertEqual(sorted(v), list(range(1, 2 * n + 1)))
                self.assertTrue(not ordered or all(x < y for x, y in zip(v[::2], v[1::2])))

    def test_distinct_across_lines_gets_working_hint(self) -> None:
        b = body(page("<var>N</var>\n<var>A_1</var> <var>\\dots</var> <var>A_N</var>\n<var>B_1</var> <var>\\dots</var> <var>B_N</var>\n",
                      ["<var>1 \\leq N \\leq 100</var>", "<var>1 \\leq A_i, B_i \\leq 10^9</var>", "<var>A_1,\\dots,A_N,B_1,\\dots,B_N</var> は相異なる"]))
        fix = re.search(r"直し方: (pool = .*)", b)
        self.assertIsNotNone(fix, b)
        for out in run_gen(b.replace("\nprint(", f"\n{fix[1]}\nprint(", 1), range(40)):
            v = out.split()[1:]
            self.assertEqual(len(set(v)), len(v))

    def test_partly_read_constraints_are_reported(self) -> None:
        b = body(page("<var>N</var> <var>M</var>\n", ["<var>1 \\leq N, M \\leq 10</var>", "<var>N</var> は <var>M</var> の倍数である整数",
                                                    "<var>N, M</var> は整数"]))
        self.assertIn("#   - N は M の倍数である整数", b)
        self.assertNotIn("N, M は整数", b)

    def test_queries_with_kinds(self) -> None:
        html = page("<var>N</var> <var>Q</var>\n<var>\\mathrm{query}_1</var>\n<var>\\vdots</var>\n<var>\\mathrm{query}_Q</var>\n",
                    ["<var>1 \\leq N, Q \\leq 10^5</var>", "種類 <var>1</var> のクエリにおいて、<var>1 \\leq l \\leq r \\leq N</var>"])
        html = html.replace("<h3>出力</h3>", "<p>次の形式</p><pre><var>1</var> <var>l</var> <var>r</var>\n</pre><pre><var>2</var>\n</pre><h3>出力</h3>")
        b = body(html)
        self.assertNotIn("TODO", b)
        for out in run_gen(b, range(30)):
            rows = [list(map(int, x.split())) for x in out.strip().split("\n")]
            n, q = rows[0]
            self.assertEqual(len(rows) - 1, q)
            self.assertTrue(all(r == [2] or (r[0] == 1 and 1 <= r[1] <= r[2] <= n) for r in rows[1:]))


SECRETS = ("kawa_secret_name", "csrf+secret/token=")


def print_page(contest: str = "abc999") -> str:
    """tasks_print と同じ形（B と C が 1 ページに入っている）。ログイン中のソースにある値も入れておく"""
    b = page("<var>N</var>\n", ["<var>1 \\leq N \\leq 100</var>"])
    c = page("<var>S</var>\n", ["<var>S</var> は <code>o</code> と <code>x</code> からなる長さ <var>1</var> 以上 <var>9</var> 以下の文字列"])
    head = (f'<!DOCTYPE html><html><script>var contestScreenName = "{contest}";var userScreenName = "{SECRETS[0]}";'
            f'var csrfToken = "{SECRETS[1]}"</script>')
    return (head + f'<span class="h2">B - Beta</span>{b}<span class="h2">C - Gamma &amp; Co</span>{c}</html>').replace("\n", "\r\n")


def rendered(page: str, contest: str = "abc999") -> str:
    """ブラウザが描画した後の <body>（数式が KaTeX になり、lang-ja に style が付き、<head> が無い）"""
    def katex(m: re.Match[str]) -> str:
        return ('<var><span><span class="katex"><span class="katex-mathml"><math xmlns="http://www.w3.org/1998/Math/MathML"><semantics>'
                f'<mrow><mi>{m[1]}</mi></mrow><annotation encoding="application/x-tex">{m[1]}</annotation></semantics></math></span>'
                f'<span class="katex-html" aria-hidden="true"><span class="base">{m[1]}</span></span></span></span></var>')
    inner = re.sub(r"<var>(.*?)</var>", katex, page[page.index('<span class="h2">'):])
    inner = inner.replace('<span class="lang-ja">', '<span class="lang-ja" style="display: inline;">')
    return f'<body><a href="/contests/{contest}/tasks_print?lang=ja">日本語</a>{inner}</body>'


class FromHtmlTest(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(dir=REPO_ROOT / "contest")
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        for label in "BC":
            (self.dir / f"{label}.cpp").write_text("int main(){}\n")

    def run_html(self, html: str, src: str = "C.cpp") -> subprocess.CompletedProcess[str]:
        return subprocess.run([sys.executable, str(REPO_ROOT / "scripts" / "gen-init"), "--html", "-", str(self.dir / src)],
                              input=html, capture_output=True, text=True)

    def test_makes_every_problem_and_keeps_no_login_info(self) -> None:
        r = self.run_html(print_page())
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(sorted(p.name for p in self.dir.iterdir()), ["B.cpp", "B.gen.py", "C.cpp", "C.gen.py"])
        self.assertIn("N = val(1, 100)", (self.dir / "B.gen.py").read_text())
        self.assertIn("S = string(size(1, 9), 'ox')", (self.dir / "C.gen.py").read_text())
        written = "".join(p.read_text() for p in self.dir.iterdir()) + r.stdout + r.stderr
        for secret in SECRETS:
            self.assertNotIn(secret, written)
        self.assertNotIn("<html", written)

    def test_rendered_html_gives_same_result_as_source(self) -> None:
        self.assertEqual(self.run_html(print_page()).returncode, 0)
        gens = [self.dir / f"{label}.gen.py" for label in "BC"]
        expected = [g.read_text() for g in gens]
        for g in gens:
            g.unlink()
        r = self.run_html(rendered(print_page()))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual([g.read_text() for g in gens], expected)

    def test_rendered_html_of_other_contest_is_rejected(self) -> None:
        (self.dir / "C.cpp").write_text("// https://atcoder.jp/contests/abc998/tasks/abc998_c\nint main(){}\n")
        r = self.run_html(rendered(print_page()))
        self.assertEqual(r.returncode, 1)
        self.assertIn("abc998", r.stderr)

    def test_does_not_overwrite(self) -> None:
        (self.dir / "C.gen.py").write_text("print(1)\n")
        r = self.run_html(print_page())
        self.assertIn("C.gen.py は既にある", r.stdout)
        self.assertEqual((self.dir / "C.gen.py").read_text(), "print(1)\n")

    def test_remakes_only_untouched_example(self) -> None:
        example = gi.GEN_HEADER + gi.FALLBACK_BODY
        gen = self.dir / "C.gen.py"
        gen.write_text(example)
        self.run_html(print_page())
        self.assertIn("'ox'", gen.read_text())
        # 1 文字でも直していたら残す（共通部分の SIZE_MAX だけを変えた場合も）
        for edited in (example + "\n", example.replace("SIZE_MAX = 8", "SIZE_MAX = 5")):
            gen.write_text(edited)
            self.assertIn("C.gen.py は既にある", self.run_html(print_page()).stdout)
            self.assertEqual(gen.read_text(), edited)

    def test_all_fetches_once_and_writes_nothing_on_failure(self) -> None:
        src = self.dir / "C.cpp"
        src.write_text("// https://atcoder.jp/contests/abc999/tasks/abc999_c\nint main(){}\n")
        login = "<html><title>Login</title></html>"  # ログインページに飛ばされた場合
        for result in (gi.urllib.error.HTTPError("u", 404, "Not Found", None, None), TimeoutError("timed out"), login):
            with mock.patch.object(gi, "fetch", side_effect=[result]) as fetch, contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(gi.main(["--all", str(src)]), gi.FETCH_FAILED)
            fetch.assert_called_once_with("https://atcoder.jp/contests/abc999/tasks_print", timeout=10)
            self.assertIn("取れませんでした", err.getvalue())
            self.assertEqual(sorted(p.name for p in self.dir.iterdir()), ["B.cpp", "C.cpp"])
        with mock.patch.object(gi, "fetch", return_value=print_page()), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(gi.main(["--all", str(src)]), 0)
        self.assertTrue((self.dir / "B.gen.py").exists() and (self.dir / "C.gen.py").exists())

    def test_rejects_other_text_and_other_contest(self) -> None:
        r = self.run_html("C - Gamma\n問題文 …")
        self.assertEqual(r.returncode, 1)
        self.assertIn("ソース", r.stderr)
        (self.dir / "C.cpp").write_text("// https://atcoder.jp/contests/abc998/tasks/abc998_c\nint main(){}\n")
        r = self.run_html(print_page())
        self.assertEqual(r.returncode, 1)
        self.assertIn("abc998", r.stderr)
        self.assertFalse((self.dir / "C.gen.py").exists())


class StressTest(unittest.TestCase):
    def test_finds_wrong_answer_and_saves_case(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPO_ROOT / "practice") as d:
            problem = Path(d)
            (problem / "gen.py").write_text("import random, sys\nrandom.seed(int(sys.argv[1]))\n"
                                            "n = random.randint(1, 5)\nprint(n)\nprint(*[random.randint(-3, 3) for _ in range(n)])\n")
            solve = "#include <bits/stdc++.h>\nint main(){{int n;std::cin>>n;long long s=0;for(int i=0;i<n;i++){{long long a;std::cin>>a;s+={};}}std::cout<<s<<'\\n';}}\n"
            (problem / "brute.cpp").write_text(solve.format("a"))
            (problem / "main.cpp").write_text(solve.format("std::max(a, 0LL)"))  # 負の数で間違える
            r = subprocess.run([str(REPO_ROOT / "scripts" / "stress"), "--seconds", "20", str(problem / "main.cpp")],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("WA", r.stdout)
            self.assertTrue((problem / "test" / "hack-000.in").exists())

    def test_no_brute_needs_only_gen_and_finds_runtime_error(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPO_ROOT / "practice") as d:
            problem = Path(d)
            (problem / "gen.py").write_text("import random, sys\nrandom.seed(int(sys.argv[1]))\nprint(random.randint(1, 5))\n")
            stress = [str(REPO_ROOT / "scripts" / "stress"), "--seconds", "20", "--max", "50", "--no-brute", str(problem / "main.cpp")]
            # 答えが間違っていても（WA は見ないので）通る。brute.cpp が無くてもエラーにならない
            (problem / "main.cpp").write_text("#include <bits/stdc++.h>\nint main(){int n;std::cin>>n;std::cout<<n+1<<'\\n';}\n")
            ok = subprocess.run(stress, capture_output=True, text=True)
            self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
            self.assertIn("WA は調べていません", ok.stdout)
            # n == 3 のときだけ範囲外アクセス（_GLIBCXX_DEBUG で RE になる）
            (problem / "main.cpp").write_text(
                "#include <bits/stdc++.h>\nint main(){int n;std::cin>>n;std::vector<int> v(1);std::cout<<(n==3?v.at(5):v[0])<<'\\n';}\n")
            ng = subprocess.run(stress, capture_output=True, text=True)
            self.assertEqual(ng.returncode, 1, ng.stdout + ng.stderr)
            self.assertIn("RE", ng.stdout)
            self.assertNotIn("愚直解の出力", ng.stdout)
            self.assertTrue((problem / "test" / "hack-000.in").exists())
            self.assertFalse((problem / "test" / "hack-000.out").exists())

    def test_without_flag_brute_is_still_required(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPO_ROOT / "practice") as d:
            problem = Path(d)
            (problem / "gen.py").write_text("print(1)\n")
            (problem / "main.cpp").write_text("int main(){}\n")
            r = subprocess.run([str(REPO_ROOT / "scripts" / "stress"), str(problem / "main.cpp")], capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("brute.cpp", r.stderr)


if __name__ == "__main__":
    unittest.main()
