"""Immutable sanitized revision snapshots. SQLite is the sole persistence owner."""
from contextlib import contextmanager
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3
import uuid
from flowtrace.adapters.evidence import canonical
from flowtrace.adapters.redaction import text
from flowtrace.domain.intake import IntakeError, CreateCase


def utcnow():
    return datetime.now(timezone.utc).isoformat()


class Store:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connection() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS schema_version (version INTEGER PRIMARY KEY);
                INSERT OR IGNORE INTO schema_version VALUES (1);
                CREATE TABLE IF NOT EXISTS investigations (
                    id TEXT PRIMARY KEY, name TEXT NOT NULL, description TEXT,
                    created_at TEXT NOT NULL, revision INTEGER NOT NULL);
                CREATE TABLE IF NOT EXISTS revisions (
                    investigation_id TEXT NOT NULL REFERENCES investigations(id),
                    revision INTEGER NOT NULL, snapshot TEXT NOT NULL,
                    PRIMARY KEY (investigation_id, revision));
                CREATE TRIGGER IF NOT EXISTS immutable_revision_update
                    BEFORE UPDATE ON revisions BEGIN SELECT RAISE(ABORT, 'immutable revision'); END;
                CREATE TRIGGER IF NOT EXISTS immutable_revision_delete
                    BEFORE DELETE ON revisions BEGIN SELECT RAISE(ABORT, 'immutable revision'); END;
            """)
            if db.execute("SELECT version FROM schema_version").fetchall() != [(1,)]:
                raise RuntimeError("Unsupported database schema")

    @contextmanager
    def connection(self, write=False):
        db = sqlite3.connect(self.path, timeout=0.25, isolation_level=None)
        try:
            db.execute("PRAGMA foreign_keys=ON")
            if write:
                db.execute("BEGIN IMMEDIATE")
            yield db
            if write:
                db.commit()
        except sqlite3.OperationalError as exc:
            if db.in_transaction:
                db.rollback()
            if exc.sqlite_errorcode in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED):
                raise IntakeError("BUSY", 409) from None
            raise
        except BaseException:
            if db.in_transaction:
                db.rollback()
            raise
        finally:
            db.close()

    def create(self, data: CreateCase):
        case_id = uuid.uuid4().hex
        metadata = dict(id=case_id, name=text(data.name), description=text(data.description) if data.description else None,
                        created_at=utcnow(), revision=0)
        with self.connection(write=True) as db:
            db.execute("INSERT INTO investigations VALUES (?,?,?,?,?)", tuple(metadata.values()))
            self.write_snapshot(db, case_id, 0, dict(sources=[], selections=[]))
        return metadata

    def read(self, case_id, revision=None, db=None):
        if db is None:
            with self.connection() as connection:
                return self.read(case_id, revision, connection)
        row = db.execute("SELECT id,name,description,created_at,revision FROM investigations WHERE id=?", (case_id,)).fetchone()
        if row is None:
            raise IntakeError("NOT_FOUND", 404)
        metadata = dict(zip(("id", "name", "description", "created_at", "revision"), row))
        selected = metadata["revision"] if revision is None else revision
        data = db.execute("SELECT snapshot FROM revisions WHERE investigation_id=? AND revision=?", (case_id, selected)).fetchone()
        if data is None:
            raise IntakeError("NOT_FOUND", 404)
        metadata["revision"] = selected
        return metadata, json.loads(data[0])

    def write_snapshot(self, db, case_id, revision, snapshot):
        # Only sanitized prepared sources may reach this boundary.
        db.execute("INSERT INTO revisions VALUES (?,?,?)", (case_id, revision, canonical(snapshot).decode()))
        db.execute("UPDATE investigations SET revision=? WHERE id=?", (revision, case_id))
