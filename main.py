"""Serve the explainer pages in site/ on $PORT (used for the hosted demo)."""
import functools
import http.server
import os
import socketserver

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
PORT = int(os.environ.get("PORT", "8000"))

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=SITE)
socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("0.0.0.0", PORT), handler) as server:
    print(f"Serving {SITE} on port {PORT}", flush=True)
    server.serve_forever()
