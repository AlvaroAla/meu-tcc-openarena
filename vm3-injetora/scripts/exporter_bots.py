from http.server import BaseHTTPRequestHandler, HTTPServer
import os

class MetricsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/metrics':
            content = "# TYPE openarena_bots_ativos gauge\nopenarena_bots_ativos 0\n"
            if os.path.exists('/tmp/bots.prom'):
                with open('/tmp/bots.prom', 'r') as f:
                    content = f.read()
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain; version=0.0.4')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass

if __name__ == '__main__':
    HTTPServer(('0.0.0.0', 9101), MetricsHandler).serve_forever()
