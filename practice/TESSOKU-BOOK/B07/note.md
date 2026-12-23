---
status:  自力AC             # 本番AC / 自力AC / 解説AC / 未AC
tags: [累積和, いもす法, 実装] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N + T)        # 時間計算量 例: O(N log N)
space: O(T)           # 空間計算量 例: O(N)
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
正しい解答。`scripts/test` は 1/1 AC。

### 添削
正当性・オーバーフロー・計算量に指摘なし。
- `diff` はサイズ `T + 1` なので、`R = T` でも範囲内（62, 67行目）。
- 人数は最大 500,000 なので `int` で足りる。
- 出力は `S[0]` から `S[T-1]` の `T` 行で、過不足はない（70行目）。

任意の改善が1点。`std::partial_sum` は出力先を入力の先頭と同じにできるので、配列 `S` は省ける（62, 69, 70行目）。

```diff
-    vector<int> diff(t + 1, 0), S(t + 1, 0);
+    vector<int> diff(t + 1, 0);
 ...
-    partial_sum(diff.begin(), diff.end(), S.begin());
-    rep(i, t) cout << S[i] << "\n";
+    partial_sum(diff.begin(), diff.end(), diff.begin());
+    rep(i, t) cout << diff[i] << "\n";
```

差分配列と累積後の配列を名前で区別したい場合は、今のままでよい。

### 解説
- **着眼点**: 各従業員は半開区間 `[L, R)` の全時刻に 1 を足す。区間への加算がすべて終わってから値を読むので、端の増減だけを記録すれば足りる。
- **想定解**: いもす法。`diff[L]` に +1、`diff[R]` に -1 して、最後に累積和を取る。時間 O(N + T)、空間 O(T)。
- **本人の解法との比較**: 同じ。区間の端の扱いも正しく、`R + 1` ではなく `R` から引いている。
- **別解**: 出勤時刻と退勤時刻をそれぞれソートし、時刻を進めながら人数を増減させても解ける。時間 O(N log N + T) なので、この制約では本人の解法のほうがよい。
- **愚直解**: 区間内を1つずつ加算すると最悪 O(NT) で、約 2.5×10^11 回になり間に合わない。

### 過去ノートとの照合
既習。
- 累積和は自力ACのノートに何度も出ている。
- いもす法のタグは、記録上は次の1件（自力AC）。
  - `practice/TESSOKU-BOOK/A07/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_g）
- 累積和の近い例には次がある（いずれも自力AC）。
  - `practice/TESSOKU-BOOK/A06/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/math_and_algorithm_ai）
  - `practice/TESSOKU-BOOK/B06/note.md`（https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_ce）
