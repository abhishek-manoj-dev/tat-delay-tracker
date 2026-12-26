CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    section TEXT NOT NULL,
    started_at TEXT NOT NULL,
    completed_at TEXT,
    tat_hours REAL NOT NULL,       -- allowed turnaround time
    delay_reason TEXT
);
