# gita-automation (private)

Posting engine for BhagavadGita Chronicles (YouTube + Instagram).

- `queue/queue.json` — items to post (filled by the main chat). Only items with `"approved": true` AND `"checked": true` are ever posted.
- `queue/posted.json` — log of what was posted (never edit by hand unless fixing a mistake).
- Live posting now: Claude scheduled tasks via Composio MCP (see plan/POST_TASK_PROMPT.md in the main chat).
- `poster/post.py` + `.github/workflows/post.yml` — GitHub Actions poster, DORMANT until the `COMPOSIO_API_KEY` secret exists.

Queue item:
```json
{"id": "g0012", "slot_ist": "2026-12-08T07:30", "drive_file_id": "<okdineshh Drive file id>",
 "yt_title": "...", "yt_description": "...", "yt_tags": ["BhagavadGita", "Gita"],
 "ig_caption": "...", "approved": true, "checked": true, "sha256": "optional"}
```
