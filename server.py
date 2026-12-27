"""Agent-only API: no login, no JWT."""
import os, threading, uuid
from flask import Flask, Response, jsonify, request

from app.backend.config import Config
from app.backend.database import init_db_pool, init_schema, close_db, execute_query
from app.backend.models import ref_data
from app.backend.routes._sse import (push_sse_event, mark_session_done, init_sse_session,
                                     pop_sse_events, _safe_json)
from app.backend.routes._db_helpers import _store_shipment, _update_shipment_status
from app.worker.agents.intake_agent import IntakeAgent
from app.worker.agents.graph import AgentGraph
from app.worker.agents.precaution_agent import PrecautionAgent

app = Flask(__name__)
app.config.from_object(Config)
with app.app_context():
    init_schema(app)  # creates the database on a fresh install
    init_db_pool(app)
    execute_query("DELETE FROM news_cache")
    ref_data.load_all(execute_query)
app.teardown_appcontext(close_db)
precaution = PrecautionAgent(app.config)


def run_pipeline(session_id, query):
    with app.app_context():
        try:
            intake = IntakeAgent().run(query, session_id, structured_override={})
            for log in intake.get("logs", []):
                push_sse_event(session_id, "agent_log", log)
            shipment_id = _store_shipment(session_id, intake)
            graph = AgentGraph(session_id=session_id, push_event=push_sse_event,
                               config=app.config, db_execute=execute_query)
            push_sse_event(session_id, "result", graph.run(query, intake, shipment_id))
            _update_shipment_status(session_id, "completed")
        except Exception as e:
            app.logger.exception("pipeline failed")
            push_sse_event(session_id, "error", {"message": str(e)})
            _update_shipment_status(session_id, "failed")
        finally:
            mark_session_done(session_id)


@app.post("/analyze")
def analyze():
    query = (request.get_json(silent=True) or {}).get("query", "").strip()
    if not 5 <= len(query) <= 1000:
        return jsonify(error="query must be 5-1000 characters"), 400
    session_id = str(uuid.uuid4())
    init_sse_session(session_id)
    threading.Thread(target=run_pipeline, args=(session_id, query), daemon=True).start()
    return jsonify(session_id=session_id, stream_url=f"/stream/{session_id}")


@app.get("/stream/<session_id>")
def stream(session_id):
    def generate():
        import time
        after, start = 0, time.time()
        while time.time() - start < 180:
            for ev in pop_sse_events(session_id, after_id=after):
                after = max(after, ev.get("id", 0))
                if ev["type"] == "done":
                    yield "event: done\ndata: {}\n\n"
                    return
                yield f"event: {ev['type']}\ndata: {_safe_json(ev)}\n\n"
            yield ": heartbeat\n\n"
            time.sleep(0.25)
    return Response(generate(), mimetype="text/event-stream")


def _shipment_args():
    b = request.get_json(silent=True) or {}
    if not b.get("origin") or not b.get("destination"):
        return None, b
    return (b["origin"], b["destination"], b.get("cargo_type", "general"),
            b.get("session_id", "demo")), b


@app.post("/threat")
def threat():
    args, _ = _shipment_args()
    if not args:
        return jsonify(error="origin and destination required"), 400
    return jsonify(precaution.induce_threat(*args))


@app.post("/reroute")
def reroute():
    args, body = _shipment_args()
    if not args:
        return jsonify(error="origin and destination required"), 400
    return jsonify(precaution.get_reroutes(*args, body.get("threat")))


if __name__ == "__main__":
    app.run(port=int(os.getenv("PORT", "5000")), threaded=True)
