---
status:    自力AC           # 本番AC / 自力AC / 解説AC / 未AC
tags: [データ構造, stack, シミュレーション, 文字列] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(N)            # 時間計算量 例: O(N log N)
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
<!-- 2026-12-08 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しいです。サンプル4件が一致し、ランダム5000ケース（長さ十数文字以下）でも定義どおりの愚直解と一致しました。「(」150000個＋「)」150000個の入力も一瞬で終わります（テンプレート部分を除いた同じロジックで検証）。

### 添削
WA や TLE になる点はありません。直すなら実装の簡潔さです。

**1. `cnt` と `')'` の分岐は不要**

スタックに積むのは `(` と英小文字だけで、`)` は積みません。そのため `target == ')'` は一度も成り立たず、`cnt` は 1 → 0 と変わるだけです。「`(` が出るまで pop する」で書けます。

```diff
-            int cnt = 1;
-            while (cnt > 0 && stackstr.size() > 0) {
-                auto target = stackstr.top();
-                if (target == ')')
-                    cnt++;
-                else if (target == '(')
-                    cnt--;
-                else {
-                    box.erase(target);
-                }
-                stackstr.pop();
-            }
+            while (!stackstr.empty()) {
+                char target = stackstr.top();
+                stackstr.pop();
+                if (target == '(') break;
+                box.erase(target);
+            }
```

内側の括弧は閉じた時点でスタックから消えているので、深さを数え直す必要がありません。

**2. （任意）`set<char>` は配列でもよい**

文字は26種類なので、`array<bool, 26>` で「箱に入っているか」を持てます。今の `set` でも要素は最大26個で、速度の問題はありません。

### 解説
- **着眼点**: 括弧は入れ子なので、`)` で取り出すのは直近の未対応の `(` より後に入れたボール。後入れ先出しなのでスタックが使える
- **想定解**: 文字はスタックに積みつつ「使用中」にする。`)` では `(` が出るまで pop して使用中を解除する。使用中の文字が再び来たら `No`
- **計算量**: 各文字の push と pop は高々1回なので O(N)（`set` の操作は26要素以下で定数）
- **本人の解法との比較**: 想定解と同じ方針
- **別解**: 箱に入れた順の `string` と、`(` ごとの「その時点の長さ」を積むスタックを持つ。`)` では記録した長さまで末尾を削る

### 学んだこと
- [C++コンテナ std::stack](https://qiita.com/mkimura81/items/df769668937b6cff7c06): `push` で積み、`top` で一番上を参照し、`pop` で取り除く。`empty` と `size` で状態を調べる
  - コードでは `stackstr` の `push` / `top` / `pop` / `size` に対応。空かどうかの判定は `size() > 0` より `!empty()` が意図が明確
- [競プロのための標準 C++「std::set」](https://zenn.dev/reputeless/books/standard-cpp-for-competitive-programming/viewer/set): 本文を取得できなかったため、要約していません
  - 参考（ページ本文ではなく一般的な仕様）: `set` の `insert` は `pair<iterator, bool>` を返し、`second` が `false` なら挿入済み。コードの `!box.insert(S[i]).second` はこれを使った重複判定

### 過去ノートとの照合
- **stack を使う括弧列の処理は、記録上は初出**。`review: true` を勧めます
- 大分類の「データ構造」「シミュレーション」は既習です（自力AC）
  - `practice/ABC/446/C`
  - `practice/ABC/459/C`
  - `practice/ABC/343/D`
