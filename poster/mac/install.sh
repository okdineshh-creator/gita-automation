#!/bin/bash
# One-time setup of the BhagavadGita Chronicles Mac poster (about 150 MB, no videos are ever stored).
# Run in Terminal:   bash -c "$(curl -fsSL https://raw.githubusercontent.com/okdineshh-creator/gita-automation/main/poster/mac/install.sh)"
# Later, to switch Instagram on:   INSTAGRAM=1 bash -c "$(curl -fsSL <same address>)"
set -e
D="$HOME/.gita-poster"; RAW="https://raw.githubusercontent.com/okdineshh-creator/gita-automation/main/poster"
mkdir -p "$D/state"
# the Composio library needs Python 3.11+; macOS ships an older one, so use uv to fetch Python 3.12 when needed
PY=""
for c in python3.12 python3.13 python3.11 python3; do
  if command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' 2>/dev/null; then PY="$c"; break; fi
done
if [ ! -x "$D/venv/bin/python" ]; then
  if [ -n "$PY" ]; then "$PY" -m venv "$D/venv"; else
    command -v uv >/dev/null 2>&1 || { curl -LsSf https://astral.sh/uv/install.sh | sh; export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"; }
    uv venv --python 3.12 "$D/venv"
  fi
fi
if command -v uv >/dev/null 2>&1; then uv pip install -q --python "$D/venv/bin/python" "composio==0.35.1"
else "$D/venv/bin/python" -m pip install -q --disable-pip-version-check "composio==0.35.1"; fi
curl -fsSL "$RAW/mac/mac_run.sh?t=$(date +%s)" -o "$D/mac_run.sh"; chmod +x "$D/mac_run.sh"
curl -fsSL "$RAW/post.py?t=$(date +%s)" -o "$D/post.py"
if ! security find-generic-password -a "$USER" -s gita-composio >/dev/null 2>&1; then
  printf "Paste your Composio API key (it stays hidden), then press Enter: "; read -rs KEY; echo
  [ -n "$KEY" ] || { echo "No key entered."; exit 1; }
  security add-generic-password -a "$USER" -s gita-composio -w "$KEY" -U
fi
if [ "${INSTAGRAM:-0}" = 1 ]; then echo 'POST_PLATFORMS=youtube,instagram' > "$D/config.env"
elif [ ! -f "$D/config.env" ]; then echo 'POST_PLATFORMS=youtube' > "$D/config.env"; fi
PL="$HOME/Library/LaunchAgents/com.gita.poster.plist"; mkdir -p "$HOME/Library/LaunchAgents"
cat > "$PL" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>com.gita.poster</string>
<key>ProgramArguments</key><array><string>/bin/bash</string><string>$D/mac_run.sh</string></array>
<key>StartInterval</key><integer>300</integer>
<key>RunAtLoad</key><true/>
<key>StandardOutPath</key><string>$D/poster.log</string>
<key>StandardErrorPath</key><string>$D/poster.log</string>
</dict></plist>
PLIST
launchctl bootout "gui/$(id -u)/com.gita.poster" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PL"
echo; echo "Check (nothing is posted by this check):"; "$D/mac_run.sh" --dry-run || echo "CHECK FAILED - send me the lines above"
echo; echo "Installed. It runs every 5 minutes while your Mac is awake. Log: $D/poster.log"
