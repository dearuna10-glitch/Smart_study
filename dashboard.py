from datetime import date, datetime

from backend.progess_manager import completed_task_percentage
from backend.subject_manager import get_subjects
from backend.task_manager import get_tasks
from backend.time_manager import total_study_minutes


def display_dashboard():
    subjects = get_subjects()
    tasks = get_tasks()
    pending = [t for t in tasks if not t["completed"]]
    today = date.today().isoformat()

    print("\n" + "=" * 50)
    print("             SMART STUDY DASHBOARD")
    print("=" * 50)
    print("Date:", datetime.now().strftime("%Y-%m-%d %H:%M"))

    print("\n--- OVERALL STATISTICS ---")
    print("Total subjects:", len(subjects))
    print("Total tasks:", len(tasks))
    print("Completed tasks:", len(tasks) - len(pending))
    print("Pending tasks:", len(pending))
    print(f"Current progress: {completed_task_percentage(tasks):.1f}%")
    print(f"Total study time: {total_study_minutes():.1f} minutes")

    print("\n--- PENDING TASKS (earliest deadline first) ---")
    if not pending:
        print("No pending tasks!")
    for t in pending:
        deadline = t["deadline"] or "none"
        overdue = "  (OVERDUE)" if t["deadline"] and t["deadline"] < today else ""
        print(f"[{t['task_id']}] {t['assignment']} | "
              f"{t['subject_name'] or 'No subject'} | Deadline: {deadline}{overdue}")

    print("\n--- SUBJECT-WISE PROGRESS ---")
    if not subjects:
        print("No subjects added yet.")
    for s in subjects:
        own = [t for t in tasks if t["subject_id"] == s["subject_id"]]
        print(f"{s['subject_name']}: {completed_task_percentage(own):.1f}% "
              f"({len(own)} tasks)")
