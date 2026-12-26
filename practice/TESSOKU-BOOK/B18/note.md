---
status: 自力AC              # 本番AC / 自力AC / 解説AC / 未AC
tags: [DP, ナップサックDP, 経路復元] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(NS)           # 時間計算量 例: O(N log N)
space: O(NS)          # 空間計算量 例: O(N)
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
<!-- 2026-12-27 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しい解答だと判断する。`scripts/test` は 3 / 3 AC。

### 添削
WA・TLE・オーバーフローにつながる指摘はなし。`N ≤ 60`、`S ≤ 10000` なので DP は約 60 万回の遷移で済み、値も `int` に収まる。

復元も正しい。
- `dp[n][s]` が true なら、復元中の状態は常に true に保たれ、残りの和は 0 になる
- false なら、どの `i` でも `dp[i][s]` は false なので、`ans` は空のままになる

以下は可読性の改善。

**1. 解の有無は `dp` で直接判定する（74〜85行目）**

今の `ans.empty()` による判定が正しいことは、`S ≥ 1` と上の性質を考えないと分からない。復元の前に判定すると意図がはっきりする。

```diff
+    if (!dp[n][s]) {
+        cout << -1 << "\n";
+        return 0;
+    }
     pair<int, int> place = {n, s};
     vector<int> ans;
```

この場合、後ろの `if (ans.empty()) ... else` は不要になる。

**2. ループ条件と真偽値の比較（70、76〜77行目）**

```diff
-            if (j - A[i - 1] >= 0 && dp[i - 1][j - A[i - 1]] == true) dp[i][j] = true;
+            if (j >= A[i - 1] && dp[i - 1][j - A[i - 1]]) dp[i][j] = true;
```

```diff
-    while (true) {
-        if (place.first <= 0) break;
+    while (place.first > 0) {
```

`place` は「残りの枚数」と「残りの和」なので、`pair` より `int i`、`int rest` のように名前を分けるほうが読みやすい。

**3. 逆順の出力（88行目）**

先に反転すると、イテレータを直接扱わずに済む。行末の空白をなくして改行も出せる。

```cpp
ranges::reverse(ans);
rep(i, ans.size()) cout << ans[i] << (i + 1 < ssize(ans) ? ' ' : '\n');
```

### 解説
- **着眼点**: `N` と `S` が小さいので、「先頭から i 枚で和 j を作れるか」を全て表にできる
- **想定解**: 部分和 DP で到達可否を求め、`(N, S)` から逆にたどって使ったカードを特定する。時間・空間とも O(NS)
- **本人の解法との比較**: 同じ方針。`dp[i][s'] != dp[i-1][s']` のときだけカード `i` を使う復元は、「使わなくても作れるなら使わない」という選び方になっていて、追加の記録が要らない
- **別解**: 1次元配列に「和 j を最初に作れたときのカード番号」を記録すれば、追加の空間を O(S) にできる。更新は `j` の降順で行う。今回の制約では2次元で十分

### 過去ノートとの照合
**既習**と判断する。

- 経路復元
  - `practice/TESSOKU-BOOK/B17/note.md`（自力AC） https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_cp
  - `practice/TESSOKU-BOOK/A17/note.md`（解説AC） https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_q
- ナップサックDP
  - `practice/TESSOKU-BOOK/A18/note.md`（自力AC） https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_r
  - `practice/ABC/486/D/note.md`（自力AC）
  - `practice/DP/D/note.md`、`practice/DP/E/note.md`（自力AC）
