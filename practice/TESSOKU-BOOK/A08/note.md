---
status:  自力AC             # 本番AC / 自力AC / 解説AC / 未AC
tags: [累積和, 実装]  # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(HW + Q)       # 時間計算量 例: O(N log N)
space: O(HW)          # 空間計算量 例: O(N)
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
コードを読んだ限り正しいです。`scripts/test` は実行が権限で拒否されたため未実行で、サンプルの AC は確認していません。

### 添削
正当性・オーバーフロー・計算量の指摘はありません。

- 総和は最大 9 × 1500 × 1500 = 20,250,000、途中の `A + B` もその2倍以下なので `int` で足ります
- `is_in_grid` の3つの判定で、上端・左端に接する長方形も正しく扱えています

以下は任意の改善です。

**1. 番兵で境界判定をなくす（64行目、76〜81行目）**

累積和を `(h+1) × (w+1)` で持ち、0行目と0列目を 0 にすると、`is_in_grid` が不要になります。添字も入力の 1-indexed のまま使えます。

```diff
-    vector<vector<int>> grid(h, vector<int>(w));
-    cin >> grid;
-    for (auto&& g : grid) partial_sum(g.begin(), g.end(), g.begin());
-    rep(i, w) {
-        rep(j, h - 1) {
-            grid[j + 1][i] += grid[j][i];
-        }
-    }
+    vector<vector<int>> s(h + 1, vector<int>(w + 1));
+    rep(i, h) rep(j, w) {
+        int x;
+        cin >> x;
+        s[i + 1][j + 1] = x + s[i][j + 1] + s[i + 1][j] - s[i][j];
+    }
```

```diff
-        int A = 0, B = 0, C = 0, D = 0;
-        A = grid[c - 1][d - 1];
-        if (is_in_grid(a - 2, b - 2, h, w)) B = grid[a - 2][b - 2];
-        if (is_in_grid(a - 2, d - 1, h, w)) C = grid[a - 2][d - 1];
-        if (is_in_grid(c - 1, b - 2, h, w)) D = grid[c - 1][b - 2];
-        cout << A + B - C - D << "\n";
+        cout << s[c][d] - s[a - 1][d] - s[c][b - 1] + s[a - 1][b - 1] << "\n";
```

**2. 縦方向の累積はループ順を入れ替える（65〜69行目、今の形を残す場合）**

今は列ごとに縦へ走査するため、キャッシュ効率が悪くなります。この制約では問題ありませんが、行を外側にするのが基本です。`i` を行、`j` を列にすると読みやすくもなります。

```diff
-    rep(i, w) {
-        rep(j, h - 1) {
-            grid[j + 1][i] += grid[j][i];
-        }
-    }
+    rep(i, 1, h) rep(j, w) grid[i][j] += grid[i - 1][j];
```

**3. 変数名（76行目）**

入力の `a, b, c, d` と累積和の値 `A, B, C, D` が大文字・小文字だけの違いで、対応関係もないので取り違えやすいです。1 の形にすれば不要になります。

### 解説
- **着眼点**: グリッドは変化せず、長方形の和を何度も聞かれます。質問ごとに足すと最悪 2.25 × 10^11 回になるので、前計算が必要です
- **想定解**: 2次元累積和です。横に累積してから縦に累積し、各質問は4点の加減算で O(1) で答えます。全体で O(HW + Q) です
- **本人の解法との比較**: 想定解と同じです。前計算を横と縦の2段階に分ける書き方も標準的です
- **別解**: 行ごとの累積和だけを持つと、1質問が O(H) で全体は O(HW + QH) です。最悪 1.5 × 10^8 回で、実行制限 10 秒には収まる見込みですが、2次元累積和のほうが良いです

### 過去ノートとの照合
累積和は「既習」です。自力AC のノートが複数あるので、`review: false` でよいと判断しました。

- `practice/TESSOKU-BOOK/A06/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/math_and_algorithm_ai ）
- `practice/TESSOKU-BOOK/A07/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_g ）
- `practice/TESSOKU-BOOK/B06/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_ce ）
- `practice/TYPICAL90/004/note.md`（https://atcoder.jp/contests/typical90/tasks/typical90_d ）

タグからは、2次元累積和そのものを扱ったことがあるかまでは判断できません。
