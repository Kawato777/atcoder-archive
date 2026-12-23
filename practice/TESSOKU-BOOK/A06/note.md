---
status: 自力AC              # 本番AC / 自力AC / 解説AC / 未AC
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
正しい解答。`scripts/test` はサンプル 1/1 AC。

### 添削
指摘なし。

- **境界**: `S` はサイズ `n + 1` で `S[0] = 0` なので、`l = 1` や `r = n` でも正しく動く
- **オーバーフロー**: 総和は最大 10^5 × 10^4 = 10^9 で、`int` の上限（約 2.1 × 10^9）に収まる。制約が 1 桁大きければ `ll` が必要
- **計算量**: 前処理 O(N)、各質問 O(1) で十分に速い

任意の書き換えとして、累積和の構築は STL でも書ける（今のループのままで問題ない）。

```diff
-    rep(i, n) S[i + 1] = S[i] + A[i];
+    partial_sum(A.begin(), A.end(), S.begin() + 1);
```

### 解説
- **着眼点**: 配列は変化せず、区間の和を何度も聞かれる。毎回足すと最悪 O(NQ) = 10^10 で間に合わない
- **想定解**: 先頭から i 個の和 `S[i]` を前計算し、`S[r] - S[l - 1]` で答える。全体で O(N + Q)
- **本人の解法との比較**: 同じ
- **別解**: セグ木や BIT でも解けるが、値の更新がないので累積和が最も簡潔

### 過去ノートとの照合
累積和は**既習**。自力AC のノートで繰り返し使っているので `review: false` でよい。

- `practice/ABC/457/C/note.md`（https://atcoder.jp/contests/abc457/tasks/abc457_c ）自力AC
- `practice/ABC/469/C/note.md`（https://atcoder.jp/contests/abc469/tasks/abc469_c ）自力AC
- `practice/TYPICAL90/004/note.md`（https://atcoder.jp/contests/typical90/tasks/typical90_d ）自力AC
