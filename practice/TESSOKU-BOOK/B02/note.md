---
status: 自力AC              # 本番AC / 自力AC / 解説AC / 未AC
tags: [全探索, 整数論, 実装] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(B - A)        # 時間計算量 例: O(N log N)
space: O(1)           # 空間計算量 例: O(N)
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
正しい解答。`scripts/test` はサンプル 2 / 2 AC。

### 添削
正当性・オーバーフロー・計算量はいずれも指摘なし。

- `1 ≤ A ≤ B ≤ 100` なので、`100 % i` でゼロ除算は起きない
- 半開区間の `rep(i, a, b + 1)` で B も含めて調べられている
- ループは最大 100 回

任意の改善として、STL を使うと「条件を満たすものが1つでもあるか」という意図がそのまま書ける。見つかった時点で打ち切りもされる（この制約では速度差は無視できる）。

```diff
-    bool ans = false;
-
-    rep(i, a, b + 1) {
-        if (100 % i == 0) ans = true;
-    }
+    const bool ans = ranges::any_of(views::iota(a, b + 1), [](int i) { return 100 % i == 0; });
```

### 解説
- **着眼点**: 範囲が最大でも 1〜100 なので、すべて試せる。`i` が 100 の約数かどうかは `100 % i == 0` で判定できる
- **想定解**: A から B まで順に調べる全探索。時間 O(B - A)、追加メモリ O(1)
- **本人の解法との比較**: 同じ方針で、この解き方で十分
- **別解**: 100 の約数 1, 2, 4, 5, 10, 20, 25, 50, 100 を列挙し、どれかが [A, B] に入るかを調べる。範囲がずっと広い場合でも、調べる回数が約数の個数で済む

### 過去ノートとの照合
全探索と約数（割り切れるか）の判定は、どちらも自力AC のノートがあるため **既習**。`review: false` でよい。

- 全探索: `practice/TESSOKU-BOOK/A02/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_b ）
- 全探索と整数論: `practice/ABS/ABC085C/note.md`（https://atcoder.jp/contests/abs/tasks/abc085_c ）
- 整数の割り切りの判定: `practice/ABS/ABC081A/note.md`（https://atcoder.jp/contests/abs/tasks/abc081_a ）
