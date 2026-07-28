from __future__ import annotations

import json
import sys
import urllib.request


base_url = sys.argv[1].rstrip("/")
with urllib.request.urlopen(f"{base_url}/__ato/state", timeout=5) as response:
    state = json.load(response)

assert state["app"] == "jspaint"
assert state["upstream_commit"] == "53be67ab8c47cc0d2168899e7481bc04839c4c81"
assert state["demo_asset"] == "ato-demo.png"
assert state["assets_ready"] is True
assert state["external_integrations"] is False
assert state["runtime_downloads"] is False
