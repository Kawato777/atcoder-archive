#!/usr/bin/env bash
# tools/vscode-atcoder（サイドバーの「インポート」「テスト」欄）をビルドして VS Code にインストールする
#   scripts/install-extension.sh               # ビルド + インストール
#   scripts/install-extension.sh --build-only  # .vsix を作るだけ（devcontainer の作成時に使う）
#   scripts/install-extension.sh --install-only # 作成済みの .vsix を入れるだけ
#   scripts/install-extension.sh --profile NAME # 指定した VS Code プロファイルに入れる（他のオプションと併用可）
# --profile が無ければ、プロファイル「Atcoder」（または「AtCoder」）に入れる。どちらも無ければ既定のプロファイルに入れる
set -euo pipefail

EXT_DIR="$(cd "$(dirname "$0")/../tools/vscode-atcoder" && pwd)"
VSIX="$EXT_DIR/atcoder-practice.vsix"
MODE="all"
PROFILE=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --build-only|--install-only) MODE="$1"; shift ;;
    --profile)
      [[ $# -ge 2 && -n "$2" ]] || { echo "エラー: --profile にはプロファイル名を指定してください" >&2; exit 1; }
      PROFILE="$2"; shift 2 ;;
    --profile=*)
      [[ -n "${1#--profile=}" ]] || { echo "エラー: --profile にはプロファイル名を指定してください" >&2; exit 1; }
      PROFILE="${1#--profile=}"; shift ;;
    *) echo "エラー: 不明なオプション: $1" >&2; exit 1 ;;
  esac
done

if [[ "$MODE" != "--install-only" ]]; then
  command -v npm >/dev/null || { echo "エラー: npm がありません。Node.js をインストールしてください" >&2; exit 1; }
  (
    cd "$EXT_DIR"
    npm ci --no-audit --no-fund
    npm run compile
    npm run package
  )
fi

[[ "$MODE" == "--build-only" ]] && exit 0
[[ -f "$VSIX" ]] || { echo "エラー: $VSIX がありません。先に --build-only で作成してください" >&2; exit 1; }

if ! command -v code >/dev/null; then
  echo "code コマンドが見つかりません。VS Code の拡張機能ビューの「…」→「VSIX からのインストール」で $VSIX を入れてください" >&2
  exit 1
fi

# install_to [プロファイル名]: 名前が無ければ既定のプロファイル。
# そのプロファイルが無いときだけ 2 を返す。ほかの失敗では、code の終了コードのままスクリプトを終える。
# code は存在しないプロファイルを新しく作らず、「Profile '...' not found.」と出して失敗する（大文字と小文字は区別される）
install_to() {
  local name="${1:-}" output code=0
  if [[ -n "$name" ]]; then
    output="$(code --install-extension "$VSIX" --force --profile "$name" 2>&1)" || code=$?
  else
    output="$(code --install-extension "$VSIX" --force 2>&1)" || code=$?
  fi
  if [[ -n "$name" && $code -ne 0 && "$output" == *"Profile '$name' not found"* ]]; then
    return 2
  fi
  printf '%s\n' "$output"
  if [[ $code -ne 0 ]]; then
    echo "エラー: 拡張をインストールできませんでした（${name:-既定}のプロファイル）" >&2
    exit "$code"
  fi
  # devcontainer の中の code は --profile を無視して、開いているウィンドウに入れる
  if [[ -z "$name" || "$output" == *"Ignoring option 'profile'"* ]]; then
    INSTALLED_TO="既定のプロファイル"
  else
    INSTALLED_TO="プロファイル「${name}」"
  fi
}

INSTALLED_TO=""
if [[ -n "$PROFILE" ]]; then
  install_to "$PROFILE" || { echo "エラー: プロファイル「${PROFILE}」がありません" >&2; exit 1; }
else
  install_to "Atcoder" || install_to "AtCoder" || install_to
fi
echo "インストールしました: ${INSTALLED_TO}。VS Code で「Developer: Reload Window」を実行すると左端に AtCoder アイコンが出ます"
