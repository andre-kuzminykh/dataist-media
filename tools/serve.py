#!/usr/bin/env python3
"""Look at the built site in a browser.

    python tools/build.py && python tools/serve.py      # http://localhost:8000
    python tools/serve.py --port 8080 --root _site

The pages take their styles from /static/ (served on dataist.ai by the app,
not by this repository); requests for /static/ that are not in the folder
are fetched from https://dataist.ai and kept in .cache/static/."""
from __future__ import annotations

import argparse
import http.server
import os
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPSTREAM = "https://dataist.ai"


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path.startswith("/static/") and not os.path.exists(self.translate_path(path)):
            cache = os.path.join(ROOT, ".cache", path.lstrip("/"))
            if not os.path.exists(cache):
                os.makedirs(os.path.dirname(cache), exist_ok=True)
                try:
                    with urllib.request.urlopen(UPSTREAM + path, timeout=30) as r, open(cache, "wb") as f:
                        f.write(r.read())
                except Exception as e:  # noqa: BLE001
                    self.send_error(502, f"{UPSTREAM}{path}: {e}")
                    return
            self.send_response(200)
            self.send_header("Content-Type", self.guess_type(cache))
            self.end_headers()
            with open(cache, "rb") as f:
                self.wfile.write(f.read())
            return
        super().do_GET()

    def log_message(self, fmt, *args):
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(ROOT, "_site"))
    ap.add_argument("--port", type=int, default=8000)
    a = ap.parse_args()
    os.chdir(a.root)
    print(f"http://localhost:{a.port}/  ({a.root})")
    http.server.ThreadingHTTPServer(("", a.port), Handler).serve_forever()


if __name__ == "__main__":
    main()
