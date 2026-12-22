---
status: 自力AC              # 本番AC / 自力AC / 解説AC / 未AC
tags: [全探索, 実装]  # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N^2)          # 時間計算量 例: O(N log N)
space: O(N)           # 空間計算量 例: O(N)
review: false         # 復習対象なら true
---

## 着眼点
<!-- どの条件・制約から何に気づけば解法に辿り着けるか -->

## 解法
<!-- 手順と、なぜそれで正しいか -->

## ハマった点・学び
<!-- 次に同じ型が出たとき何を思い出せばよいか。WA/TLE の原因 -->

<!-- Claude の添削・解説を貼るときはこの下に「## Claude による添削・解説（AI生成）」の節を足す -->

## Claude による添削・解説（AI生成）
<!-- 2026-12-23 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しい解答。`scripts/test` は 2 / 2 AC。

### 添削
正当性・オーバーフロー・計算量はいずれも指摘なし。

- N ≤ 100 なので、組の数は最大 10^4 で十分に速い。
- 値は 100 以下なので、`p + q` は `int` で足りる。
- N = 1 や同じ値が並ぶ入力も、そのまま正しく判定できる。

以下は好みの範囲の改善で、直さなくてもよい。67〜71行目の「条件を満たす組があるか」は `ranges` でも書ける（GCC 15 / C++23。この書き換えはコンパイル未確認）。見つかった時点で打ち切られ、フラグの書き換えも不要になる。

```diff
-    bool ans = false;
-
-    for (auto&& p : P) {
-        for (auto&& q : Q) {
-            if (p + q == k) ans = true;
-        }
-    }
+    bool ans = ranges::any_of(P, [&](int p) { return ranges::contains(Q, k - p); });
```

### 解説
- **着眼点**: N が小さいので、赤と青の選び方をすべて試せる。
- **想定解**: 二重ループで全ての組の和を調べ、K になる組があるかを判定する。O(N^2)。
- **本人の解法との比較**: 想定解と同じ。
- **別解**:
  - `p + q == k` は `q == k - p` と変形できる。Q を `set` に入れるかソートして `k - p` を探せば O(N log N)。
  - 値の範囲が小さいので、Q に現れる値を `bool` 配列に記録すれば O(N + V)（V は値の上限）。`k - p` が配列の範囲内かの確認が必要。
  - 今の制約ではどちらも不要だが、N が 10^5 程度になると二重ループは間に合わないので、この言い換えは覚えておくとよい。

### 過去ノートとの照合
**既習**。全探索は過去に自力AC が何度もあるので、`review: false` でよい。

- 線形の全探索: `practice/TESSOKU-BOOK/A02/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_b）
- 複数の選び方を総当たりする全探索: `practice/ABS/ABC087B/note.md`（https://atcoder.jp/contests/abs/tasks/abc087_b）
- 同じく総当たり: `practice/ABS/ABC085C/note.md`（https://atcoder.jp/contests/abs/tasks/abc085_c）
