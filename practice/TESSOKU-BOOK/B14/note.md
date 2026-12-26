---
status: 自力AC              # 本番AC / 自力AC / 解説AC / 未AC
tags: [半分全列挙, bit全探索, 二分探索] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N 2^(N/2))    # 時間計算量 例: O(N log N)
space: O(2^(N/2))     # 空間計算量 例: O(N)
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
<!-- 2026-12-27 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
- 正しいと判断する。
- `scripts/test` は 3 / 4 AC で、公式サンプルは AC。
- 唯一の WA の `hack-000` は、期待出力の方が誤り。カードは 3 の1枚だけで K=100000000 なので、正解はコードの出力どおり `No`。`test/hack-000.out` を `No` に直すとよい。

### 添削
正当性・オーバーフロー・計算量に問題はない。
- N=1 では `A` が空で `C = {0}` になり、正しく動く。
- 片側は最大15枚なので、部分和は最大 1.5×10^9 で `int` に収まる。`k - c` も範囲内。ただし上限（約 2.1×10^9）に近いので、制約が少し大きい類題では `ll` にする。
- K ≥ 1 なので、何も選ばない場合が誤って `Yes` になることはない。

任意の改善は次の2点。

1. 65〜83行目は同じ処理の繰り返しなので、関数にまとめられる。

```cpp
auto subset_sums = [](const vector<int>& v) {
    vector<int> res;
    rep(i, 1 << v.size()) {
        int sum = 0;
        rep(j, v.size()) {
            if (i & (1 << j)) sum += v[j];
        }
        res.push_back(sum);
    }
    return res;
};
auto C = subset_sums(A);
auto D = subset_sums(B);
```

この場合、62行目の宣言から `C, D` を外す。

2. 85〜90行目は `ranges` で短く書ける。見つかった時点で打ち切りにもなる。

```diff
-    sort(D.begin(), D.end());
-
-    bool ans = false;
-    for (auto&& c : C) {
-        if (binary_search(D.begin(), D.end(), k - c)) ans = true;
-    }
+    ranges::sort(D);
+    bool ans = ranges::any_of(C, [&](int c) { return ranges::binary_search(D, k - c); });
```

### 解説
- **着眼点**: N ≤ 30 の全列挙は約 10^9 通りで間に合わないが、半分の15枚なら片側 32768 通りで済む。
- **想定解**: カードを前半と後半に分け、それぞれの部分和を全列挙する。片方をソートし、もう片方の各値 `c` について `K - c` を二分探索する。計算量は O(N 2^(N/2))。
- **本人の解法との比較**: 想定解と同じ方針。
- **別解**:
  - 部分和を「これまでの和の集合に、次のカードを足した和を追加する」形で作ると、列挙が O(2^(N/2)) になる。
  - その際に昇順を保つようにマージすれば、ソートも不要になる。探索をしゃくとりにすると全体で O(2^(N/2)) になる。
  - この制約では本人の解法で十分。

### 過去ノートとの照合
- **半分全列挙**: `practice/TESSOKU-BOOK/A14`（https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_n ）で自力AC。記録はこの1件。
- **bit全探索**: `practice/ABC/479/C` と `practice/TYPICAL90/002` で自力AC。
- **二分探索**: `practice/TESSOKU-BOOK/B11` や `practice/TYPICAL90/007` などで自力AC。
- 使う手法はいずれも自力で通した記録があるので「既習」とし、`review: false` とした。半分全列挙の定着を確かめたければ `true` にしてもよい。
