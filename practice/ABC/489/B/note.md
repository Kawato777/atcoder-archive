---
status:  自力AC             # 本番AC / 自力AC / 解説AC / 未AC
tags: [実装, データ構造] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(M log M)      # 時間計算量 例: O(N log N)
space: O(M)           # 空間計算量 例: O(N)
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
正しい解答です。`scripts/test` は 3 / 3 AC でした。

### 添削
正当性・オーバーフロー・計算量の指摘はありません。以下は任意の改善です。

- 67〜70行目の大小の入れ替えは `minmax` で1行にできます。

```diff
-        if (a <= b)
-            s.insert({a, b});
-        else
-            s.insert({b, a});
+        s.insert(minmax(a, b));
```

- 73行目は `'\n'` を付けておくと出力の形がそろいます（無くても AC になります）。

```diff
-    cout << s.size();
+    cout << s.size() << '\n';
```

### 解説
- **着眼点**: 対戦の組は順序を区別しないので、`(a, b)` と `(b, a)` を同じ形にそろえてから重複を除きます。
- **想定解**: 各組を「小さい番号, 大きい番号」に直して `set` に入れ、要素数を出力します。時間計算量は O(M log M) です。
- **本人の解法との比較**: 想定解と同じ方針です。
- **別解**: N ≤ 100 なので、N×N の `bool` 配列に印を付けて数える方法もあります（時間 O(M + N²)、空間 O(N²)）。`vector` に集めて `sort` と `unique` をかける方法でも解けます。

### 過去ノートとの照合
- 判定は「既習」です。`データ構造` タグのノートには自力ACや本番ACが何度もあるため、`review: false` としています。
- 同じ `実装` `データ構造` タグの過去問:
  - `practice/ABC/488/B/note.md`（本番AC、https://atcoder.jp/contests/abc488/tasks/abc488_b ）
  - `practice/ABC/459/C/note.md`（自力AC、https://atcoder.jp/contests/abc459/tasks/abc459_c ）
  - `practice/ABC/446/C/note.md`（自力AC、https://atcoder.jp/contests/abc446/tasks/abc446_c ）
- タグの記録だけでは、「順序をそろえて `set` で重複を除く」手法そのものが過去に出たかまでは分かりません。
