"""List the channels connected to your workspace."""

from common import client

for c in client.channels_list():
    print(f"{c['id']}  {c['provider']:<12} {c['name']}  [{c['status']}]")
