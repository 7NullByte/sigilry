"""Local preview of the site and the API. Run: python tools/serve.py"""
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from api.badge import handler as Badge


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args):
        super().__init__(*args, directory=str(ROOT))

    def do_GET(self):
        if self.path.startswith("/api/badge"):
            Badge.do_GET(self)
        else:
            super().do_GET()


print("http://localhost:8000")
ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
