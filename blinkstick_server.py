from http.server import HTTPServer, BaseHTTPRequestHandler
from blinkstick import blinkstick
import json



led = blinkstick.find_first()
if led is None:
    print("ERROR: No BlinkStick found! Is it plugged in?")
    exit(1)
print(f"Found BlinkStick: {led.get_serial()}")


class Handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self, *args):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length)) if length else {}
        path = self.path

        try:
            if path == "/on":
                color = body.get("color", "blue")
                led.set_color(name=color)
                msg = f"Light set to {color}"
            elif path == "/off":
                led.set_color(red=0, green=0, blue=0)
                msg = "Light off"
            elif path == "/pulse":
                color = body.get("color", "blue")
                led.pulse(name=color)
                msg = f"Pulsed {color}"
            else:
                self.send_response(404)
                self.end_headers()
                return

            self.send_response(200)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok", "message": msg}).encode())
        except Exception as e:
            self.send_response(500)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps({"error": str(e)}).encode())

    def log_message(self, format, *args):
        print(f"[BlinkStick] {args[0]}")

print("BlinkStick server on http://localhost:8934")
HTTPServer(("127.0.0.1", 8934), Handler).serve_forever()