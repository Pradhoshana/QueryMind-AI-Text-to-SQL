
"""QueryMind AI - Windows desktop launcher."""

import os
import sys
from pathlib import Path
from threading import Thread

# Set the correct database and templates directory BEFORE importing app.
if getattr(sys, "frozen", False):
    # PyInstaller onedir: sales.db is inside _internal.
    BASE_DIR = Path(sys._MEIPASS)
else:
    # Normal Python development: project root.
    BASE_DIR = Path(__file__).resolve().parent

os.chdir(BASE_DIR)

import webview
from werkzeug.serving import make_server

from app import app

# Enable file downloads in the desktop application.
webview.settings["ALLOW_DOWNLOADS"] = True


def main():
    server = make_server(
        "127.0.0.1",
        0,
        app,
        threaded=True
    )

    server_thread = Thread(
        target=server.serve_forever,
        daemon=True
    )
    server_thread.start()

    url = f"http://127.0.0.1:{server.server_port}"

    try:
        webview.create_window(
            "QueryMind AI",
            url,
            width=1280,
            height=820,
            min_size=(900, 600)
        )

        webview.start()

    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
