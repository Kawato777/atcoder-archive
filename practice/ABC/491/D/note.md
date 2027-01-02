---
status:  未AC             # 本番AC / 自力AC / 解説AC / 未AC
tags: [累積和, ソート, オフセット] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N log N + Q)  # 時間計算量 例: O(N log N)
space: O(N)           # 空間計算量 例: O(N)
review: true          # 復習対象なら true
---

## 着眼点
<!-- どの条件・制約から何に気づけば解法に辿り着けるか -->

## 解法
<!-- 手順と、なぜそれで正しいか -->

## ハマった点・学び
<!-- 次に同じ型が出たとき何を思い出せばよいか。WA/TLE の原因 -->
方針はあってそうだが、Cまでの時間が長くかかってしまって、Dでの時間が少なかった、時間があれば解けそう

<!-- Claude の添削・解説を貼るときはこの下に「## Claude による添削・解説（AI生成）」の節を足す -->

## Claude による添削・解説（AI生成・本番）
<!-- 2027-01-02 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [contest/ABC/491/D.cpp](../../../../contest/ABC/491/D.cpp)

### 判定
誤りです。`scripts/test` は 0 AC / 2 でした（サンプル1・2とも WA）。ソートと累積和を使い、全体の増減をまとめて持つ方針は合っていますが、一度 0 になった人の扱いと添字にバグがあります。

### 添削
1. **一度 0 になった人の増加分が消える**（`x < 0` の分岐の `ans = ...`）
   - 式が `A_i + sumx` と 0 しか考えていません。一度 0 になった人は、その後の増加分を持っています。
   - 反例は `N=1, A={1}`、クエリ `-2, 3, -1` です。正しい出力は `0, 3, 2` ですが、このコードは `0, 3, 1` になります。
2. **累積和の添字がずれている**
   - `B[distance(A.begin() + min_pos, it)]` は `min_pos` からの相対位置です。`B` の添字には `distance(A.begin(), it)` が必要です。
3. **オーバーフロー**（`B`）
   - 合計は最大 2×10^11 で、`int` に収まりません。
   - `B` だけを `vector<ll>` にしても直りません。`partial_sum` は入力側の型（`int`）で足していくため、`A` も `ll` にします。
4. **不要なコード**
   - `map<ll, int> m` と `it2` は使われておらず、警告も出ています。

最小限の修正は次のとおりです（この差分は未実行で、サンプル1の2番目と4番目のクエリを手計算で確認しました）。

```diff
-    vector<int> A(n), B = {0};
+    vector<ll> A(n), B = {0};
@@
-    map<ll, int> m;
     int min_pos = 0;
+    ll low = 0;  // sumx のこれまでの最小値（0 以下）
     rep(i, q) {
         ll x;
         cin >> x;
         sumx += x;
-        if (x >= 0) {
-            ans += x * n;
-        } else {
-            auto it = lower_bound(A.begin() + min_pos, A.end(), -sumx);
-            ans = (B[n] - B[distance(A.begin() + min_pos, it)]) + (sumx * distance(it, A.end()));
-            if (!m.empty()) {
-                auto it2 = m.lower_bound(-sumx);
-            }
-            min_pos = distance(A.begin(), it);
-        }
+        chmin(low, sumx);
+        while (min_pos < n && A[min_pos] <= -low) ++min_pos;
+        ans = B[n] - B[min_pos] + sumx * n - low * min_pos;
 
         cout << ans << "\n";
     }
```

末尾にコメントで残してある愚直解は O(NQ) で提出には使えませんが、小さい入力での比較には使えます。

### 解説
- **着眼点**
  - `x` の累積和を `S`、その最小値（初期値 0 を含む）を `low` とします。
  - `A_i + low > 0` の人はまだ一度も切り上げられておらず、枚数は `A_i + S` です。
  - `A_i + low <= 0` の人は、枚数が `S - low` です。最後に底を打った時点からの増加分だけを持っています。
- **想定解**
  - `A` を昇順に並べると、切り上げられた人は先頭の `k` 人になります。
  - `low` は下がる一方なので、`k` は増える一方です。ポインタを進めるだけで管理できます。
  - 合計は `(B[n] - B[k]) + S*n - low*k` です。
  - 計算量はソートが O(N log N)、クエリ全体が O(N + Q) です。
- **本人の解法との比較**
  - ソート、累積和、戻らない境界（`min_pos`）までは想定解と同じです。
  - 違いは、境界を現在の `S` ではなく最小値 `low` で決める点と、切り上げられた人にも `S - low` を足す点です。
- **別解**
  - `k` は毎回 `upper_bound(A, -low)` の二分探索で求めることもできます。この場合は O((N + Q) log N) です。

### 過去ノートとの照合
- **累積和・ソート・二分探索は既習**です。自力AC の記録があります。
  - `practice/TYPICAL90/007`（https://atcoder.jp/contests/typical90/tasks/typical90_g）
  - `practice/TESSOKU-BOOK/B11`（https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_cj）
- **組み合わせた形**は解説AC の記録があります。
  - `practice/ABC/482/C`（https://atcoder.jp/contests/abc482/tasks/abc482_c）
  - `practice/ABC/186/D`（https://atcoder.jp/contests/abc186/tasks/abc186_d）
- **全体への加算をまとめて持つ手法（オフセット）** は自力AC の記録があります。
  - `practice/ABC/212/D`（https://atcoder.jp/contests/abc212/tasks/abc212_d）
- **0 での切り上げを累積和の最小値で扱う考え方**は、タグからは記録が確認できません。今回詰まった点なので `review: true` を勧めます。
