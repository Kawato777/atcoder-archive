---
status:   自力AC            # 本番AC / 自力AC / 解説AC / 未AC
tags: [全探索, 実装]  # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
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
<!-- 2026-12-23 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しい。`scripts/test` はサンプル 2 / 2 AC。

### 添削
正当性・オーバーフロー・計算量の指摘はなし。N, X, A_i はすべて 1 以上 100 以下なので `int` で足り、O(N) で十分間に合う。

任意の簡潔化として、65〜68行目の「フラグを立てて全要素を見る」処理は C++23 の `ranges::contains` 1行で書ける。見つかった時点で打ち切られる。この書き換え後のコードはビルドしていない。

```diff
-    bool ans = false;
-    rep(i, n) if (A[i] == x) ans = true;
-
-    yes_no(ans);
+    yes_no(ranges::contains(A, x));
```

`ranges::contains` が使えない環境では `ranges::find(A, x) != A.end()` で同じ判定ができる。

### 解説
- **着眼点**: N が最大 100 なので、全要素を順に X と比べればよい（線形探索）。
- **想定解**: 先頭から調べ、一致する要素が1つでもあれば `Yes`、なければ `No`。時間 O(N)。
- **本人の解法との比較**: 同じ方針。違いは一致後も走査を続ける点だけで、計算量は変わらない。
- **別解**: `ranges::count(A, x) > 0` でも判定できる。入力を配列に保存せず、読みながら比較すれば追加の空間は O(1) になる。

### 過去ノートとの照合
全探索は「既習」。自力AC のノートが複数あるため、`review: false` でよい。

- `practice/ABS/ABC083B/note.md`（https://atcoder.jp/contests/abs/tasks/abc083_b）
- `practice/ABS/ABC087B/note.md`（https://atcoder.jp/contests/abs/tasks/abc087_b）
- `practice/ABC/479/C/note.md`（https://atcoder.jp/contests/abc479/tasks/abc479_c）
