from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime, timezone
import os

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health':
            body = b'OK'
            content_type = 'text/plain'
        elif self.path == '/':
            body = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Docker Test App</title><style>body{{font-family:system-ui;background:#eef4fb;display:grid;place-items:center;min-height:100vh;margin:0;color:#17385d}}main{{background:white;padding:3rem;border-radius:18px;box-shadow:0 8px 30px #17385d20;text-align:center;max-width:420px;margin:1rem}}h1{{margin-top:0}}button{{background:#1464a5;color:white;border:0;border-radius:8px;padding:12px 20px;cursor:pointer}}#status{{margin-top:1rem}}</style></head><body><main><h1>Docker Test App</h1><p>Success! This web app is running inside a Docker container.</p><button onclick="document.getElementById('status').textContent='Button works! ✅'">Test button</button><p id="status">Ready to test.</p><small>Server time (UTC): {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}</small></main></body></html>'''.encode()
            content_type = 'text/html; charset=utf-8'
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(('0.0.0.0', int(os.getenv('PORT', '8080'))), Handler).serve_forever()
