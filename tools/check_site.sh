#!/usr/bin/env bash
# Guard for a PUBLIC repo: only web files allowed, and nothing that looks like a secret.
set -euo pipefail
fail=0
# 1. Allowed file types only
while IFS= read -r f; do
  case "$f" in
    *.html|*.css|*.png|*.jpg|*.jpeg|*.svg|*.webp|*.ico|*.txt|*.xml|*.webmanifest|CNAME|README.md|.gitignore) ;;
    .github/workflows/*.yml|tools/check_site.sh) ;;
    *) echo "NOT ALLOWED in this public repo: $f"; fail=1 ;;
  esac
done < <(git ls-files)
# 2. Nothing that looks like a key, token or password
pat='(sk_(live|test)_[A-Za-z0-9]{10,}|rk_live_|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_|xox[abp]-|-----BEGIN [A-Z ]*PRIVATE KEY|AIza[0-9A-Za-z_-]{30,}|api[_-]?key\s*[:=]\s*["'"'"'][^"'"'"']{12,}|password\s*[:=]\s*["'"'"'][^"'"'"']+)'
if git ls-files -z -- . ":!tools/check_site.sh" | xargs -0 grep -nIEi "$pat" -- 2>/dev/null; then
  echo "Something above looks like a secret. Remove it before pushing."; fail=1
fi
# 3. No file over 2 MB
while IFS= read -r f; do
  s=$(wc -c <"$f"); if [ "$s" -gt 2000000 ]; then echo "TOO LARGE (over 2 MB): $f"; fail=1; fi
done < <(git ls-files)
[ "$fail" -eq 0 ] && echo "Site check passed." || { echo "Site check FAILED."; exit 1; }
