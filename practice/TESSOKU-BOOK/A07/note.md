---
status:  自力AC             # 本番AC / 自力AC / 解説AC / 未AC
tags: [累積和, いもす法, 実装] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N + D)        # 時間計算量 例: O(N log N)
space: O(D)           # 空間計算量 例: O(N)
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
<!-- 2026-12-24 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しいと考えます。`scripts/test` はサンプル 1 / 1 が AC です。

### 添削
正当性・オーバーフロー・計算量の指摘はありません。
- `L = 1` は `A[0]` への加算になり、`R = D` は `if (r < d)` で範囲外アクセスを防げています。
- 各日の人数は最大 10^5 なので `int` で足ります。

以下は任意の簡略化です。配列を `d + 1` にすると境界の `if` が不要になり、累積和は同じ配列上で計算できるので `S` も省けます。

```diff
-    vector<int> A(d);
+    vector<int> A(d + 1);
     rep(i, n) {
         int l, r;
         cin >> l >> r;
         A[l - 1]++;
-        if (r < d) A[r]--;
+        A[r]--;
     }
-    vector<int> S(d + 1, 0);
-    partial_sum(A.begin(), A.end(), S.begin() + 1);
-    rep(i, d) cout << S[i + 1] << "\n";
+    partial_sum(A.begin(), A.end(), A.begin());
+    rep(i, d) cout << A[i] << '\n';
```

`A` は人数そのものではなく前日からの増減を持つので、`diff` などの名前にすると意図が伝わりやすくなります。

### 解説
- **着眼点**: 区間内の全日に 1 を足す代わりに、人数が変わる位置（開始日と終了日の翌日）だけを記録すれば足ります。
- **想定解**: 開始位置に +1、終了位置の次に -1 を置き、最後に累積和を 1 回取ります（いもす法）。計算量は O(N + D) です。各参加者の区間を直接なめると最悪 O(ND) = 10^10 になり、間に合いません。
- **本人の解法との比較**: 同じ方針で、計算量も最適です。
- **別解**: 開始日と終了日をそれぞれソートし、各日について二分探索で「開始済みの人数 − 終了済みの人数」を数える方法もあります。O((N + D) log N) で、この問題ではいもす法のほうが簡潔です。

### 過去ノートとの照合
- **累積和は既習**です。自力AC のノートが複数あります。
  - `practice/TESSOKU-BOOK/A06/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/math_and_algorithm_ai）
  - `practice/TESSOKU-BOOK/B06/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_ce）
  - `practice/ABC/457/C/note.md`（https://atcoder.jp/contests/abc457/tasks/abc457_c）
  - `practice/ABC/469/C/note.md`（https://atcoder.jp/contests/abc469/tasks/abc469_c）
- **いもす法はタグの記録上は初出**なので、`review: true` を勧めます。ノート本文までは確認していないため、過去に使っていないとは断定できません。
