// contestKind.ts のテスト
//   npm test
import * as assert from "node:assert/strict";
import { describe, it } from "node:test";
import { practiceTaskOf } from "../contestKind.js";

describe("practiceTaskOf", () => {
  it("contest/ の解答から過去問のコンテストID・ラベル・置き場所を作る", () => {
    assert.deepEqual(practiceTaskOf("contest/ABC/486/D.cpp"), {
      contestId: "abc486",
      label: "D",
      dir: "practice/ABC/486/D",
    });
    assert.deepEqual(practiceTaskOf("contest/ARC/042/a.cpp"), {
      contestId: "arc042",
      label: "A",
      dir: "practice/ARC/042/A",
    });
  });

  it("補助ファイル・practice/・他の形は対象外", () => {
    assert.equal(practiceTaskOf("contest/ABC/486/D.brute.cpp"), undefined);
    assert.equal(practiceTaskOf("practice/ABC/486/D/main.cpp"), undefined);
    assert.equal(practiceTaskOf("contest/HHKB2020/A.cpp"), undefined);
    assert.equal(practiceTaskOf("contest/ABC/486/-x.cpp"), undefined);
  });
});
