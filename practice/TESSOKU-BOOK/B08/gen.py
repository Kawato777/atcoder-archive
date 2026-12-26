#!/usr/bin/env python3
# ランダムテストの入力生成器: python3 gen.py [seed] [small] -> 入力を 1 つ標準出力に出す
# 「▶ ランダムテスト」（または scripts/stress）が seed を変えながら何度も呼ぶ
# 制約を満たさない入力は assert で捨てられる（例: assert len(set(C)) >= 2）。gen.py が失敗した seed は飛ばす
import random
import sys

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else None)
rnd = random.randint
SIZE_MAX = 8  # 個数（N, M, H, W, 文字列の長さなど）の上限。愚直解が間に合う程度に小さくする
SMALL = "small" in sys.argv[2:]  # 「🔍 小さいケース」（scripts/cases）用。手で答えを確かめられる大きさと形にする


def edge(lo, hi):
    """lo 以上 hi 以下。1/3 の確率で端（lo か hi）を返す"""
    return random.choice([lo, hi]) if random.random() < 1 / 3 else rnd(lo, hi)


def size(lo, hi):
    """個数用。制約 [lo, hi] のうち小さい側（lo から SIZE_MAX 個分）だけを使い、端を出やすくする"""
    limit = random.choice([3, 4, 4, 5, 6]) if SMALL else SIZE_MAX
    return edge(lo, max(lo, min(hi, lo + limit - 1)))


def near(lo, hi):
    """[lo, hi] のうち 0 に近い狭い範囲"""
    c = min(max(0, lo), hi)
    return rnd(max(lo, c - 1), min(hi, c + 2)) if SMALL else rnd(max(lo, c - 2), min(hi, c + 3))


def val(lo, hi):
    """値用。ふだんは 0 に近い狭い範囲（同じ値が並びやすい）、1/10 で制約の端（オーバーフロー確認用）"""
    if SMALL:
        return shaped(sys._getframe(1).f_lineno, lo, hi)
    if random.random() < 0.1:
        return random.choice([lo, hi])
    return near(lo, hi)


shapes = {}  # small 用。gen.py の行番号（= どの配列か）-> 並び方


def shaped(key, lo, hi):
    """small 用: 同じ配列の値を、全部同じ・交互・1 個だけ違う・昇順・降順・2 種類・ばらばら のどれかに並べる"""
    if key not in shapes:
        a = near(lo, hi)
        b = random.choice([x for x in range(max(lo, a - 2), min(hi, a + 2) + 1) if x != a] or [a])
        kind = random.choice(["same", "alternate", "one", "up", "down", "two", "any"])
        a, b = (min(a, b), max(a, b)) if kind == "up" else (max(a, b), min(a, b)) if kind == "down" else (a, b)
        shapes[key] = {"kind": kind, "a": a, "b": b, "at": rnd(0, 3), "count": 0, "last": a}
    s = shapes[key]
    i = s["count"]
    s["count"] += 1
    kind = s["kind"]
    if kind == "alternate":
        x = s["b"] if i % 2 else s["a"]
    elif kind == "one":
        x = s["b"] if i == s["at"] else s["a"]
    elif kind in ("up", "down") and i > 0:
        x = s["last"] + (rnd(0, 1) if kind == "up" else -rnd(0, 1))
    elif kind == "two":
        x = random.choice([s["a"], s["b"]])
    elif kind == "any" and i > 0:
        x = near(lo, hi)
    else:
        x = s["a"]
    s["last"] = min(max(x, lo), hi)
    return s["last"]


def arr(n, lo, hi):
    if SMALL:
        key = sys._getframe(1).f_lineno
        return [shaped(key, lo, hi) for _ in range(n)]
    return [val(lo, hi) for _ in range(n)]


def distinct(n, lo, hi):
    """相異なる n 個（範囲が足りなければ例外）"""
    return random.sample(range(lo, hi + 1), n)


def perm(n):
    """1..n の順列"""
    return random.sample(range(1, n + 1), n)


def string(n, chars="ab"):
    if SMALL:
        key = object()  # 文字列ごとに並び方を選ぶ
        return "".join(chars[shaped(key, 0, len(chars) - 1)] for _ in range(n))
    return "".join(random.choice(chars) for _ in range(n))


def grid(h, w, chars=".#"):
    return [string(w, chars) for _ in range(h)]


def tree(n):
    """頂点 1..n の木の辺（n-1 本）"""
    return [(random.randint(1, i - 1), i) for i in range(2, n + 1)]


def fix(now, ok, remake):
    """now が条件 ok を満たすまで remake で作り直す。100 回でだめならこの seed は捨てる"""
    for _ in range(100):
        if ok(*now):
            return now
        now = remake()
    raise AssertionError("条件を満たす値を作れない")


def uniq(a, lo, hi, ok=lambda x: True):
    """重複した値を、[lo, hi] のまだ使っていない近い値（条件 ok を満たすもの）に置き換える"""
    used, out = set(a), []
    for x in a:
        if x in out:
            near_x = (y for d in range(1, 3 * len(a) + 3) for y in (x + d, x - d))
            x = next((y for y in near_x if lo <= y <= hi and y not in used and ok(y)), None)
            assert x is not None, "相異なる値が足りない"
            used.add(x)
        out.append(x)
    return out


# ---- ここから問題ごと（scripts/gen-init が tessoku-book の B08 問題 の入力形式と制約から生成）----
# 次の条件は反映してある
#   - 1<=a_i<=c_i<=1500 の大小関係（要素どうし）
#   - 1<=b_i<=d_i<=1500 の大小関係（要素どうし）
N = size(1, 100000)
Q = size(1, 100000)
X = [val(1, 1500) for i in range(1, N + 1)]
Y = [val(1, 1500) for i in range(1, N + 1)]
a = [val(1, 1500) for i in range(1, Q + 1)]
b = [val(1, 1500) for i in range(1, Q + 1)]
c = [val(1, 1500) for i in range(1, Q + 1)]
d = [val(1, 1500) for i in range(1, Q + 1)]
for i in range(1, Q + 1):
    a[i - 1], c[i - 1] = fix((a[i - 1], c[i - 1]), lambda a, c: a <= c, lambda: (near(1, 1500), near(1, 1500)))
for i in range(1, Q + 1):
    b[i - 1], d[i - 1] = fix((b[i - 1], d[i - 1]), lambda b, d: b <= d, lambda: (near(1, 1500), near(1, 1500)))

print(N)
for i in range(N):
    print(X[i], Y[i])
print(Q)
for i in range(Q):
    print(a[i], b[i], c[i], d[i])
