import http.server
import socketserver
import json
import os
import sys
import webbrowser

PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

latest_state = {
    "mode": "standard",
    "level": 1,
    "playerName": "สตางค์ ณัฐพล",
    "chance": 5,
    "targetText": "0-99",
    "statusColor": "purple",
    "clueText": "",
    "historyList": [],
    "jackpotPrize": "Gp500,000",
    "timer": {
        "visible": False,
        "duration": 60,
        "remaining": 60,
        "running": False
    }
}

class GameHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_GET(self):
        global latest_state
        if self.path == '/api/state':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(latest_state).encode('utf-8'))
        else:
            super().do_GET()

    def do_POST(self):
        global latest_state
        if self.path == '/api/state':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            try:
                data = json.loads(body.decode('utf-8'))
                latest_state = data
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(b'{"status":"ok"}')
            except Exception as e:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(str(e).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

def run():
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), GameHandler) as httpd:
        print(f"==================================================")
        print(f"  POSSIBILITY GAME SERVER STARTED")
        print(f"  - Control Panel: http://localhost:{PORT}/control.html")
        print(f"  - OBS Overlay:   http://localhost:{PORT}/overlay.html")
        print(f"==================================================")
        webbrowser.open(f"http://localhost:{PORT}/control.html")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")

if __name__ == '__main__':
    run()

