/** scripts/cases --json が出す結果 */
export type CasesResult =
  | {
      readonly type: "cases";
      readonly batch: number;
      /** gen.py に反映できていない制約 */
      readonly notes: readonly string[];
      readonly saved: string;
      readonly stopped: boolean;
      readonly cases: readonly {
        readonly name: string;
        readonly verdict: "RUN" | "RE" | "TLE";
        readonly input: string;
        readonly actual: string;
        readonly stderr: string;
        readonly timeMs: number;
      }[];
    }
  | { readonly type: "error"; readonly message: string; readonly detail?: string };

/** 結果の JSON を読む。scripts/cases が途中で落ちたとき（JSON が無いとき）は undefined */
export const parseCases = (stdout: string): CasesResult | undefined => {
  try {
    const v: unknown = JSON.parse(stdout);
    const ok = typeof v === "object" && v !== null && "type" in v && (v.type === "cases" || v.type === "error");
    // scripts/cases が出す形をそのまま信じる（同じリポジトリ内のスクリプト）
    return ok ? (v as CasesResult) : undefined;
  } catch {
    return undefined;
  }
};
