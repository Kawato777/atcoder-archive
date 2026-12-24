---
status:   解説AC            # 本番AC / 自力AC / 解説AC / 未AC
tags: [累積和, いもす法, 実装] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N + W^2)      # 時間計算量 例: O(N log N)
space: O(W^2)         # 空間計算量 例: O(N)
review: false         # 復習対象なら true
---

## 着眼点
<!-- どの条件・制約から何に気づけば解法に辿り着けるか -->

## 解法
<!-- 手順と、なぜそれで正しいか -->

## ハマった点・学び
<!-- 次に同じ型が出たとき何を思い出せばよいか。WA/TLE の原因 -->
面積だから右下の端の値がちがう

<!-- Claude の添削・解説を貼るときはこの下に「## Claude による添削・解説（AI生成）」の節を足す -->

## Claude による添削・解説（AI生成）
<!-- 2026-12-25 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しい解法です。`scripts/test` は 1/1 AC（サンプル1件）で、制約の最大値でも範囲外アクセス、オーバーフロー、TLE の心配はありません。

### 添削
正当性に関する指摘はありません。

- 69〜72行目: `[a, c) × [b, d)` の半開区間として4点に加減算していて正しいです。辺が接するだけの紙や、同じ紙が重なる場合も正しく数えます。
- オーバーフロー: 各マスの重なり枚数は最大 10^5、面積は最大 1500^2 = 2,250,000 なので `int` で足ります。
- 計算量: O(N + W^2)（W = 1500）で十分高速です。

以下は任意の改善です。

63〜79行目: 配列は 1501×1501（添字 0〜1500）で足ります。今は 1502×1502 で、1行1列が余分です。サイズを詰める場合は、縦方向のループ回数も一緒に減らしてください（そのままだと範囲外アクセスになります）。

```diff
-    vector<vector<int>> grid(grid_size + 1, vector<int>(grid_size + 1, 0));
+    vector<vector<int>> grid(grid_size, vector<int>(grid_size, 0));
```

```diff
-    rep(i, grid_size) {
+    rep(i, grid_size - 1) {
         rep(j, grid_size) {
             grid[i + 1][j] += grid[i][j];
```

80〜85行目: 数え上げは `ranges::count_if` でも書けます。

```cpp
int ans = 0;
for (const auto& row : grid) ans += ranges::count_if(row, [](int x) { return x > 0; });
```

### 解説
- **着眼点**: 座標が整数で 1500 以下なので、平面を 1×1 のマスに分けられます。答えは「1枚以上の紙に覆われたマスの数」です。
- **想定解**: 紙を1枚ずつ塗ると O(N W^2) で間に合いません。2次元いもす法で4隅に ±1 を記録し、横と縦に累積和を取ると、各マスの枚数が O(N + W^2) で求まります。
- **座標の扱い**: 入力は紙の角の座標なので、マス `(i, j)` を `[i, i+1] × [j, j+1]` とみなせば、`c` と `d` に +1 する必要はありません。マス番号を両端を含めて指定する形式（A09）とはここが違います。
- **本人の解法との比較**: 想定解と同じです。
- **別解**: 座標がもっと大きい場合は、座標圧縮や平面走査（セグ木）を使います。今回の制約では不要です。

### 過去ノートとの照合
判定は「既習」です。`review: false` でよいと考えます。

- いもす法は自力AC で複数回出てきています。2次元の形は A09 で扱っています。
  - `practice/TESSOKU-BOOK/A09`（2次元いもす法）: https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_i
  - `practice/TESSOKU-BOOK/A07`: https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_g
  - `practice/TESSOKU-BOOK/B07`: https://atcoder.jp/contests/tessoku-book/tasks/math_and_algorithm_al
- 2次元累積和に関連する問題には `practice/TESSOKU-BOOK/A08` と `practice/TESSOKU-BOOK/B08` があります。
