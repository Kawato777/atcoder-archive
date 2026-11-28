---
url: https://atcoder.jp/contests/abc486/tasks/abc486_a
status: 自力AC              # 本番AC / 自力AC / 解説AC / 未AC
tags: [実装, 文字列]  # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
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

## Claude による添削・解説（AI生成・本番）
<!-- 2026-11-28 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [contest/ABC/486/A.cpp](../../../../contest/ABC/486/A.cpp)

### 判定
正しいと判断する。`scripts/test` は `test/` が `contest/` 側にも `practice/` 側にも無く失敗したため、サンプル未取得のため未実行（AC 数なし）。

### 添削
正当性・オーバーフロー・計算量に問題は無い。N=1 や全部同じ文字でも正しく動き、N ≤ 100 なので速度も十分。

任意の改善は出力の整形だけ（63〜71行目）。今のコードは行末に空白が残り、改行が出ない。AtCoder の通常の判定では通るが、末尾まで厳密に比較するジャッジでは不一致になりうる。

```diff
     rep(i, n) {
+        if (i > 0) cout << ' ';
         if (s[i] == 'A') {
-            cout << "Alpha ";
+            cout << "Alpha";
         } else if (s[i] == 'B') {
-            cout << "Bravo ";
+            cout << "Bravo";
         } else {
-            cout << "Charlie ";
+            cout << "Charlie";
         }
     }
+    cout << '\n';
```

### 解説
- **着眼点**: 各文字は独立に単語へ変換できるので、先頭から順に対応する単語を出せばよい。
- **想定解**: 文字列を1回走査し、条件分岐で出力する。時間 O(N)、入力の保持に空間 O(N)。
- **本人の解法との比較**: 同じ方針で、これ以上速くする余地は実質無い。
- **別解**: `for (char c : s)` で回せば添字と `n` の参照が不要になる。対応が増える場合は、単語の配列を `c - 'A'` で引くと分岐を書かずに済む。

### 過去ノートとの照合
文字列を走査して処理する実装は **既習**。`文字列` と `実装` のタグは自力AC のノートに複数回出ている。

- `practice/ABC/381/C/note.md`（https://atcoder.jp/contests/abc381/tasks/abc381_c）
- `practice/ABS/PracticeA/note.md`（https://atcoder.jp/contests/abs/tasks/practice_1）
- `practice/TYPICAL90/002/note.md`（https://atcoder.jp/contests/typical90/tasks/typical90_b）

復習対象にしなくてよい。
