# Vérification de secours sans Flask ni Docker.
# Les fonctions utilisées sont les mêmes que dans application.py.
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlsplit
from messages import hello_message, health_message

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == '/':
            status, message = 200, hello_message()
        elif path == '/health':
            status, message = 200, health_message()
        else:
            status, message = 404, 'Not found'
        data = message.encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', '5000'))
    print(f'Serveur HTTP local (sans Flask) : http://127.0.0.1:{port}', flush=True)
    HTTPServer(('127.0.0.1', port), Handler).serve_forever()
