// cases.ts のテスト
//   npm test
import * as assert from "node:assert/strict";
import { describe, it } from "node:test";
import { parseCases } from "../cases.js";

describe("parseCases", () => {
  it("結果とエラーの JSON を読む", () => {
    const ok = { type: "cases", batch: 1, notes: [], saved: "contest/ABC/490/C.cases.md", stopped: false, cases: [] };
    assert.deepEqual(parseCases(`${JSON.stringify(ok)}\n`), ok);
    assert.equal(parseCases('{"type":"error","message":"x"}')?.type, "error");
  });

  it("JSON でない出力（途中で落ちたとき）は undefined", () => {
    assert.equal(parseCases(""), undefined);
    assert.equal(parseCases("Traceback (most recent call last):"), undefined);
    assert.equal(parseCases('{"type":"pass"}'), undefined);
  });
});
