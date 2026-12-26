---
status: 自力AC              # 本番AC / 自力AC / 解説AC / 未AC
tags: [ソート, 二分探索, 座標圧縮] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N log N)      # 時間計算量 例: O(N log N)
space: O(N)           # 空間計算量 例: O(N)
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
<!-- 2026-12-27 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しい解答です。`scripts/test` は 1 / 1 AC でした。N=1、全部同じ値、全部異なる値のいずれでも問題ありません。

### 添削
正当性・オーバーフロー・計算量の指摘はありません。値は 10^9 以下、順位は 10^5 以下なので `int` で足ります。

以下は任意の書き方の改善です。

1. 62〜64行目: `B` を長さ `n` で作った直後に `A` で上書きしているので、コピーで初期化すれば済みます。

```diff
-    vector<int> A(n), B(n);
+    vector<int> A(n);
     cin >> A;
-    B = A;
+    vector<int> B = A;
```

2. 65〜70行目: C++23 なので `ranges` で短く書けます。`a` は `int` の読み取りだけなので、`auto&&` でなく `int` で十分です。

```diff
-    sort(B.begin(), B.end());
-    B.erase(unique(B.begin(), B.end()), B.end());
+    ranges::sort(B);
+    B.erase(ranges::unique(B).begin(), B.end());

-    for (auto&& a : A) {
-        cout << distance(B.begin(), lower_bound(B.begin(), B.end(), a)) + 1 << " ";
+    for (int a : A) {
+        cout << ranges::lower_bound(B, a) - B.begin() + 1 << " ";
     }
+    cout << '\n';
```

末尾の空白はそのままでも AC になります。改行は出力しておくと、手元で見やすくなります。

### 解説
- **着眼点**: 条件を満たし最大値が最小になる `B_i` は、「`A_i` が相異なる値の中で小さい方から何番目か」です。値そのものは不要で、大小関係だけを残せばよいことになります（座標圧縮）。
- **想定解**: `A` をコピーしてソートし、重複を除きます。各 `A_i` の位置を二分探索で求めて 1 を足します。計算量は O(N log N) です。
- **本人の解法との比較**: 同じ方針で、これが標準的な書き方です。
- **別解**: `map<int, int>` に全要素をキーとして入れ、小さい順に番号を振る方法もあります。計算量は同じ O(N log N) ですが、`vector` を使う今の解法のほうが定数は軽くなります。

### 過去ノートとの照合
- **ソートと `unique` による重複除去**: 記録にあります（`practice/ABS/ABC085B`、`practice/ABC/480/C` など。どちらも自力AC）。
- **二分探索（`lower_bound` など）**: タグ `二分探索` のノートが複数あり、自力ACも含まれます（`practice/TESSOKU-BOOK/B11`、`practice/TYPICAL90/007` など）。
- **座標圧縮**: タグとしては記録上は初出です。過去のノートでは別解や改善案として触れられています。
  - `practice/ABC/210/C`（https://atcoder.jp/contests/abc210/tasks/abc210_c）
  - `practice/ABC/482/C`（https://atcoder.jp/contests/abc482/tasks/abc482_c 、解説AC）
- 部品は既習ですが、組み合わせて圧縮する形は今後よく使うので、`review: true` を勧めます。
- タグ `座標圧縮` は今回新しく追加する案です。
