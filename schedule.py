"""Schedule a post for tomorrow. Usage: python schedule.py "Hello" [photo.jpg]"""

import mimetypes
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

from common import client

if len(sys.argv) < 2:
    sys.exit('Usage: python schedule.py "<text>" [media-file]')
text = sys.argv[1]

channels = [c for c in client.channels_list() if c["status"] == "active"]
if not channels:
    sys.exit("No active channel: connect one in the app first.")

media_ids = []
if len(sys.argv) > 2:
    path = Path(sys.argv[2])
    media = client.upload(
        path.read_bytes(),
        path.name,
        content_type=mimetypes.guess_type(path.name)[0] or "application/octet-stream",
    )
    media_ids = [media["id"]]

when = (datetime.now(UTC) + timedelta(days=1)).isoformat(timespec="seconds")
post = client.posts_save(
    {
        "action": "schedule",  # needs the posts:publish scope; use "draft" without it
        "scheduledAt": when,
        "parts": [{"text": text, "mediaIds": media_ids}],
        "targets": [{"channelId": channels[0]["id"]}],
    },
    headers={"Idempotency-Key": f"quickstart-{text[:40]}"},  # a retry returns the same post
)
print(f"Scheduled post {post['id']} on {channels[0]['name']} for {when}")
