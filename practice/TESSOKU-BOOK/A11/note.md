---
status: 解説AC              # 本番AC / 自力AC / 解説AC / 未AC
tags: [二分探索, 実装] # 大分類と具体的な手法を両方（例: [DP, 桁DP]）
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
l,rの置き方やmの位置を考える

<!-- Claude の添削・解説を貼るときはこの下に「## Claude による添削・解説（AI生成）」の節を足す -->

## Claude による添削・解説（AI生成）
<!-- 2026-12-25 Claude が生成。AI 生成の節より上は本人が書いている -->
対象: [main.cpp](main.cpp)

### 判定
正しい解答です。`scripts/test` は 2 / 2 AC でした。

### 添削
正当性、オーバーフロー、計算量に指摘はありません。

- 境界: `l <= r`、`r = m - 1`、`l = m + 1` の組み合わせが閉区間 `[l, r]` として一貫しています。N=1 や、X が先頭・末尾にある場合も見つかります
- オーバーフロー: `l + r` は 2×10^5 未満なので `int` で足ります
- 見つからない場合は何も出力せず終了しますが、制約で X は必ず A に含まれるので問題ありません

任意の簡略化として、STL を使えば探索部分は次のように書けます。二分探索の練習が目的の問題なので、今の手書きのままで十分です。

```cpp
cout << ranges::lower_bound(A, x) - A.begin() + 1 << '\n';
```

### 解説
- **着眼点**: A が昇順なので、中央の値と X を比べるだけで候補を半分に絞れます
- **想定解**: 二分探索です。探索は O(log N)、入力の読み込みを含めた全体は O(N) です
- **本人の解法との比較**: 想定解と同じです
- **別解**: 先頭から順に調べる O(N) の全探索でも制約には間に合います

### 過去ノートとの照合
二分探索は記録上、初出ではありません。自力ACが1件、解説ACが3件です。

| ノート | status |
|---|---|
| `practice/TYPICAL90/007/note.md`（https://atcoder.jp/contests/typical90/tasks/typical90_g ） | 自力AC |
| `practice/ABC/457/D/note.md`（https://atcoder.jp/contests/abc457/tasks/abc457_d ） | 解説AC |
| `practice/ABC/482/C/note.md`（https://atcoder.jp/contests/abc482/tasks/abc482_c ） | 解説AC |
| `practice/ABC/489/C/note.md`（https://atcoder.jp/contests/abc489/tasks/abc489_c ） | 解説AC |

自力ACが少ないので、二分探索全体が定着しているとまでは言えません。ただし今回の基本形は正しく書けているため、この問題は `review: false` を提案します。復習するなら、上の解説ACの3問を優先するのがおすすめです。
