"""Map dashboard for the agent API. Run: python web.py"""
from flask import jsonify, request, send_file
from server import app, precaution
from app.backend.routes._geocoder import geocode

# gpt-oss is a reasoning model: give the precaution agent room to finish its JSON
if precaution._groq:
    _create = precaution._groq.chat.completions.create

    def _roomy(**kw):
        kw["max_tokens"] = max(kw.get("max_tokens", 0) * 2, 1500)
        kw["extra_body"] = {"reasoning_effort": "low"}
        return _create(**kw)

    precaution._groq.chat.completions.create = _roomy

@app.get("/")
def home():
    return send_file("dashboard.html")


@app.get("/geo")
def geo():
    return jsonify(geocode(request.args.get("name", "")) or {})


if __name__ == "__main__":
    app.run(port=5000, threaded=True)
