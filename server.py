"""Localhost HTTP server for the Tamil TinyASR Speech-to-Text app.

Serves static files from this directory with Cross-Origin-Opener-Policy (COOP)
and Cross-Origin-Embedder-Policy (COEP) headers enabled so multi-threaded
WebAssembly (SharedArrayBuffer) works directly on localhost.
"""

import http.server
import os
import socketserver
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
DEFAULT_PORT = int(os.environ.get("PORT", "8765"))


class COOPCOEPHolder(http.server.SimpleHTTPRequestHandler):
    """HTTP handler that adds COOP/COEP headers and proper WASM MIME types."""

    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".wasm": "application/wasm",
        ".js": "application/javascript; charset=utf-8",
        ".mjs": "application/javascript; charset=utf-8",
        ".html": "text/html; charset=utf-8",
        ".json": "application/json; charset=utf-8",
        ".gz": "application/octet-stream",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT_DIR), **kwargs)

    def end_headers(self):
        # Required for SharedArrayBuffer / multi-threaded WebAssembly
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def do_GET(self):
        if self.path == "/api/health":
            body = b'{"status":"ok","model":"TelegramMessenger/TinyASR","language":"ta"}'
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def log_message(self, format, *args):
        sys.stderr.write(f"[tamil-stt] {self.address_string()} - {format % args}\n")


class ThreadingHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PORT
    server = ThreadingHTTPServer(("127.0.0.1", port), COOPCOEPHolder)
    print(f"Tamil TinyASR STT running at http://localhost:{port}")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        server.shutdown()


if __name__ == "__main__":
    main()
