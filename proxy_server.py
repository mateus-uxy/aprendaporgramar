import http.server
import socketserver
import http.client
import json
import urllib.parse
import os

PORT = 8090
BACKEND_HOST = "127.0.0.1"
BACKEND_PORT = 8001 # Voltando ao original para funcionar com o domínio apontado

class UnifiedHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/api/"):
            self.proxy_request("GET")
        else:
            super().do_GET()

    def do_POST(self):
        if self.path.startswith("/api/"):
            self.proxy_request("POST")
        else:
            self.send_error(404)

    def do_PUT(self):
        if self.path.startswith("/api/"):
            self.proxy_request("PUT")
        else:
            self.send_error(404)

    def proxy_request(self, method):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length) if content_length > 0 else None
        
        target_path = self.path.replace("/api", "", 1)
        
        headers = {key: value for key, value in self.headers.items()}
        # Remove Host header para evitar conflitos no proxy
        headers.pop('Host', None)

        try:
            print(f"Proxying {method} {self.path} -> {BACKEND_HOST}:{BACKEND_PORT}{target_path}")
            conn = http.client.HTTPConnection(BACKEND_HOST, BACKEND_PORT, timeout=10)
            conn.request(method, target_path, body, headers)
            res = conn.getresponse()
            print(f"Response: {res.status} {res.reason}")
            
            self.send_response(res.status)
            for key, value in res.getheaders():
                self.send_header(key, value)
            self.end_headers()
            self.wfile.write(res.read())
            conn.close()
        except Exception as e:
            print(f"Proxy Error: {str(e)}")
            self.send_response(502)
            self.end_headers()
            self.wfile.write(f"Proxy Error: {str(e)}".encode())

print(f"============================================================")
print(f"   SERVIDOR UNIFICADO PYLEARN RODANDO NA PORTA {PORT}")
print(f"   Frontend: http://localhost:{PORT}")
print(f"   Proxying /api/ to: http://{BACKEND_HOST}:{BACKEND_PORT}")
print(f"============================================================")

os.chdir(os.path.dirname(os.path.abspath(__file__)))
if os.path.exists("frontend"):
    os.chdir("frontend")
    print(f"Servindo arquivos da pasta: {os.getcwd()}")

try:
    print(f"Tentando iniciar na porta {PORT}...")
    with socketserver.TCPServer(("0.0.0.0", PORT), UnifiedHandler) as httpd:
        print(f"============================================================")
        print(f"   SERVIDOR UNIFICADO PYLEARN RODANDO NA PORTA {PORT}")
        print(f"   Frontend: http://localhost:{PORT}")
        print(f"   Proxying /api/ to: http://{BACKEND_HOST}:{BACKEND_PORT}")
        print(f"============================================================")
        httpd.serve_forever()
except Exception as e:
    print(f"ERRO AO INICIAR SERVIDOR: {e}")
    import time
    time.sleep(10)
