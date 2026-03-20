import http.server
import socketserver
import os

PORT = 8000
DIRECTORY = "webapp"

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

def serve():
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Serving WebApp at http://localhost:{PORT}")
        print("To use this in Telegram, you must use a public HTTPS URL (e.g., via ngrok).")
        print(f"Run: ngrok http {PORT}")
        httpd.serve_forever()

if __name__ == "__main__":
    serve()
