#!/bin/bash
# BhagavadGita Chronicles Mac poster. Run by launchd every 5 minutes. Uses no AI tokens.
# Reads the queue from GitHub, posts due Shorts to YouTube/Instagram through Composio, keeps NO video on disk.
D="$HOME/.gita-poster"
[ -f "$D/config.env" ] && . "$D/config.env"
export COMPOSIO_API_KEY="$(security find-generic-password -a "$USER" -s gita-composio -w 2>/dev/null)"
[ -n "$COMPOSIO_API_KEY" ] || { echo "$(date) no Composio key in Keychain"; exit 1; }
# keep the poster script current (it lives in the repo); keep the old copy if the download fails or is broken
if curl -fsS -m 30 "https://raw.githubusercontent.com/okdineshh-creator/gita-automation/main/poster/post.py?t=$(date +%s)" -o "$D/post.py.new" 2>"$D/update.err" \
   && "$D/venv/bin/python" -c "import ast,sys; ast.parse(open(sys.argv[1]).read())" "$D/post.py.new" 2>>"$D/update.err"; then
  mv "$D/post.py.new" "$D/post.py"; echo "$(date '+%H:%M:%S') post.py updated"
else
  rm -f "$D/post.py.new"; echo "$(date '+%H:%M:%S') post.py update FAILED, using old copy: $(tail -n 2 "$D/update.err" | tr '\n' ' ')"
fi
# log stays small
[ -f "$D/poster.log" ] && [ "$(wc -c < "$D/poster.log")" -gt 500000 ] && tail -n 200 "$D/poster.log" > "$D/poster.log.tmp" && mv "$D/poster.log.tmp" "$D/poster.log"
export GITA_STATE_DIR="$D/state" NO_COMMIT=1 GITA_LATE_HOURS="${GITA_LATE_HOURS:-6}" POST_PLATFORMS="${POST_PLATFORMS:-youtube}"
if [ "$1" = "--dry-run" ]; then exec "$D/venv/bin/python" "$D/post.py" all --dry-run; fi
"$D/venv/bin/python" "$D/post.py" "${1:-all}"
