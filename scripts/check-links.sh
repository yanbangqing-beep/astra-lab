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

UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/131.0 Safari/537.36'
total=0; bad=0; skipped=0
while IFS= read -r u; do
  [ -z "$u" ] && continue
  total=$((total+1))
  code=$(curl -s -o /dev/null -w '%{http_code}' -m 25 -L -A "$UA" "$u" || echo 000)
  code=${code:0:3}
  case "$code" in
    2*|3*) ;;
    # 403/429/000 多半是反爬或限流，不是链接死了；单独记一行，不算失效，
    # 否则每周的 CI 会被 VentureBeat 这类站点反复误报开 issue。
    403|429|503) skipped=$((skipped+1)); printf '跳过(%s)\t%s\n' "$code" "$u" ;;
    *)
      # 000 是连接层失败（DNS/TLS/超时），偶发，重试一次再判死
      if [ "$code" = "000" ]; then
        sleep 2
        code=$(curl -s -o /dev/null -w '%{http_code}' -m 25 -L -A "$UA" "$u" || echo 000)
        case "$code" in 2*|3*) continue ;; esac
      fi
      bad=$((bad+1)); printf '%s\t%s\n' "$code" "$u" ;;
  esac
done <<< "$urls"

printf '\n检查 %d 条，失效 %d 条，跳过 %d 条（反爬/限流）\n' "$total" "$bad" "$skipped"
[ "$STRICT" = 1 ] && [ "$bad" -gt 0 ] && exit 1
exit 0
