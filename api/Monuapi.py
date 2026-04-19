from http.server import BaseHTTPRequestHandler
import json
import requests
from urllib.parse import urlparse, parse_qs

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        number = query.get('num', [None])[0]

        if not number:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b'Number required')
            return

        try:
            url = f"https://exploits-api.site/anish/api.php?key=number&num={number}"
            response = requests.get(url)
            data = response.json()

            result = {
                "owner": "Monu API",
                "data": data
            }

            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(result).encode())

        except Exception as e:
            self.send_response(500)
            self.end_headers()
            self.wfile.write(str(e).encode())
