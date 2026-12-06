---
status:  自力AC             # 本番AC / 自力AC / 解説AC / 未AC
tags: [グラフ, BFS, map, 連結成分] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N log N)      # 時間計算量 例: O(N log N)
space: O(N + max A)   # 空間計算量 例: O(N)
review: false         # 復習対象なら true
---

## 着眼点
<!-- どの条件・制約から何に気づけば解法に辿り着けるか -->

## 解法
<!-- 手順と、なぜそれで正しいか -->

## ハマった点・学び
setという型を使えば、重複なしの数字を管理することができ、また挿入がされたか否かをsetのinsert(value).secondで貰えることを知った。
<!-- 次に同じ型が出たとき何を思い出せばよいか。WA/TLE の原因 -->

<!-- Claude の添削・解説を貼るときはこの下に「## Claude による添削・解説（AI生成）」の節を足す -->

## Claude による添削・解説（AI生成）
<!-- 2026-12-06 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正答と思う。`scripts/test` の結果は 6/6 AC（サンプル 3 件と hack 3 件）。最も遅いケースは 0.49 秒。ただし `vector<bool>` を 10^9 要素確保するので、メモリと時間の余裕は小さい。

### 添削
1. L78 の `vector<bool> dist(inf, false)` は約 125MB を確保する（10^9 ビット）。制限 1024MB には収まるが、使うのは高々 2N 個の頂点だけで無駄が大きい。サンプルだけで 0.4 秒かかっているのは、この確保と初期化のせい。
2. L93 の `find(dist.rbegin(), ...)` は、最悪 10^9 ビットを 1 つずつ逆向きに走査する。今回は 0.5 秒で通ったが、頂点が小さい入力ほど走査が長くなる。例えば全部の梯子が 1〜2 だけでも、10^9 側から全走査する。
3. L62, L67-68 の `maxsize` は更新するだけで使っていない。削除できる。
4. L69-76 の `count` で分岐する書き方は不要。`map::operator[]` は無ければ空の vector を作るので、次の 1 行で済む。
5. L85 の `ladders[q]` は、梯子の無い頂点でも要素を挿入する。動作は正しいが、`find` を使うか、後述の「到達済み集合」方式にすると挿入が起きない。

最小限の修正案（`dist` を `set` に置き換える）:
```diff
-    int maxsize = 0;
     map<int, vector<int>> ladders;
     rep(i, n) {
         int a, b;
         cin >> a >> b;
-        chmax(maxsize, a);
-        chmax(maxsize, b);
-        if (ladders.count(a - 1) == 0)
-            ladders[a - 1] = {b - 1};
-        else
-            ladders[a - 1].push_back(b - 1);
-        if (ladders.count(b - 1) == 0)
-            ladders[b - 1] = {a - 1};
-        else
-            ladders[b - 1].push_back(a - 1);
+        ladders[a].push_back(b);
+        ladders[b].push_back(a);
     }
-    vector<bool> dist(inf, false);
-    queue<int> que;
-    que.push(0);
-    dist[0] = true;
+    set<int> seen = {1};
+    queue<int> que;
+    que.push(1);
     while (!que.empty()) {
         int q = que.front();
         que.pop();
-        for (auto&& l : ladders[q]) {
-            if (dist[l] == false) {
-                dist[l] = true;
+        for (int l : ladders[q]) {
+            if (seen.insert(l).second) {
                 que.push(l);
             }
         }
     }
-
-    auto it = find(dist.rbegin(), dist.rend(), true);
-    cout << distance(dist.begin(), it.base()) << "\n";
+    cout << *seen.rbegin() << "\n";
```
`seen` は到達できた階の集合で、答えは `*seen.rbegin()`（最大値）になる。頂点が 1 の梯子が無くても `seen = {1}` なので 1 を出力でき、N=1 でも壊れない。メモリは O(N)、走査も不要になる。

正当性に問題は見つからなかった。1 始まりから 0 始まりに揃える `-1` と、最後の `it.base()` による +1 が打ち消し合って正しい階数になる。梯子が 1 に繋がらない場合も 1 を出力する。

### 解説
- **着眼点**: 階は最大 10^9 あるが、梯子の端点は高々 2N 個しかない。梯子を辺、階を頂点とした無向グラフで、頂点 1 から到達できる最大の頂点番号を求める問題になる。
- **想定解**: 隣接リスト（`map` や座標圧縮）を作り、頂点 1 から BFS か DFS（または Union-Find）で到達可能な頂点の最大値を出す。計算量は O(N log N)。梯子に触れない頂点は到達できても 1 以外に増えないので、無視してよい。
- **本人の解法との比較**: グラフ化して BFS するところは想定解と同じ。違いは訪問管理で、本人は 10^9 ビットの配列、想定解は出現した頂点だけを持つ。本人の方式は今回は通るが、メモリ・時間とも余裕が小さい。一般に、座標が大きくても使う頂点が少ないときは `map` / `set` か座標圧縮にする方が安全。
- **別解**: Union-Find（`map` で頂点を番号付け）で 1 と同じ成分の最大値を取る方法もある。

### 過去ノートとの照合
- 同じ「グラフ + BFS」の過去問:
  - practice/ABC/450/C（自力AC）https://atcoder.jp/contests/abc450/tasks/abc450_c
  - practice/ABC/454/C（解説AC）https://atcoder.jp/contests/abc454/tasks/abc454_c
  - practice/ABC/481/D（解説AC、0-1BFS）https://atcoder.jp/contests/abc481/tasks/abc481_d
- `map` を使う典型は practice/ABC/202/C（自力AC）、practice/ABC/210/C（自力AC）、practice/ABC/464/C などに出ている。
- BFS で自力ACした記録（450/C）があり、`map` の経験も複数ある。判定は「既習」で、`review: false` でよい。
- 判定できるのは記録上の有無だけで、本人が理解しているかどうかは分からない。
