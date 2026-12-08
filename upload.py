"""Add a file to the media library. Usage: python upload.py photo.jpg"""

import mimetypes
import sys
from pathlib import Path

from common import client

path = Path(sys.argv[1])
media = client.upload(
    path.read_bytes(),
    path.name,
    content_type=mimetypes.guess_type(path.name)[0] or "application/octet-stream",
)
print("Uploaded: media id", media["id"])
