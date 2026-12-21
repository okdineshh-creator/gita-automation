Mac poster for BhagavadGita Chronicles (no AI tokens, no Composio key, no stored videos)
- install.sh   one-time setup (python env, launchd job every 5 min). Needs the Google sign-in at ~/.gita_yt/token.json
- mac_run.sh   what launchd runs; refreshes yt_own.py from the repo, then runs it
- Reads queue/queue.json from GitHub and schedules approved + checked Shorts on YouTube. State: ~/.gita-poster/state/yt_own.json
Log:   ~/.gita-poster/poster.log
Stop:  launchctl bootout gui/$(id -u)/com.gita.poster
