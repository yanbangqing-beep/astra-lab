#!/usr/bin/env bash
# 扫描仓库内 Markdown 的外链，报告失效（只读，不改文件）
# 用法: ./scripts/check-links.sh [--strict]
#   --strict  有失效链接时以退出码 1 结束
set -uo pipefail
cd "$(dirname "$0")/.." || exit 2

STRICT=0
[ "${1:-}" = "--strict" ] && STRICT=1

# 这些站点有反爬/登录墙，403 属预期，跳过
SKIP='x\.com|twitter\.com|reddit\.com|play\.liyue\.io'

urls=$(grep -rhoE 'https?://[^][()<>"'"'"' ]+' --include='*.md' . \
  | sed -E 's/[.,;:]+$//' | grep -vE "$SKIP" | sort -u)

total=0; bad=0
while IFS= read -r u; do
  [ -z "$u" ] && continue
  total=$((total+1))
  code=$(curl -s -o /dev/null -w '%{http_code}' -m 25 -L -A \
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131.0 Safari/537.36' "$u" || echo 000)
  case "$code" in
    2*|3*) ;;
    *) bad=$((bad+1)); printf '%s\t%s\n' "$code" "$u" ;;
  esac
done <<< "$urls"

printf '\n检查 %d 条，失效 %d 条\n' "$total" "$bad"
[ "$STRICT" = 1 ] && [ "$bad" -gt 0 ] && exit 1
exit 0
