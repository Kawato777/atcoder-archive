---
status:   自力AC            # 本番AC / 自力AC / 解説AC / 未AC
tags: [DP, ナップサックDP] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(NW)           # 時間計算量 例: O(N log N)
space: O(NW)          # 空間計算量 例: O(N)
review: true          # 復習対象なら true
---

## 着眼点
<!-- どの条件・制約から何に気づけば解法に辿り着けるか -->

## 解法
<!-- 手順と、なぜそれで正しいか -->

## ハマった点・学び
<!-- 次に同じ型が出たとき何を思い出せばよいか。WA/TLE の原因 -->

<!-- Claude の添削・解説を貼るときはこの下に「## Claude による添削・解説（AI生成）」の節を足す -->

## Claude による添削・解説（AI生成）
<!-- 2026-12-03 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しい。サンプル3件が一致し、N≤10 のランダム2000ケースも bit 全探索と一致した。最大ケース（N=100, W=10^5）は約0.06秒。

### 添削
WA・オーバーフロー・TLE になる点は指摘なし。価値の合計は最大 10^11 で、`ll` が必要かつ十分。

1. `values(n + 1)` は `values(n)` にする。存在しない組まで読んで入力が失敗している（今回の結果には影響しない）。
2. 任意: 1次元にすると空間が O(W) になる。`j` の降順は同じ品物の二重使用を防ぐため。

```diff
-    vector<pair<int, ll>> values(n + 1);
+    vector<pair<int, ll>> values(n);
     cin >> values;

-    vector<vector<ll>> dp(n + 1, vector<ll>(w + 1, 0));
-    rep(i, n) {
-        auto [weight, value] = values[i];
-        rep(j, w + 1) {
-            if (j >= weight)
-                dp[i + 1][j] = max(dp[i][j - weight] + value, dp[i][j]);
-            else
-                dp[i + 1][j] = dp[i][j];
-        }
-    }
-    cout << dp[n][w] << "\n";
+    vector<ll> dp(w + 1, 0);
+    for (auto [weight, value] : values)
+        for (int j = w; j >= weight; --j) chmax(dp[j], dp[j - weight] + value);
+    cout << dp[w] << "\n";
```

### 解説
- **着眼点**: N≤100 で全探索はできないが、W≤10^5 なので重さを添字にできる。
- **想定解**: 「先頭 i 個、重さの合計 j 以下での最大価値」を持つ DP。各品物を選ぶ／選ばないの大きい方を取る。O(NW)。
- **本人の解法との比較**: 同じ方針。0初期化により「j 以下」の定義になり、答えは `dp[n][w]`。
- **別解**: 1次元の降順更新（添削の2）。

### 学んだこと
- [参考記事（drken, Qiita）](https://qiita.com/drken/items/a5e6fe22863b7992efdb)（ページの要約を取得して確認）
  - 直前の状態から漸化式で次を作り、情報が足りなければ添字を増やすのが DP 設計の基本。本解では `main` の `dp[i][j]` で、品物の番号に重さの次元を足している。
  - ナップサック問題の遷移（入るなら選ぶ／選ばないの max、入らないならそのまま）は、`rep(j, w + 1)` 内の `if` / `else` に対応する。
  - 部分和、個数の最小化、LCS、編集距離、区間分割などへの応用は、このコードには出てこない。

### 過去ノートとの照合
- `DP`: `practice/DP/A/note.md`、`practice/DP/B/note.md`、`practice/DP/C/note.md` が自力AC、`practice/ABS/ABC049C/note.md` が解説AC。基本の DP は既習。
- `ナップサックDP`: `practice/ABC/486/D/note.md`（自力AC）の1件。記録は少ないので、定着のため `review: true` を勧める。
