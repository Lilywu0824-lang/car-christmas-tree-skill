#!/usr/bin/env python3
"""Serve a static site on localhost (Python 3.9+); --lan opts into LAN access."""
import argparse, functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote,urlsplit
class Handler(SimpleHTTPRequestHandler):
    extensions_map={**SimpleHTTPRequestHandler.extensions_map,'.wasm':'application/wasm','.tflite':'application/octet-stream','.data':'application/octet-stream'}
    def allowed(self):
        root=Path(self.directory).resolve();target=Path(self.translate_path(self.path)).resolve()
        if target!=root and root not in target.parents:self.send_error(403);return False
        rel=target.relative_to(root)
        if any(part.startswith('.') for part in rel.parts) or any(part in {'node_modules','__pycache__'} for part in rel.parts) or target.suffix in {'.key','.pem'}:
            self.send_error(403);return False
        return True
    def do_GET(self):
        if self.allowed():super().do_GET()
    def do_HEAD(self):
        if self.allowed():super().do_HEAD()
    def list_directory(self,path):self.send_error(403);return None
    def end_headers(self):
        self.send_header('Cache-Control','no-store');self.send_header('Permissions-Policy','camera=(self), microphone=()');super().end_headers()
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('site',type=Path);p.add_argument('--port',type=int,default=8000);p.add_argument('--lan',action='store_true');a=p.parse_args()
    root=a.site.resolve()
    if not (root/'index.html').is_file():p.error('Site must contain index.html')
    server=ThreadingHTTPServer(('0.0.0.0' if a.lan else '127.0.0.1',a.port),functools.partial(Handler,directory=str(root)))
    print('http://localhost:'+str(server.server_port)+'/',flush=True)
    if a.lan:print('LAN enabled. Other devices must use this computer\'s actual LAN IP; camera requires HTTPS or local localhost.',flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
if __name__=='__main__':main()
