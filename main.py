"""Granite Lantern - curling game entry point.
Run: python3 main.py  then open http://localhost:8080
Or simply open game/index.html in a desktop browser (fully offline).
"""
import http.server, functools, pathlib
if __name__ == "__main__":
    root = pathlib.Path(__file__).parent / "game"
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root))
    print("Granite Lantern at http://localhost:8080")
    http.server.HTTPServer(("127.0.0.1", 8080), handler).serve_forever()
