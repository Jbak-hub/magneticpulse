#!/usr/bin/env python3
"""Fetch magnetics & physics news from diverse RSS feeds."""

import time, re, html, json, sqlite3, os
import socket

# Dead feeds otherwise hang the gunicorn worker until it is aborted
socket.setdefaulttimeout(15)

try:
    import feedparser
except ImportError:
    feedparser = None

try:
    from config import DB_PATH
except ImportError:
    DB_PATH = os.environ.get("DB_PATH", "magneticpulse.db")

RSS_FEEDS = [
    # Physics & Materials News
    {"url": "https://phys.org/rss-feed/news/physics/",            "source_name": "Phys.org",           "topic": "research"},
    {"url": "https://physicsworld.com/rss/news/",                 "source_name": "Physics World",       "topic": "research"},
    {"url": "https://feeds.nature.com/nphys/rss/current",         "source_name": "Nature Physics",      "topic": "research"},
    {"url": "https://feeds.nature.com/natmaterials/rss/current",  "source_name": "Nature Materials",    "topic": "quantum-materials"},
    {"url": "https://sciencedaily.com/rss/matter_energy/physics.xml", "source_name": "Science Daily",  "topic": "research"},
    {"url": "https://feeds.arstechnica.com/arstechnica/science",  "source_name": "Ars Technica",        "topic": "research"},
    {"url": "https://news.mit.edu/rss/topic/physics-and-space",   "source_name": "MIT News",            "topic": "research"},

    # Magnetics & Spintronics
    {"url": "https://www.materialstoday.com/rss/",                "source_name": "Materials Today",     "topic": "quantum-materials"},
    {"url": "https://spectrum.ieee.org/feeds/topic/semiconductors-materials.rss", "source_name": "IEEE Spectrum", "topic": "spintronics"},

    # Industry
    {"url": "https://www.compoundsemiconductor.net/rss/news",     "source_name": "Compound Semiconductor", "topic": "industry"},
    {"url": "https://www.electronics-eetimes.com/feed/",          "source_name": "EE Times Europe",    "topic": "industry"},
]

MAGNETICS_KEYWORDS = [
    "magnet", "magnetic", "magnetism", "ferromagnet", "antiferromagnet",
    "altermagnet", "altermagnetism", "spintronics", "spin", "spintronic",
    "Hall effect", "anomalous Hall", "magnon", "magnonic", "ferrite",
    "superconductor", "superconductivity", "quantum material", "topological",
    "rare earth", "permanent magnet", "neodymium", "cobalt magnet",
    "MRI", "magnetic resonance", "magnetization", "Neel", "Curie",
    "exchange interaction", "spin-orbit", "MRAM", "magnetic memory",
    "electromagnet", "magnetometer", "flux", "permeability",
    "hard magnet", "soft magnet", "magnetic field", "tesla coil",
    "magnetic nanoparticle", "thin film magnet", "magneto",
]

PER_SOURCE_CAP = 15
SIMILARITY_THRESHOLD = 0.52

STOP_WORDS = {"a","an","the","and","or","but","in","on","at","to","for",
              "of","with","by","from","is","are","was","be","it","as","that","this"}

def title_tokens(title):
    words = re.findall(r"[a-z0-9]+", title.lower())
    return set(w for w in words if w not in STOP_WORDS and len(w) > 2)

def title_similarity(t1, t2):
    s1, s2 = title_tokens(t1), title_tokens(t2)
    if not s1 or not s2:
        return 0.0
    return len(s1 & s2) / len(s1 | s2)

def clean_text(s):
    if not s: return ""
    s = html.unescape(s)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def is_relevant(entry):
    text = (entry.get("title", "") + " " + entry.get("summary", "")).lower()
    return any(kw.lower() in text for kw in MAGNETICS_KEYWORDS)

def get_published_ts(entry):
    for field in ("published_parsed", "updated_parsed"):
        t = entry.get(field)
        if t:
            try: return int(time.mktime(t))
            except: pass
    return int(time.time())

