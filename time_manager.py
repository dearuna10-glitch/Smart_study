import time
from datetime import date

from backend.db import get_connection

start_time = None
elapsed_before_pause = 0.0
is_paused = False


def start_timer():
    global start_time, elapsed_before_pause, is_paused
    if start_time is not None or is_paused:
        print("Timer is already running.")
        return False
    start_time = time.monotonic()
    elapsed_before_pause = 0.0
    print("Timer started.")
    return True


def pause_timer():
    global start_time, elapsed_before_pause, is_paused
    if start_time is None:
        print("Timer is not running or already paused.")
        return
    elapsed_before_pause += time.monotonic() - start_time
    start_time = None
    is_paused = True
    print("Timer paused.")


def resume_timer():
    global start_time, is_paused
    if not is_paused:
        print("Timer is not paused.")
        return
    start_time = time.monotonic()
    is_paused = False
    print("Timer resumed.")


def stop_timer():
    """Stop the timer and return the seconds studied (pauses excluded)."""
    global start_time, elapsed_before_pause, is_paused
    if start_time is None and not is_paused:
        print("Timer is not running.")
        return 0.0
    total = elapsed_before_pause
    if start_time is not None:
        total += time.monotonic() - start_time
    start_time, elapsed_before_pause, is_paused = None, 0.0, False
    print(f"Timer stopped. You studied for {total / 60:.1f} minutes.")
    return total


def record_time(subject_id, seconds):
    """Save a study session. Duration is stored in minutes."""
    with get_connection() as conn:
        conn.execute("INSERT INTO study_sessions (subject_id, duration, session_date) "
                     "VALUES (?, ?, ?)",
                     (subject_id, seconds / 60, date.today().isoformat()))


def total_study_minutes():
    with get_connection() as conn:
        return conn.execute(
            "SELECT COALESCE(SUM(duration), 0) FROM study_sessions").fetchone()[0]
