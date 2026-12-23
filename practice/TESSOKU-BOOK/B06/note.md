---
status:  自力AC             # 本番AC / 自力AC / 解説AC / 未AC
tags: [累積和, 実装]  # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N + Q)        # 時間計算量 例: O(N log N)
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
<!-- 2026-12-24 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しいと判断します。`scripts/test` はサンプル 1 / 1 が AC です。

### 添削
正当性・オーバーフロー・計算量に問題はありません。

- 添字: 1-indexed の区間 [L, R] に対して `atari[r] - atari[l - 1]` は正しく、L=1 や L=R でも成り立ちます
- 値の範囲: 累積和は最大 10^5 なので `int` で足ります
- 計算量: O(N + Q) で十分です

任意の簡潔化として、ハズレの数は「区間の長さ − アタリの数」で求まるので、`hazure` 配列は不要です。`A[i]` が 0 か 1 なので、そのまま足せば分岐もなくせます。

```diff
-    vector<int> atari(n + 1, 0), hazure(n + 1, 0);
-    rep(i, n) {
-        if (A[i] == 0) {
-            hazure[i + 1] = hazure[i] + 1;
-            atari[i + 1] = atari[i];
-        } else {
-            atari[i + 1] = atari[i] + 1;
-            hazure[i + 1] = hazure[i];
-        }
-    }
+    vector<int> atari(n + 1, 0);
+    rep(i, n) atari[i + 1] = atari[i] + A[i];
```

```diff
-        int a = atari[r] - atari[l - 1], h = hazure[r] - hazure[l - 1];
+        int a = atari[r] - atari[l - 1], h = (r - l + 1) - a;
```

### 解説
- **着眼点**: 区間内の個数を何度も聞かれるので、先頭からの個数を前計算しておけば引き算で答えられます
- **想定解**: アタリ数の累積和を O(N) で作り、各質問に O(1) で答えます。全体で O(N + Q) です。質問ごとに区間を数えると最悪 10^10 回になり、間に合いません
- **本人の解法との比較**: 想定解と同じ方針です。アタリとハズレを別々に持つか、片方だけ持つかの違いしかありません
- **別解**: アタリを +1、ハズレを −1 にして累積和を 1 本作ると、区間和の正・0・負がそのまま `win`・`draw`・`lose` に対応します

### 過去ノートとの照合
累積和は**既習**です。自力AC の記録が複数あるため、`review: false` で問題ありません。

- `practice/TESSOKU-BOOK/A06/note.md`（自力AC）: https://atcoder.jp/contests/tessoku-book/tasks/math_and_algorithm_ai
- `practice/ABC/457/C/note.md`（自力AC）: https://atcoder.jp/contests/abc457/tasks/abc457_c
- `practice/ABC/469/C/note.md`（自力AC）: https://atcoder.jp/contests/abc469/tasks/abc469_c
- `practice/TYPICAL90/004/note.md`（自力AC）: https://atcoder.jp/contests/typical90/tasks/typical90_d
