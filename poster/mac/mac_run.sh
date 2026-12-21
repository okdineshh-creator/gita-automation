#!/bin/bash
# BhagavadGita Chronicles Mac poster. Run by launchd every 5 minutes. Uses no AI tokens and no Composio key.
# Reads the queue from GitHub and schedules finished Shorts on YouTube with Dinesh's own Google sign-in
# (~/.gita_yt/token.json). YouTube publishes them itself at the slot. Keeps NO video on disk.
D="$HOME/.gita-poster"
# keep the poster script current (it lives in the repo); keep the old copy if the download fails or is broken
if curl -fsS -m 30 "https://raw.githubusercontent.com/okdineshh-creator/gita-automation/main/poster/yt_own.py?t=$(date +%s)" -o "$D/yt_own.py.new" 2>/dev/null \
   && "$D/venv/bin/python" -m py_compile "$D/yt_own.py.new" 2>/dev/null; then mv "$D/yt_own.py.new" "$D/yt_own.py"; else rm -f "$D/yt_own.py.new"; fi
# log stays small
[ -f "$D/poster.log" ] && [ "$(wc -c < "$D/poster.log")" -gt 500000 ] && tail -n 200 "$D/poster.log" > "$D/poster.log.tmp" && mv "$D/poster.log.tmp" "$D/poster.log"
export GITA_STATE_DIR="$D/state"
exec "$D/venv/bin/python" "$D/yt_own.py" "$@"
