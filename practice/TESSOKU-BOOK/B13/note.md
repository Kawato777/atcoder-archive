---
status:    自力AC           # 本番AC / 自力AC / 解説AC / 未AC
tags: [しゃくとり, 累積和] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N)            # 時間計算量 例: O(N log N)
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
<!-- 2026-12-26 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しい解法です。`scripts/test` は 1 / 1 AC です。

### 添削
正当性・オーバーフロー・計算量に問題はありません。

- `A_i > K` が続く場合も、`A[i] - A[i] = 0 <= k` により右端が `i` まで進むので、`R[i] - i` は負になりません。
- 累積和は最大 10^14、答えは最大約 5×10^9 ですが、どちらも `ll` なので収まります。
- `R[i] < n` を先に判定しているため、`A[R[i] + 1]` は範囲内です。

任意の簡略化が1つあります。`R` は直前の値しか使わないので、変数1つにできます。`i == 0` の分岐も不要になります。

```diff
-    vector<ll> A(n + 1), R(n, 0);
+    vector<ll> A(n + 1);
     rep(i, n) cin >> A[i + 1];
     partial_sum(A.begin(), A.end(), A.begin());
 
-    rep(i, n) {
-        if (i == 0)
-            R[i] = 0;
-        else
-            R[i] = R[i - 1];
-
-        while (R[i] < n && A[R[i] + 1] - A[i] <= k) R[i]++;
-    }
-
-    ll ans = 0;
-    rep(i, n) ans += R[i] - i;
+    ll r = 0, ans = 0;
+    rep(i, n) {
+        while (r < n && A[r + 1] - A[i] <= k) r++;
+        ans += r - i;
+    }
     cout << ans << "\n";
```

### 解説
- **着眼点**: 価格はすべて正なので、左端を右にずらしても、条件を満たす右端は左に戻りません。
- **想定解の方針**: 左端ごとに、合計が `K` 以下となる範囲の右端を尺取り法で伸ばし、その個数を足します。右端は全体で高々 `N` 回しか進まないため O(N) です。
- **本人の解法との比較**: 上の方針と同じで、累積和を使って区間和を求めています。
- **別解**:
  - 左端ごとに、累積和に `upper_bound` を使って右端を二分探索する方法は O(N log N) で、制約内に収まります。
  - 累積和を作らず、区間の合計を足し引きしながら尺取りする書き方もできます。

### 過去ノートとの照合
しゃくとり法も累積和も**既習**です。

- `practice/TESSOKU-BOOK/A13/note.md`（自力AC、しゃくとり）: https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_m
- `practice/ABC/210/C/note.md`（自力AC、しゃくとり）: https://atcoder.jp/contests/abc210/tasks/abc210_c
- `practice/ABC/488/C/note.md`（未AC、累積和としゃくとり）: https://atcoder.jp/contests/abc488/tasks/abc488_c

累積和は `practice/TESSOKU-BOOK/B06/note.md` や `practice/TESSOKU-BOOK/B08/note.md` などで自力ACがあります。`ABC/488/C` は同じ手法の組み合わせで未ACなので、解き直しの候補になります。
