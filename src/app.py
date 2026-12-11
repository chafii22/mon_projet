from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello DevSecOps - version3 - test test"


@app.after_request
def security_headers(response):

    response.headers["X-Frame-Options"] = "DENY"

    response.headers["X-Content-Type-Options"] = "nosniff"

    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "frame-ancestors 'none'; "
        "object-src 'none'; "
        "base-uri 'none'; "
        "form-action 'none'"
    )

    response.headers["Cache-Control"] = "no-cache"

    response.headers["Permissions-Policy"] = (
        "camera=(), microphone=(), geolocation=()"
    )

    response.headers["Cross-Origin-Embedder-Policy"] = (
        "require-corp"
    )

    response.headers["Cross-Origin-Opener-Policy"] = (
        "same-origin"
    )

    response.headers["Cross-Origin-Resource-Policy"] = "same-origin"

    return response
