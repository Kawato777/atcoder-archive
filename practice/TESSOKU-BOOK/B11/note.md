---
status:   自力AC            # 本番AC / 自力AC / 解説AC / 未AC
tags: [二分探索, ソート] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O((N+Q) log N)  # 時間計算量 例: O(N log N)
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
<!-- 2026-12-25 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しいと思う。`scripts/test` は 2 / 2 AC。

### 添削
正当性・オーバーフロー・計算量に指摘はない。

- 同じ値が複数あっても、`lower_bound` は `x` 以上の最初の位置を返すので、`x` 未満の個数が正しく出る。
- `x` が最小値以下なら 0、最大値より大きければ `N` になり、境界の場合分けは要らない。
- 値は 1e9 以下、個数は 1e5 以下なので `int` で足りる。
- 計算量はソートが O(N log N)、質問が O(Q log N) で十分間に合う。

任意の書き換えとして、70〜71 行目は `ranges::sort` に合わせて短くできる。

```diff
-        auto pos = lower_bound(A.begin(), A.end(), x);
-        cout << distance(A.begin(), pos) << "\n";
+        cout << ranges::lower_bound(A, x) - A.begin() << "\n";
```

### 解説
- **着眼点**: A の並び順は答えに影響しないので、先にソートしてよい。ソート後は `x` 未満の要素が先頭側にまとまる。
- **想定解**: A をソートし、質問ごとに二分探索で `x` 以上の最初の位置を求める。その添字（0始まり）が答え。計算量は O((N+Q) log N)。
- **本人の解法との比較**: 同じ方針で、実装も簡潔。
- **別解**: 質問も `x` の昇順に並べ、A 上のポインタを進めながら数える方法もある（O(N log N + Q log Q)）。答えを元の順に戻す手間があるので、今の解法のほうが書きやすい。

### 過去ノートとの照合
`二分探索` は記録上、初出ではない。

| ノート | status |
|---|---|
| [TYPICAL90/007](https://atcoder.jp/contests/typical90/tasks/typical90_g) `practice/TYPICAL90/007/note.md` | 自力AC |
| [TESSOKU-BOOK/A11](https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_k) `practice/TESSOKU-BOOK/A11/note.md` | 解説AC |
| [ABC457/D](https://atcoder.jp/contests/abc457/tasks/abc457_d) `practice/ABC/457/D/note.md` | 解説AC |
| [ABC482/C](https://atcoder.jp/contests/abc482/tasks/abc482_c) `practice/ABC/482/C/note.md` | 解説AC |
| [ABC489/C](https://atcoder.jp/contests/abc489/tasks/abc489_c) `practice/ABC/489/C/note.md` | 解説AC |

- TYPICAL90/007 は、ソートしてから `lower_bound` を使う同じ型を自力で解いている。
- `二分探索` の自力AC・本番AC の記録はこの1件だけなので、定着の途中と見て `review: true` を勧める。今回を迷わず自力で書けたなら `false` にしてもよい。
