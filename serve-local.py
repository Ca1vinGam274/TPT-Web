#!/usr/bin/env python3
"""Serve this folder locally with the headers required by the WASM build."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import mimetypes

ROOT = Path(__file__).resolve().parent
HOST = "127.0.0.1"
PORT = 8000
mimetypes.add_type("application/wasm", ".wasm")

class IsolatedHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

handler = partial(IsolatedHandler, directory=str(ROOT))
server = ThreadingHTTPServer((HOST, PORT), handler)
print(f"Serving Powder 400 at http://{HOST}:{PORT}")
print("Press Ctrl+C to stop.")
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
finally:
    server.server_close()
