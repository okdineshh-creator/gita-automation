Mac poster for BhagavadGita Chronicles (no AI tokens, no stored videos)
- install.sh      one-time setup (python env, Keychain key, launchd job every 5 min)
- mac_run.sh      what launchd runs; refreshes post.py from the repo, reads queue/queue.json from GitHub
- state lives in ~/.gita-poster/state/posted.json (a few KB). Videos are streamed from the 'media' branch into
  Composio storage in memory and are never written to disk.
Stop:      launchctl bootout gui/$(id -u)/com.gita.poster
Remove:    stop it, then rm -rf ~/.gita-poster ~/Library/LaunchAgents/com.gita.poster.plist
           and  security delete-generic-password -a "$USER" -s gita-composio
Only items with approved=true and checked=true in queue/queue.json are ever posted.
