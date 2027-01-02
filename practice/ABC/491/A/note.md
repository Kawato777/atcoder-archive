---
status:  本番AC             # 本番AC / 自力AC / 解説AC / 未AC
tags: [実装, 文字列]  # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
time: O(1)            # 時間計算量 例: O(N log N)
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

## Claude による添削・解説（AI生成・本番）
<!-- 2027-01-02 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [contest/ABC/491/A.cpp](../../../../contest/ABC/491/A.cpp)

### 判定
正しい解答です。`scripts/test` はサンプル 3 件中 3 件 AC。

### 添削
指摘なし。

- 同点、`v1 < v2`、`v1 > v2` の3通りをすべて扱えている
- 得票数は 1 以上 100 以下なので `int` で足りる
- 末尾の改行はないが、AtCoder の判定には影響しない。習慣にするなら `<< '\n'` を付ける程度

### 解説
- **着眼点**: 得票数を比べて、多い方の名前を出力する。同数の場合だけ `DRAW` になる
- **想定解**: 条件分岐のみで、時間・空間とも O(1)（名前の長さは 10 以下）
- **本人の解法との比較**: 同じ方針で、これ以上簡潔にする必要はない

### 過去ノートとの照合
条件分岐と文字列の入出力は **既習** です。同じタグ（実装・文字列）の過去問は次のとおりです。

- `practice/ABC/486/A/note.md`（本番AC） https://atcoder.jp/contests/abc486/tasks/abc486_a
- `practice/ABC/488/A/note.md`（本番AC） https://atcoder.jp/contests/abc488/tasks/abc488_a
- `practice/ABS/PracticeA/note.md`（自力AC） https://atcoder.jp/contests/abs/tasks/practice_1