def get_thumbnail(entry):
    for m in entry.get("media_content", []):
        if m.get("url", "").endswith((".jpg",".png",".webp")):
            return m.get("url")
    enc = entry.get("enclosures", [])
    if enc and enc[0].get("type","").startswith("image"):
        return enc[0].get("href")
    return None

def estimate_topic(entry):
    text = (entry.get("title","") + " " + entry.get("summary","")).lower()
    if any(k in text for k in ["altermagnet","altermagnetism"]):
        return "altermagnetism"
    if any(k in text for k in ["spintronics","spin-orbit","mram","spintronic","magnon"]):
        return "spintronics"
    if any(k in text for k in ["topological","quantum material","superconductor","superconductivity"]):
        return "quantum-materials"
    if any(k in text for k in ["neodymium","rare earth","permanent magnet","hard magnet"]):
        return "permanent-magnets"
    if any(k in text for k in ["soft magnet","ferrite","transformer","inductor"]):
        return "soft-magnetics"
    if any(k in text for k in ["mri","magnetic resonance","sensor","magnetometer","actuator"]):
        return "magnetic-devices"
    if any(k in text for k in ["revenue","acquisition","startup","funding","company","launch"]):
        return "industry"
    return "research"

def find_similar(conn, title, published_ts, window_hours=72):
    window_start = published_ts - window_hours * 3600
    rows = conn.execute(
        """SELECT id, title, additional_sources FROM content
           WHERE typeof(published_at)='integer' AND published_at>=?
             AND (archived IS NULL OR archived=0)
           ORDER BY published_at DESC LIMIT 200""",
        (window_start,)
    ).fetchall()
    for row in rows:
        if title_similarity(title, row["title"]) >= SIMILARITY_THRESHOLD:
            return row
    return None

def merge_source(conn, article_id, source_name, url):
    row = conn.execute("SELECT additional_sources FROM content WHERE id=?", (article_id,)).fetchone()
    existing = json.loads(row["additional_sources"]) if row["additional_sources"] else []
    if any(s["url"] == url for s in existing): return
    existing.append({"name": source_name, "url": url})
    conn.execute("UPDATE content SET additional_sources=? WHERE id=?",
                 (json.dumps(existing), article_id))

def seed_rss():
    if not feedparser:
        print("feedparser not installed, skipping RSS seed")
        return

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    inserted = merged = skipped = 0

    for feed_cfg in RSS_FEEDS:
        source_name = feed_cfg["source_name"]
        source_count = 0
        try:
            feed = feedparser.parse(feed_cfg["url"])
            if not feed.entries:
                print(f"  No entries from {source_name}")
                continue

            for entry in feed.entries[:40]:
                if source_count >= PER_SOURCE_CAP: break
                url = entry.get("link", "").strip()
                if not url or not url.startswith("http"): continue
                title = clean_text(entry.get("title", ""))
                if not title: continue
                if conn.execute("SELECT 1 FROM content WHERE url=?", (url,)).fetchone():
                    skipped += 1
                    continue
                if not is_relevant(entry): continue

                description = clean_text(entry.get("summary",""))[:500]
                author = clean_text(entry.get("author",""))
                published_ts = get_published_ts(entry)
                topic = feed_cfg.get("topic") or estimate_topic(entry)
                thumbnail_url = get_thumbnail(entry)

                similar = find_similar(conn, title, published_ts)
                if similar:
                    merge_source(conn, similar["id"], source_name, url)
                    conn.commit()
                    merged += 1
                    source_count += 1
                    continue

                conn.execute(
                    """INSERT OR IGNORE INTO content
                       (source_type,source_name,title,url,thumbnail_url,description,
                        author,published_at,topic,score,is_featured)
                       VALUES (?,?,?,?,?,?,?,?,?,0,0)""",
                    ("article",source_name,title,url,thumbnail_url,description,
                     author,published_ts,topic),
                )
                if conn.execute("SELECT changes()").fetchone()[0]:
                    inserted += 1
                    source_count += 1

        except Exception as e:
            print(f"  RSS error for {source_name}: {e}")
        time.sleep(0.3)

    conn.commit()
    conn.close()
    print(f"RSS seed: {inserted} new, {merged} merged, {skipped} already present")

if __name__ == "__main__":
    seed_rss()
