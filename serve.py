#!/usr/bin/env python3
"""Serve ./build with the headers Godot web exports need (threads + SharedArrayBuffer).
Usage:  python3 serve.py [port]      then open http://localhost:8080
"""
import os, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

class Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map,
                      ".wasm": "application/wasm", ".pck": "application/octet-stream",
                      ".js": "application/javascript"}
    def end_headers(self):
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "credentialless")
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
missing = [f for f in ("index.wasm", "index.pck") if not os.path.exists(f)]
if missing:
    print("WARNING: missing from build/:", ", ".join(missing), "(see README.md)")
print(f"Serving build/ at http://localhost:{port}")
ThreadingHTTPServer(("", port), Handler).serve_forever()
