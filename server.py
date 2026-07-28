from __future__ import annotations

import http.server
import json
import os
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parent
UPSTREAM_COMMIT = "53be67ab8c47cc0d2168899e7481bc04839c4c81"


class CapsuleHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self) -> None:
        path = urlsplit(self.path).path
        if path == "/health":
            self._json({"status": "ok"})
            return
        if path == "/__ato/state":
            required = ["index.html", "ato-demo.png", "src/sessions.js", "src/tools.js"]
            self._json(
                {
                    "app": "jspaint",
                    "upstream_commit": UPSTREAM_COMMIT,
                    "demo_asset": "ato-demo.png",
                    "assets_ready": all((ROOT / item).is_file() for item in required),
                    "external_integrations": False,
                    "runtime_downloads": False,
                }
            )
            return
        super().do_GET()

    def _json(self, payload: dict[str, object]) -> None:
        body = json.dumps(payload, separators=(",", ":")).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


port = int(os.environ.get("ATO_PORT", "8080"))
http.server.ThreadingHTTPServer(("0.0.0.0", port), CapsuleHandler).serve_forever()
