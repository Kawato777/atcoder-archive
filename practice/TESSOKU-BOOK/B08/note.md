---
status:  自力AC             # 本番AC / 自力AC / 解説AC / 未AC
tags: [累積和, 実装]  # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N + Q + K^2)  # 時間計算量 例: O(N log N)
space: O(K^2)         # 空間計算量 例: O(N)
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
正しいです。`scripts/test` は 1 / 1 AC でした。

### 添削
正当性・オーバーフロー・計算量の指摘はありません。

- サイズを 1501 にして 0 行目と 0 列目を番兵にしているので、`a = 1` や `b = 1` でも境界判定が要りません
- 同じ座標に複数の点があっても、`grid[x][y]++` で正しく数えられます
- 累積和は途中の足し算でも最大 2N = 200,000 なので、`int` で足ります

以下は任意の改善です。

**1. 座標の上限に名前を付ける（62行目、69〜73行目）**

`1501` と `1500` が混在しているので、定数にすると添字の範囲を確認しやすくなります。縦方向の累積も「1つ上の行を足す」形で書けます。`vector<int>` は 0 で初期化されるので、第2引数の `0` は省けます。

```diff
-    vector<vector<int>> grid(1501, vector<int>(1501, 0));
+    constexpr int m = 1500;
+    vector<vector<int>> grid(m + 1, vector<int>(m + 1));
```

```diff
-    rep(i, 1500) {
-        rep(j, 1501) {
-            grid[i + 1][j] += grid[i][j];
-        }
-    }
+    rep(i, 1, m + 1) rep(j, m + 1) grid[i][j] += grid[i - 1][j];
```

### 解説
- **着眼点**: 座標が 1500 以下の整数なので、各座標の点の個数を表にできます。すると質問は、長方形の範囲の和になります
- **想定解**: 個数の表を作り、2次元累積和を前計算します。各質問は4点の加減算で O(1) です。座標の上限を K = 1500 として、全体で O(N + Q + K^2) です
- **本人の解法との比較**: 想定解と同じです。横、縦の順に2段階で累積する実装も標準的です
- **別解**: 座標の上限が大きく表を作れない場合は、質問を先読みして x でソートし、y を BIT で管理する方法があります。この問題の制約では不要です

なお、質問ごとに全点を調べる方法は最悪 10^10 回になり、間に合いません。

### 過去ノートとの照合
累積和は「既習」です。自力AC のノートが複数あるので、`review: false` でよいと判断しました。

- `practice/TESSOKU-BOOK/A08/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_h ）: 同じ2次元累積和
- `practice/TESSOKU-BOOK/A06/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/math_and_algorithm_ai ）
- `practice/TESSOKU-BOOK/B06/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_ce ）
- `practice/TYPICAL90/004/note.md`（https://atcoder.jp/contests/typical90/tasks/typical90_d ）

今回は、点の座標を個数の表に直してから累積和を使うところが A08 からの追加点です。
