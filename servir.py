"""Abre The Joker Magazine como PWA real en tu navegador.

Uso:  python servir.py
Luego se abre http://localhost:8341 . Desde ahi puedes instalarla (boton "Install app"
o el icono de instalar en la barra de direcciones de Chrome/Edge).
Para verla en tu movil (misma red Wi-Fi), abre http://<IP-de-tu-PC>:8341
Ctrl+C para cerrar.
"""
import functools, http.server, os, socket, webbrowser

PORT = 8341
HERE = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".webmanifest": "application/manifest+json", ".js": "text/javascript", ".svg": "image/svg+xml"}
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()
    def log_message(self, *a):
        pass

def lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(("8.8.8.8", 80)); ip = s.getsockname()[0]; s.close(); return ip
    except OSError:
        return "tu-ip"

if __name__ == "__main__":
    srv = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), functools.partial(Handler, directory=HERE))
    print(f"The Joker Magazine en http://localhost:{PORT}  (movil: http://{lan_ip()}:{PORT})  · Ctrl+C para salir")
    webbrowser.open(f"http://localhost:{PORT}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nTelon cerrado. Hasta manana.")
