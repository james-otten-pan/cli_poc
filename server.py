from http.server import HTTPServer, BaseHTTPRequestHandler

class Always200Handler(BaseHTTPRequestHandler):
    def handle_request(self):
        # Send the 200 OK response status
        self.send_response(200)

        # Set mandatory headers
        self.send_header('Content-type', 'application/json')
        self.end_headers()

        # Send a simple response body
        self.wfile.write(b'{"data":[{"status":"active","slug":"lol"}]}')

    # Override standard methods to use the same logic
    def do_GET(self):
        self.handle_request()

    def do_POST(self):
        self.handle_request()

if __name__ == '__main__':
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, Always200Handler)
    print("Server running on port 8000... (Always returning 200)")
    httpd.serve_forever()
