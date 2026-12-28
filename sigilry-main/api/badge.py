import os, sys
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlsplit

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from forge.render import badge
from forge.service import respond

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            kind, body, age = respond(urlsplit(self.path).query)
            status = 200
        except ValueError as error:
            # still an image, so a README shows what is wrong
            status, kind, age = 400, "image/svg+xml", 0
            body = badge({"label": "error", "message": str(error), "color": "red"})
        self.send_response(status)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Cache-Control", f"public, max-age={age}, s-maxage={age}")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'none'; img-src data:; style-src 'unsafe-inline'")
        self.end_headers()
        self.wfile.write(body.encode())
