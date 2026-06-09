#!/usr/bin/env python3
"""
Servidor local para el proyecto de aperturas de ajedrez.
Ejecuta este archivo y luego abre Chrome en: http://localhost:8000
"""
import http.server
import socketserver
import webbrowser
import os

PORT = 8000

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Headers necesarios para Stockfish WASM
        self.send_header('Cross-Origin-Opener-Policy', 'same-origin')
        self.send_header('Cross-Origin-Embedder-Policy', 'require-corp')
        super().end_headers()
    
    def log_message(self, format, *args):
        pass  # Silenciar logs del servidor

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("=" * 45)
print("  Servidor de Aperturas de Ajedrez")
print("=" * 45)
print(f"  Abriendo en: http://localhost:{PORT}")
print(f"  Para cerrar: presiona Ctrl+C")
print("=" * 45)

webbrowser.open(f'http://localhost:{PORT}/ajedrez.html')

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor cerrado.")
