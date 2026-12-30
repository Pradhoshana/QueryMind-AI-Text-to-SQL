
"""QueryMind AI - Windows desktop launcher."""

from threading import Thread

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
