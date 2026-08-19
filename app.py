#!/usr/bin/env python3
"""Magnetic Pulse - The pulse of magnetics & materials science."""

import time
from flask import Flask, render_template, request, jsonify, make_response
from db import get_db, init_db
from config import SECRET_KEY

app = Flask(__name__)
app.secret_key = SECRET_KEY

TOPICS = [
    {"slug": "altermagnetism",   "name": "Altermagnetism",      "icon": "⚡"},
    {"slug": "spintronics",      "name": "Spintronics",          "icon": "🔄"},
    {"slug": "quantum-materials","name": "Quantum Materials",    "icon": "🔬"},
    {"slug": "permanent-magnets","name": "Permanent Magnets",    "icon": "🧲"},
    {"slug": "soft-magnetics",   "name": "Soft Magnetics",       "icon": "〰️"},
    {"slug": "magnetic-devices", "name": "Magnetic Devices",     "icon": "📡"},
    {"slug": "research",         "name": "Research",             "icon": "📄"},
    {"slug": "industry",         "name": "Industry",             "icon": "🏭"},
]

with app.app_context():
    init_db()
    try:
        from seed_rss import seed_rss
        seed_rss()
    except Exception:
        pass


@app.route("/admin/refresh-feed")
def admin_refresh_feed():
    import os
    token = request.args.get("token", "")
    expected = os.environ.get("ADMIN_TOKEN", "")
    if not expected or token != expected:
        return jsonify({"error": "unauthorized"}), 403
    try:
        from seed_rss import seed_rss
        seed_rss()
        return jsonify({"ok": True, "message": "RSS feed refreshed"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def active_filter():
    return "(archived IS NULL OR archived = 0)"


@app.route("/")
def index():
    conn = get_db()
    articles = conn.execute(
        f"""SELECT * FROM content WHERE {active_filter()}
            ORDER BY published_at DESC LIMIT 60"""
    ).fetchall()

    # Poll
    poll = conn.execute("SELECT * FROM polls WHERE active=1 ORDER BY id DESC LIMIT 1").fetchone()
    poll_options = []
    poll_voted = False
    if poll:
        poll_options = conn.execute(
            "SELECT * FROM poll_options WHERE poll_id=? ORDER BY id", (poll["id"],)
        ).fetchall()
        voter_token = request.cookies.get("mp_voter")
        if voter_token:
            vote = conn.execute(
                "SELECT 1 FROM poll_votes WHERE poll_id=? AND voter_token=?",
                (poll["id"], voter_token)
            ).fetchone()
            poll_voted = vote is not None

    topic_counts = {}
    for t in TOPICS:
        c = conn.execute(
            f"SELECT COUNT(*) FROM content WHERE topic=? AND {active_filter()}", (t["slug"],)
        ).fetchone()[0]
        topic_counts[t["slug"]] = c

    conn.close()
    return render_template("index.html", articles=articles, topics=TOPICS,
                           topic_counts=topic_counts, poll=poll,
                           poll_options=poll_options, poll_voted=poll_voted)


@app.route("/topic/<slug>")
def topic(slug):
    conn = get_db()
    topic_info = next((t for t in TOPICS if t["slug"] == slug), None)
    if not topic_info:
        return "Topic not found", 404
    articles = conn.execute(
        f"""SELECT * FROM content WHERE topic=? AND {active_filter()}
            ORDER BY published_at DESC LIMIT 60""", (slug,)
    ).fetchall()
    conn.close()
    return render_template("topic.html", topic=topic_info, articles=articles, topics=TOPICS)


@app.route("/feed")
def feed():
    conn = get_db()
    articles = conn.execute(
        f"""SELECT * FROM content WHERE {active_filter()}
            ORDER BY published_at DESC LIMIT 100"""
    ).fetchall()
    conn.close()
    return render_template("feed.html", articles=articles, topics=TOPICS)


@app.route("/archive")
def archive():
    conn = get_db()
    articles = conn.execute(
        "SELECT * FROM content WHERE archived=1 ORDER BY published_at DESC LIMIT 200"
    ).fetchall()
    conn.close()
    return render_template("archive.html", articles=articles, topics=TOPICS)


@app.route("/futures")
def futures():
    conn = get_db()
    articles = conn.execute(
        "SELECT * FROM futures ORDER BY is_featured DESC, id DESC"
    ).fetchall()
    conn.close()
    return render_template("futures.html", articles=articles, topics=TOPICS)


@app.route("/futures/<slug>")
def futures_article(slug):
    conn = get_db()
    article = conn.execute(
        "SELECT * FROM futures WHERE slug=?", (slug,)
    ).fetchone()
    conn.close()
    if not article:
        return "Article not found", 404
    return render_template("futures_article.html", article=article, topics=TOPICS)


@app.route("/search")
def search():
    q = request.args.get("q", "").strip()
    results = []
    if q:
        conn = get_db()
        results = conn.execute(
            f"""SELECT * FROM content
                WHERE {active_filter()} AND (title LIKE ? OR description LIKE ?)
                ORDER BY published_at DESC LIMIT 40""",
            (f"%{q}%", f"%{q}%")
        ).fetchall()
        conn.close()
    return render_template("search.html", q=q, results=results, topics=TOPICS)


@app.route("/about")
def about():
    return render_template("about.html", topics=TOPICS)


@app.route("/api/poll/vote", methods=["POST"])
def poll_vote():
    data = request.get_json()
    poll_id = data.get("poll_id")
    option_id = data.get("option_id")
    voter_token = request.cookies.get("mp_voter") or str(time.time())

    conn = get_db()
    try:
        conn.execute(
            "INSERT INTO poll_votes (poll_id, voter_token, option_id) VALUES (?,?,?)",
            (poll_id, voter_token, option_id)
        )
        conn.execute(
            "UPDATE poll_options SET votes=votes+1 WHERE id=?", (option_id,)
        )
        conn.commit()
        options = conn.execute(
            "SELECT * FROM poll_options WHERE poll_id=?", (poll_id,)
        ).fetchall()
        total = sum(o["votes"] for o in options)
        results = [{"id": o["id"], "text": o["option_text"],
                    "votes": o["votes"],
                    "pct": round(o["votes"]/total*100) if total else 0}
                   for o in options]
        conn.close()
        resp = make_response(jsonify({"ok": True, "results": results}))
        resp.set_cookie("mp_voter", voter_token, max_age=365*86400)
        return resp
    except Exception:
        conn.close()
        return jsonify({"ok": False, "error": "Already voted"})


@app.template_filter("fromjson")
def fromjson_filter(s):
    import json
    try: return json.loads(s)
    except: return []


@app.template_filter("timeago")
def timeago_filter(ts):
    if not ts: return ""
    try: ts = int(ts)
    except: return ""
    diff = int(time.time()) - ts
    if diff < 3600:   return f"{diff//60}m ago"
    if diff < 86400:  return f"{diff//3600}h ago"
    return f"{diff//86400}d ago"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
