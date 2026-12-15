from backend.db import get_connection

FIELDS = ("teacher", "credits", "chapters")


def get_subjects():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM subjects ORDER BY subject_name")
        return [dict(row) for row in rows]


def find_subject(name):
    """Return the subject with this name (ignoring case), or None."""
    name = name.strip().lower()
    return next((s for s in get_subjects()
                 if s["subject_name"].lower() == name), None)


def add_subject(name):
    name = name.strip()
    if not name or find_subject(name):
        return False
    with get_connection() as conn:
        conn.execute("INSERT INTO subjects (subject_name) VALUES (?)", (name,))
    return True


def remove_subject(name):
    subject = find_subject(name)
    if not subject:
        return False
    with get_connection() as conn:
        conn.execute("DELETE FROM subjects WHERE subject_id = ?",
                     (subject["subject_id"],))
    return True


def update_subject(old_name, new_name):
    subject = find_subject(old_name)
    other = find_subject(new_name)
    new_name = new_name.strip()
    if not subject or not new_name:
        return False
    if other and other["subject_id"] != subject["subject_id"]:
        return False
    with get_connection() as conn:
        conn.execute("UPDATE subjects SET subject_name = ? WHERE subject_id = ?",
                     (new_name, subject["subject_id"]))
    return True


def store_additional_data(name):
    subject = find_subject(name)
    if not subject:
        print("Subject not found.")
        return
    subject_id = subject["subject_id"]
    print("Press Enter to leave a value unchanged.")
    values = [input(f"{field.title()}: ").strip() or subject[field]
              for field in FIELDS]
    with get_connection() as conn:
        conn.execute("UPDATE subjects SET teacher = ?, credits = ?, chapters = ? "
                     "WHERE subject_id = ?", (*values, subject_id))

    while True:
        entry = input("Extra data as key:value (Enter to finish): ").strip()
        if not entry:
            break
        key, separator, value = entry.partition(":")
        if not separator or not key.strip():
            print("Please use the key:value format.")
            continue
        with get_connection() as conn:
            conn.execute("INSERT OR REPLACE INTO subject_details VALUES (?, ?, ?)",
                         (subject_id, key.strip(), value.strip()))
    print("Saved.")


def display_subjects():
    subjects = get_subjects()
    if not subjects:
        print("No subjects found.")
    for subject in subjects:
        print("-", subject["subject_name"])


def display_subject_data(name):
    subject = find_subject(name)
    if not subject:
        print("Subject not found.")
        return
    print(f"\nData for {subject['subject_name']}:")
    for field in FIELDS:
        print(f"  {field.title()}: {subject[field] or '-'}")
    with get_connection() as conn:
        for row in conn.execute("SELECT key, value FROM subject_details "
                                "WHERE subject_id = ?", (subject["subject_id"],)):
            print(f"  {row['key']}: {row['value']}")
