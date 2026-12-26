import json
import logging
import sqlite3
import time

from handlers import HANDLERS

db = sqlite3.connect("jobs.db")


def next_job():
    return db.execute(
        "SELECT id, kind, payload FROM jobs WHERE done = 0 ORDER BY id LIMIT 1"
    ).fetchone()


def main():
    while True:
        job = next_job()
        if job is None:
            time.sleep(5)
            continue
        job_id, kind, payload = job
        try:
            HANDLERS[kind](**json.loads(payload))
        except Exception:
            logging.exception("job %s failed", job_id)
        db.execute("UPDATE jobs SET done = 1 WHERE id = ?", (job_id,))
        db.commit()


if __name__ == "__main__":
    main()
