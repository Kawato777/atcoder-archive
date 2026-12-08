---
status: 自力AC              # 本番AC / 自力AC / 解説AC / 未AC
tags: [グラフ, DFS, 連結成分] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N + M)        # 時間計算量 例: O(N log N)
space: O(N + M)       # 空間計算量 例: O(N)
review: false         # 復習対象なら true
---

## 着眼点
<!-- どの条件・制約から何に気づけば解法に辿り着けるか -->

## 解法
<!-- 手順と、なぜそれで正しいか -->

## ハマった点・学び
再帰関数にすることで、dfsを行うことができることがわかった。
<!-- 次に同じ型が出たとき何を思い出せばよいか。WA/TLE の原因 -->

<!-- Claude の添削・解説を貼るときはこの下に「## Claude による添削・解説（AI生成）」の節を足す -->

## Claude による添削・解説（AI生成）
<!-- 2026-12-08 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正答だと思います。`./scripts/test` はサンプル 3/3 AC でした（最大 1.33 秒は初回実行の値で、他の 2 件は約 0.01 秒）。ABC292 は終了済みの過去問です。

### 添削
指摘なし。確認した点は次のとおりです。
- 次数の総和は `G[v].size()` の合計で数えています。自己ループは両端が同じ頂点なので `graphs[u-1]` に 2 回入り、次数に 2 加わります。これは正しい扱いです。多重辺も 1 本ずつ数えられます。
- `result.second == result.first * 2` は、連結成分で「次数の総和 = 2 × 辺数」かつ「辺数 = 頂点数」が成り立つ条件です。この判定は正しいです。
- 値の大きさは、頂点数が最大 2×10^5、次数の総和が最大 4×10^5 程度です。`int` で収まります。
- 計算量は O(N + M) で、制約に対して十分です。
- 再帰の深さは最大 N（鎖状のグラフ）です。AtCoder のスタック制限では通りますが、深さが気になる場面では BFS か反復 DFS にすると安全です。

任意の改善として、状態を引数と戻り値で受け渡すのをやめ、参照で集計する形があります。`dimension` は頂点数のことなので、`vertices` などの名前のほうが読みやすいです。

```diff
-pair<int, int> dfs(const vector<vector<int>>& G, int v, int dimension, int nodesum) {
-    seen[v] = true;
-    pair<int, int> result = make_pair(dimension + 1, nodesum + G[v].size());
-    for (auto&& next_v : G[v]) {
-        if (seen[next_v]) continue;
-        result = dfs(G, next_v, result.first, result.second);
-    }
-    return result;
-}
+void dfs(const vector<vector<int>>& G, int v, int& vertices, int& degsum) {
+    seen[v] = true;
+    ++vertices;
+    degsum += G[v].size();
+    for (int next_v : G[v]) {
+        if (!seen[next_v]) dfs(G, next_v, vertices, degsum);
+    }
+}
```

### 解説
- **着眼点**: 「各頂点の次数がちょうど 2」という条件は、各連結成分が閉路になっている（辺数 = 頂点数）ことと言い換えられます。連結なので、全頂点の次数が 2 なら成分は 1 本の閉路になります。
- **想定解**: 連結成分ごとに頂点数 V と次数の総和 S を数えます。全成分で S = 2V なら Yes です。次数が 2 でない頂点が 1 つでもあれば No と判定する方法もあります。計算量は DFS、BFS、Union-Find のどれでも O(N + M) です。
- **本人の解法との比較**: 連結成分ごとの `頂点数 × 2 == 次数総和` で判定する方法で、想定解と同じ考え方です。
- **別解**: 全頂点の次数が 2 かを調べるだけで済みます。1 つの成分内で次数が 2 でない頂点があれば、その成分は成立しません。逆に全頂点の次数が 2 なら、どの成分でも S = 2V になります。したがって、この問題では連結成分を分解せずに判定できます。ただし、辺数と頂点数を比べる考え方に慣れておくと、同種の問題に応用しやすいです。

### 過去ノートとの照合
- 連結成分をたどる典型は過去に出ています。いずれも自力 AC なので「既習」と判断し、`review: false` でよいです。
  - `practice/ABC/277/C/note.md`（グラフ・BFS・連結成分、自力AC）https://atcoder.jp/contests/abc277/tasks/abc277_c
  - `practice/ABC/450/C/note.md`（グラフ・BFS・グリッド・連結成分、自力AC）https://atcoder.jp/contests/abc450/tasks/abc450_c
  - `practice/ABC/163/C/note.md`（実装・グラフ、自力AC）https://atcoder.jp/contests/abc163/tasks/abc163_c
- DFS で連結成分ごとに量を集計する形（頂点数や次数総和）は、記録上これが初めてです。`DFS` タグは過去ノートにありません。ただし語彙にあるタグなので、今回は `DFS` を採用しました。
- 判定できるのは「記録に無い」ことだけです。本人が知らないかどうかは分かりません。
