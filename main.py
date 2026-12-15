from datetime import datetime

from backend import subject_manager as subjects
from backend import task_manager as tasks
from backend import time_manager as timer
from backend.dashboard import display_dashboard
from backend.db import init_db
from backend.progess_manager import display_progress


def ask_required(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This cannot be empty.")


def ask_date():
    while True:
        value = input("Deadline YYYY-MM-DD (Enter for none): ").strip()
        if not value:
            return ""
        try:
            return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
        except ValueError:
            print("Invalid date. Example: 2026-12-31")


def ask_hours():
    while True:
        value = input("Hours needed (Enter for 0): ").strip() or "0"
        try:
            hours = float(value)
            if 0 <= hours < 10000:
                return hours
        except ValueError:
            pass
        print("Enter a number such as 2 or 1.5")


def ask_yes(prompt):
    return input(prompt + " (yes/no): ").strip().lower() in ("y", "yes")


def ask_subject_id():
    subjects.display_subjects()
    while True:
        name = input("Subject name (Enter for none): ").strip()
        if not name:
            return None
        subject = subjects.find_subject(name)
        if subject:
            return subject["subject_id"]
        print("Subject not found.")


def ask_task():
    """Show all tasks and return the chosen one, or None."""
    all_tasks = tasks.get_tasks()
    if not all_tasks:
        print("No tasks yet.")
        return None
    for t in all_tasks:
        status = "done" if t["completed"] else "pending"
        print(f"[{t['task_id']}] {t['assignment']} ({status})")
    choice = input("Task number: ").strip()
    task = next((t for t in all_tasks if str(t["task_id"]) == choice), None)
    if not task:
        print("Task not found.")
    return task


def subject_menu():
    print("\n1.Add  2.Rename  3.Remove  4.List  5.View details  6.Edit details  0.Back")
    choice = input("Choice: ").strip()
    if choice == "1":
        name = ask_required("Subject name: ")
        if not subjects.add_subject(name):
            print("That subject already exists.")
        elif ask_yes("Add details?"):
            subjects.store_additional_data(name)
        else:
            print("Subject added.")
    elif choice == "2":
        ok = subjects.update_subject(input("Current name: "), input("New name: "))
        print("Renamed." if ok else "Not found, or the new name is empty or taken.")
    elif choice == "3":
        ok = subjects.remove_subject(input("Subject to remove: "))
        print("Removed." if ok else "Subject not found.")
    elif choice == "4":
        subjects.display_subjects()
    elif choice == "5":
        subjects.display_subject_data(input("Subject: "))
    elif choice == "6":
        subjects.store_additional_data(input("Subject: "))


def task_menu():
    print("\n1.Add  2.Edit  3.Mark complete  4.Remove  0.Back")
    choice = input("Choice: ").strip()
    if choice == "1":
        tasks.add_task(
            assignment=ask_required("Assignment: "),
            subject_id=ask_subject_id(),
            chapter=input("Chapter: ").strip(),
            deadline=ask_date(),
            time=ask_hours(),
            category=input("Category (homework, revision...): ").strip(),
        )
        print("Task added.")
    elif choice == "2":
        task = ask_task()
        if not task:
            return
        print("1.Assignment 2.Chapter 3.Deadline 4.Hours 5.Completed 6.Category 7.Subject")
        fields = {
            "1": ("assignment", lambda: ask_required("New assignment: ")),
            "2": ("chapter", lambda: input("New chapter: ").strip()),
            "3": ("deadline", ask_date),
            "4": ("time", ask_hours),
            "5": ("completed", lambda: int(ask_yes("Completed?"))),
            "6": ("category", lambda: input("New category: ").strip()),
            "7": ("subject_id", ask_subject_id),
        }
        selected = fields.get(input("Field: ").strip())
        if not selected:
            print("Invalid choice.")
            return
        field, ask = selected
        tasks.update_task(task["task_id"], field, ask())
        print("Task updated.")
    elif choice == "3":
        task = ask_task()
        if task:
            tasks.update_task(task["task_id"], "completed", 1)
            print("Marked complete.")
    elif choice == "4":
        task = ask_task()
        if task and ask_yes(f"Remove '{task['assignment']}'?"):
            tasks.remove_task(task["task_id"])
            print("Task removed.")


def timer_menu():
    subject_id = ask_subject_id()
    timer.start_timer()
    while True:
        choice = input("p = pause, r = resume, s = stop and save: ").strip().lower()
        if choice == "p":
            timer.pause_timer()
        elif choice == "r":
            timer.resume_timer()
        elif choice == "s":
            timer.record_time(subject_id, timer.stop_timer())
            return


def ask_number(prompt, low, high):
    while True:
        try:
            value = float(input(f"{prompt} ({low}-{high}): "))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Enter a number from {low} to {high}.")


def predict_menu():
    try:
        from ML.model import letter_grade, predict_score
    except ImportError:
        print("Prediction needs: pip install pandas scikit-learn")
        return
    education = {"1": "High School", "2": "Bachelors", "3": "Masters", "4": "PhD"}
    student = {
        "study_time_hours": ask_number("Study hours per day", 0, 16),
        "attendance_percent": ask_number("Attendance percent", 0, 100),
        "sleep_hours": ask_number("Sleep hours per night", 0, 16),
        "previous_grade": ask_number("Previous grade", 0, 100),
    }
    print("Parent's education: 1.High School 2.Bachelors 3.Masters 4.PhD")
    student["parental_education"] = education.get(
        input("Choice (Enter if unknown): ").strip(), "Unknown")
    for key, question in (("internet_access", "Internet access?"),
                          ("extracurricular_activities", "Extracurricular activities?"),
                          ("part_time_job", "Part-time job?")):
        student[key] = "Yes" if ask_yes(question) else "No"
    score = predict_score(student)
    print(f"\nEstimated final exam score: {score:.0f}/100 (grade {letter_grade(score)})")
    print("This is a rough estimate from the dataset, not a guarantee.")


def main():
    init_db()
    actions = {
        "1": display_dashboard,
        "2": subject_menu,
        "3": task_menu,
        "4": timer_menu,
        "5": lambda: display_progress(tasks.get_tasks()),
        "6": predict_menu,
    }
    while True:
        print("\n=== SMART STUDY ===")
        print("1.Dashboard  2.Subjects  3.Tasks  4.Study timer  5.Progress  6.Predict score  0.Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice.")
    print("Goodbye!")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
