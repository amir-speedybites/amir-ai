#!/usr/bin/env python3
"""Amir AI — chhota static server (Railway ke liye).

PORT env par sunta hai (Railway khud deta hai, warna 8080).
manifest.webmanifest ke liye sahi MIME type zaroori hai, is liye
SimpleHTTPRequestHandler ka extensions_map extend kiya gaya hai.
"""
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("PORT", "8080"))

class Handler(SimpleHTTPRequestHandler):
    extensions_map = {
        **SimpleHTTPRequestHandler.extensions_map,
        ".webmanifest": "application/manifest+json",
        ".js": "text/javascript",
        ".html": "text/html; charset=utf-8",
    }

    def log_message(self, fmt, *args):  # quiet
        pass

if __name__ == "__main__":
    srv = ThreadingHTTPServer(("0.0.0.0", PORT), partial(Handler, directory=HERE))
    print(f"Amir AI serving {HERE} on port {PORT}", flush=True)
    srv.serve_forever()
