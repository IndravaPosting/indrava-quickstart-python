"""Offline check: the scripts import and the SDK builds the request we expect."""

import io
import json
import unittest

from indrava import Client


class Smoke(unittest.TestCase):
    def test_client_calls_channels_list(self):
        seen = {}

        class R(io.BytesIO):
            def __enter__(self): return self
            def __exit__(self, *a): pass

        def opener(request, timeout):
            seen["url"] = request.full_url
            seen["auth"] = request.get_header("Authorization")
            return R(json.dumps([]).encode())

        Client("k", opener=opener).channels_list()
        self.assertTrue(seen["url"].endswith("/api/v1/channels"))
        self.assertEqual(seen["auth"], "Bearer k")


if __name__ == "__main__":
    unittest.main()
