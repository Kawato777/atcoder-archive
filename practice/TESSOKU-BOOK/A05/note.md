---
status:   自力AC            # 本番AC / 自力AC / 解説AC / 未AC
tags: [全探索, 実装]  # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N^2)          # 時間計算量 例: O(N log N)
space: O(1)           # 空間計算量 例: O(N)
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
<!-- 2026-12-23 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しい解答です。`scripts/test` は 2 / 2 AC。

### 添削
正当性・オーバーフロー・計算量に指摘はありません。

- ループは最大 3000 × 3000 = 9×10^6 回で、制限時間に対して余裕があります。
- 答えは最大でも 9×10^6 以下なので、`int` で足ります。
- `k - i - j > 0 && k - i - j <= n` は、範囲外の `K`（`i + j >= K` や残りが `N` 超）も正しく除外できています。

任意の改善として、3 枚目の値に名前を付けると条件の意図（1 以上 N 以下）が読み取りやすくなります。

```diff
-            if (k - i - j > 0 && k - i - j <= n) ans++;
+            const ll white = k - i - j;
+            if (1 <= white && white <= n) ans++;
```

### 解説
- **着眼点**: 2 枚の値を決めると、残り 1 枚は `K - i - j` に定まります。あとはその値が 1 以上 N 以下かを調べるだけです。
- **想定解**: 2 枚を全探索して O(N^2)。3 枚を全探索すると最大 2.7×10^10 回になり、間に合いません。
- **本人の解法との比較**: 想定解と同じです。
- **別解 O(N)**: `i` だけを固定すると、条件を満たす `j` は連続した区間になるので、個数を直接数えられます。

```cpp
rep(i, 1, n + 1) {
    const ll lo = max(1LL, k - i - n);
    const ll hi = min<ll>(n, k - i - 1);
    ans += max(0LL, hi - lo + 1);
}
```

- **別解 O(1)**: 包除原理でも数えられます。各値から 1 を引き、「和が K − 3、各値が 0 以上 N − 1 以下」の組を数えます。上限を超える変数がある場合を、重複組み合わせで足し引きします。

### 過去ノートとの照合
**既習**です。`review: false` でよいと判断します。

- `全探索` は自力ACで複数回出ています。
  - [practice/TESSOKU-BOOK/A02/note.md](https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_b)
  - [practice/TESSOKU-BOOK/A03/note.md](https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_c)
  - [practice/ABS/ABC085C/note.md](https://atcoder.jp/contests/abs/tasks/abc085_c)
- 特に ABC085C は、合計の条件から 3 つ目の値を決めて探索を 1 重減らす型が使える問題です。タグは `全探索, 整数論` です。
