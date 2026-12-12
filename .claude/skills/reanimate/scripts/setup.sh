#!/usr/bin/env bash
# Installs the script dependencies once (bun) and checks that Chromium and ffmpeg are usable.
# Safe to re-run; it is a no-op when everything is already in place.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE"
if ! command -v bun >/dev/null; then echo "bun is required (https://bun.sh)"; exit 1; fi
if [ ! -d node_modules/playwright ] || [ ! -x node_modules/ffmpeg-static/ffmpeg ]; then
  bun install --silent
fi
if ! bun -e 'const {chromium}=await import("playwright"); const b=await chromium.launch(); await b.close(); console.log("chromium ok")' 2>/dev/null; then
  echo "Chromium missing for this Playwright version, installing it..."
  if ! bunx playwright install chromium; then
    # Local addition (luma-dashboard): when the download is blocked (e.g. a cloud
    # sandbox with a host allowlist), reuse a Chromium already in the browsers folder
    # by linking it under the revision this Playwright expects.
    BROWSERS="${PLAYWRIGHT_BROWSERS_PATH:-$HOME/.cache/ms-playwright}"
    for kind in chromium chromium_headless_shell; do
      want="$(bun -e "const {chromium}=await import('playwright'); console.log(chromium.executablePath())" | sed -E "s#^$BROWSERS/(chromium-[0-9]+)/.*#\1#")"
      [ "$kind" = chromium_headless_shell ] && want="${want/chromium-/chromium_headless_shell-}"
      have="$(ls -d "$BROWSERS/$kind"-[0-9]* 2>/dev/null | grep -v "/$want\$" | sort -V | tail -1 || true)"
      if [ -n "$have" ] && [ ! -e "$BROWSERS/$want" ]; then
        ln -sfn "$(basename "$have")" "$BROWSERS/$want" && echo "linked $want -> $(basename "$have")"
      fi
    done
    bun -e 'const {chromium}=await import("playwright"); const b=await chromium.launch(); await b.close(); console.log("chromium ok (existing build)")'
  fi
fi
node_modules/ffmpeg-static/ffmpeg -hide_banner -version | head -1
echo "ready: $HERE"
