"""TAT & delay tracker (sample) — section-wise delays and TAT breaches."""
import sqlite3
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB = "tat.db"


def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as conn:
        conn.executescript(open("schema.sql").read())
        if conn.execute("SELECT COUNT(*) FROM jobs").fetchone()[0] == 0:
            conn.executemany(
                "INSERT INTO jobs (section, started_at, completed_at, tat_hours, delay_reason) VALUES (?,?,?,?,?)",
                [("Design", "2026-01-01 09:00", "2026-01-01 15:00", 8, None),
                 ("Production", "2026-01-01 09:00", "2026-01-03 12:00", 24, "Machine maintenance"),
                 ("Quality", "2026-01-02 09:00", None, 12, None)],
            )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/jobs")
def list_jobs():
    # actual_hours and is_delayed are calculated in SQL, not stored.
    query = """
        SELECT *,
          ROUND((JULIANDAY(COALESCE(completed_at, 'now')) - JULIANDAY(started_at)) * 24, 1) AS actual_hours,
          CASE WHEN (JULIANDAY(COALESCE(completed_at, 'now')) - JULIANDAY(started_at)) * 24 > tat_hours
               THEN 1 ELSE 0 END AS is_delayed
        FROM jobs ORDER BY started_at DESC
    """
    with db() as conn:
        return jsonify([dict(r) for r in conn.execute(query)])


@app.route("/api/jobs", methods=["POST"])
def create_job():
    data = request.get_json(force=True)
    with db() as conn:
        cur = conn.execute(
            "INSERT INTO jobs (section, started_at, completed_at, tat_hours, delay_reason) VALUES (?,?,?,?,?)",
            (data["section"], data["started_at"], data.get("completed_at"),
             data["tat_hours"], data.get("delay_reason")),
        )
        job_id = cur.lastrowid
    return jsonify({"id": job_id}), 201


@app.route("/api/report")
def report():
    """Section-wise summary for finding recurring delays."""
    query = """
        SELECT section,
               COUNT(*) AS total_jobs,
               SUM(CASE WHEN (JULIANDAY(COALESCE(completed_at,'now')) - JULIANDAY(started_at)) * 24 > tat_hours
                        THEN 1 ELSE 0 END) AS delayed_jobs,
               ROUND(AVG((JULIANDAY(COALESCE(completed_at,'now')) - JULIANDAY(started_at)) * 24), 1) AS avg_hours
        FROM jobs GROUP BY section
    """
    with db() as conn:
        return jsonify([dict(r) for r in conn.execute(query)])


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
