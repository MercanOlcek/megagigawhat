"""Vercel WSGI entrypoint and local Streamlit launcher."""

from pathlib import Path
from urllib.parse import parse_qs

from transfer import transfer_suresi

ROOT = Path(__file__).parent
PAGE = (ROOT / "calculator.html").read_text(encoding="utf-8").replace(
    "{{style}}", (ROOT / "style.css").read_text(encoding="utf-8")
).replace("{{duration}}", transfer_suresi(1, 100))


def app(environ, start_response):
    path = environ["PATH_INFO"]
    status = "200 OK"
    content_type = "text/plain"
    if path == "/":
        content_type = "text/html"
        body = PAGE
    elif path == "/sure":
        try:
            params = parse_qs(environ["QUERY_STRING"], max_num_fields=2)
            body = transfer_suresi(float(params["tb"][0]), float(params["mbit"][0]))
        except (KeyError, ValueError, OverflowError):
            status = "400 Bad Request"
            body = "Geçerli bir boyut ve sıfırdan büyük bir hız girin."
    else:
        status, body = "404 Not Found", "Sayfa bulunamadı."

    data = body.encode("utf-8")
    start_response(status, [
        ("Content-Type", f"{content_type}; charset=utf-8"),
        ("Content-Length", str(len(data))),
    ])
    return [data]


if __name__ == "__main__":
    from streamlit_ui import main

    main()
