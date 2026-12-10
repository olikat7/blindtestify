"""
Petit serveur local pour l'appli web Blind Test.

Sert index.html sur http://127.0.0.1:8080/ (et sur /callback, l'adresse de
retour déjà déclarée dans l'app Spotify). Aucune dépendance à installer.

    python serveur.py
"""

import http.server
import os
import webbrowser
from functools import partial

HOST, PORT = "127.0.0.1", 8080
DIR = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/callback", "/index.html"):
            self.path = "/index.html"
            return super().do_GET()
        self.send_error(404)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args):
        pass  # console silencieuse


if __name__ == "__main__":
    server = http.server.ThreadingHTTPServer((HOST, PORT), partial(Handler, directory=DIR))
    url = f"http://{HOST}:{PORT}/"
    print(f"Blind Test disponible sur {url}  (Ctrl+C pour arrêter)")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nArrêt.")
