---
status:   本番AC            # 本番AC / 自力AC / 解説AC / 未AC
tags: [シミュレーション, 実装, ソート] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(NM + N log N) # 時間計算量 例: O(N log N)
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

## Claude による添削・解説（AI生成・本番）
<!-- 2026-11-28 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [contest/ABC/486/B.cpp](../../../../contest/ABC/486/B.cpp)

### 判定
正しい解法です。`scripts/test` はサンプル 2 / 2 AC でした。

### 添削
正当性・オーバーフロー・計算量に問題はありません。

- 66〜67行目: `find` の結果を確認せずに参照していますが、交代の時点で `x` は必ずフィールドにいる制約なので安全です。`y` はその時点でフィールドにいないため、番号が重複することもありません。
- 計算量: 交代1回の線形探索が O(N) で、全体は O(NM + N log N) です。N, M ≤ 100 なので十分間に合います。
- 70〜71行目（任意）: 末尾の空白は AtCoder では通常許容されます。最後の改行を足すなら次の形です。

```diff
     for (auto&& a : A) cout << a << " ";
+    cout << '\n';
     return 0;
```

- 66・69行目（任意）: C++20 以降は `ranges::find(A, x)` と `ranges::sort(A)` で短く書けます。

```diff
-        auto pos = find(A.begin(), A.end(), x);
+        auto pos = ranges::find(A, x);
...
-    sort(A.begin(), A.end());
+    ranges::sort(A);
```

### 解説
- **着眼点**: 制約が小さく、交代を順にそのまま再現すれば解けます。出力は昇順なので、最後に並びを整えます。
- **想定解**: フィールドの背番号を `set` で持ち、交代ごとに `x` を削除して `y` を追加し、最後に順に出力します。計算量は O((N + M) log N) です。
- **本人の解法との比較**: シミュレーションする方針は同じで、持ち方が `vector` の置換と最後のソートになっています。この制約ではどちらでも十分です。N, M が大きい場合は、1回の交代が O(log N) の `set` が有利です。
- **別解**: 背番号は 100 以下なので、在場を表す `bool` 配列を更新し、番号順に走査して出力すればソートが不要です。計算量は値の上限を V として O(N + M + V) です。

`set` を使う場合の交代処理は次の2行です。

```cpp
s.erase(x);
s.insert(y);
```

### 過去ノートとの照合
「既習」です。`review` は `false` でよいと判断します。

- シミュレーション（いずれも自力AC）
  - `practice/ABC/343/D/note.md` https://atcoder.jp/contests/abc343/tasks/abc343_d
  - `practice/ABC/459/C/note.md` https://atcoder.jp/contests/abc459/tasks/abc459_c
  - `practice/ABC/483/B/note.md`
  - `practice/ABS/ABC081B/note.md` https://atcoder.jp/contests/abs/tasks/abc081_b
- ソート（いずれも自力AC）
  - `practice/ABC/480/C/note.md` https://atcoder.jp/contests/abc480/tasks/abc480_c
  - `practice/ABS/ABC085B/note.md` https://atcoder.jp/contests/abs/tasks/abc085_b
