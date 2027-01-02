---
status: 本番AC              # 本番AC / 自力AC / 解説AC / 未AC
tags: [実装, map, データ構造] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N log N)      # 時間計算量 例: O(N log N)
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

## Claude による添削・解説（AI生成・本番）
<!-- 2027-01-02 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [contest/ABC/491/B.cpp](../../../../contest/ABC/491/B.cpp)

### 判定
正しいと思います。`scripts/test` は 2 / 2 AC です。

### 添削
正当性・オーバーフロー・計算量に指摘はありません。N = 1、全員が一意、一意な値が無い場合のいずれも正しく動きます。`find` はループ内にありますが、見つけた直後に終了するので呼ばれるのは高々1回です。

以下は任意の書き換えです。67〜69行目は、`views::reverse` と構造化束縛、`ranges::find` を使うと短くなります。

```diff
-    for (auto it = m.rbegin(); it != m.rend(); it++) {
-        if (it->second == 1) {
-            cout << distance(A.begin(), find(A.begin(), A.end(), it->first)) + 1;
+    for (auto [value, count] : m | views::reverse) {
+        if (count == 1) {
+            cout << ranges::find(A, value) - A.begin() + 1;
             return 0;
         }
     }
```

64〜66行目の出現回数のカウントは、添字を使わないので `for (int a : A) m[a]++;` でも書けます。

### 解説
- **着眼点**: 「他の誰とも被らない」は値ごとの出現回数が1ということです。回数を数え、条件を満たす値のうち最大のものを選び、その位置を答えます。
- **想定解**: 公式解説は (値, 番号) の組をソートし、大きい方から見て両隣と値が異なる最初の要素を選ぶ方法です。計算量はソートが支配的で O(N log N) です。
- **本人の解法との比較**: 計算量は同じです。本人の `map` を使う方法は両隣の境界判定が要らないので、間違えにくい書き方です。
- **別解**: 回数を数えたあと i を順に見て、回数が1の中で A_i が最大の i を保持する方法があります。値は100以下なので配列で数えられ、O(N + max A) になります。

### 過去ノートとの照合
`map` を使う手法は**既習**と判断します。同じ `map` タグの過去問には次があります。

- `practice/ABC/202/C`（自力AC） https://atcoder.jp/contests/abc202/tasks/abc202_c
- `practice/ABC/210/C`（自力AC） https://atcoder.jp/contests/abc210/tasks/abc210_c
- `practice/ABC/277/C`（自力AC） https://atcoder.jp/contests/abc277/tasks/abc277_c
- `practice/ABC/464/C`（status なし） https://atcoder.jp/contests/abc464/tasks/abc464_c
