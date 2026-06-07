import sqlite3
import time
from config import DB_PATH


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def init_db():
    conn = get_db()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS content (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_type TEXT NOT NULL DEFAULT 'article',
            source_name TEXT,
            title TEXT NOT NULL,
            url TEXT UNIQUE NOT NULL,
            thumbnail_url TEXT,
            description TEXT,
            author TEXT,
            published_at INTEGER,
            topic TEXT,
            score REAL DEFAULT 0,
            is_featured INTEGER DEFAULT 0,
            additional_sources TEXT DEFAULT NULL,
            archived INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS polls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS poll_options (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            poll_id INTEGER REFERENCES polls(id),
            option_text TEXT NOT NULL,
            votes INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS poll_votes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            poll_id INTEGER REFERENCES polls(id),
            voter_token TEXT NOT NULL,
            option_id INTEGER REFERENCES poll_options(id),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(poll_id, voter_token)
        );

        CREATE INDEX IF NOT EXISTS idx_content_topic ON content(topic);
        CREATE INDEX IF NOT EXISTS idx_content_published ON content(published_at DESC);
        CREATE INDEX IF NOT EXISTS idx_content_archived ON content(archived);

        CREATE TABLE IF NOT EXISTS futures (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            slug TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            subtitle TEXT,
            author TEXT DEFAULT 'Magnetic Pulse Editorial',
            category TEXT DEFAULT 'futures',
            read_time_min INTEGER DEFAULT 6,
            tags TEXT,
            body TEXT,
            published_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_featured INTEGER DEFAULT 0
        );
    """)

    # Auto-archive content older than 2 weeks
    two_weeks_ago = int(time.time()) - 14 * 86400
    conn.execute("""
        UPDATE content SET archived = 1
        WHERE archived = 0
          AND typeof(published_at) = 'integer'
          AND published_at < ?
    """, (two_weeks_ago,))

    conn.commit()
    conn.close()

    try:
        from seed_rss import seed_rss
        seed_rss()
    except Exception as e:
        print(f"RSS seed error: {e}")

    try:
        from seed_futures import seed_futures
        seed_futures()
    except Exception as e:
        print(f"Futures seed error: {e}")

    # Seed first poll if none exist
    _seed_poll()


def _seed_poll():
    conn = get_db()
    if conn.execute("SELECT COUNT(*) FROM polls").fetchone()[0] == 0:
        conn.execute("INSERT INTO polls (question) VALUES (?)",
                     ("Which area of magnetics research excites you most?",))
        poll_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        options = [
            "Altermagnetism — the new magnetic phase",
            "Spintronics & spin-based memory",
            "Quantum materials & topological magnets",
            "Permanent magnets & rare-earth materials",
            "Magnetic sensors & MRI advances",
            "Room-temperature superconductivity",
        ]
        for opt in options:
            conn.execute("INSERT INTO poll_options (poll_id, option_text) VALUES (?,?)",
                         (poll_id, opt))
        conn.commit()
    conn.close()
