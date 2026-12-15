from backend.db import get_connection

COLUMNS = ("subject_id", "assignment", "chapter", "deadline",
           "time", "completed", "category")


def get_tasks():
    """All tasks, earliest deadline first, with the subject name attached."""
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT tasks.*, subjects.subject_name
            FROM tasks LEFT JOIN subjects USING (subject_id)
            ORDER BY deadline IS NULL OR deadline = '', deadline, task_id""")
        return [dict(row) for row in rows]


def add_task(assignment, chapter="", deadline="", time=0.0,
             completed=False, category="", subject_id=None):
    values = (subject_id, assignment, chapter, deadline,
              time, int(completed), category)
    with get_connection() as conn:
        conn.execute(f"INSERT INTO tasks ({', '.join(COLUMNS)}) "
                     "VALUES (?, ?, ?, ?, ?, ?, ?)", values)


def update_task(task_id, field, value):
    if field not in COLUMNS:
        return False
    with get_connection() as conn:
        cursor = conn.execute(f"UPDATE tasks SET {field} = ? WHERE task_id = ?",
                              (value, task_id))
        return cursor.rowcount > 0


def remove_task(task_id):
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM tasks WHERE task_id = ?", (task_id,))
        return cursor.rowcount > 0
