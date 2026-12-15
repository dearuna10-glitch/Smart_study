def total_task_time(tasks):
    """
    Calculate the total time required to complete a list of tasks.

    Args:
        tasks (list): A list of task dictionaries, each containing a 'time' key.

    Returns:
        int: The total time required to complete all tasks.
    """
    total_time = 0
    for task in tasks:
        total_time += task.get('time') or 0
    return total_time
def average_task_time(tasks):
    """
    Calculate the average time required to complete a list of tasks.

    Args:
        tasks (list): A list of task dictionaries, each containing a 'time' key.

    Returns:
        float: The average time required to complete the tasks.
    """
    total_time = total_task_time(tasks)
    if not tasks:
        return 0
    return total_time / len(tasks)
def completed_tasks(tasks):
    """
    Count the number of completed tasks in a list.

    Args:
        tasks (list): A list of task dictionaries, each containing a 'completed' key.

    Returns:
        int: The number of completed tasks.
    """
    return sum(1 for task in tasks if task.get('completed', False))
def pending_tasks(tasks):
    """
    Count the number of pending tasks in a list.

    Args:
        tasks (list): A list of task dictionaries, each containing a 'completed' key.

    Returns:
        int: The number of pending tasks.
    """
    return sum(1 for task in tasks if not task.get('completed', False))

def completed_task_percentage(tasks):
    """
    Calculate the percentage of completed tasks in a list.

    Args:
        tasks (list): A list of task dictionaries, each containing a 'completed' key.

    Returns:
        float: The percentage of completed tasks.
    """
    total = len(tasks)
    if total == 0:
        return 0.0
    completed = completed_tasks(tasks)
    return (completed / total) * 100

def subjective_progress(tasks):
    """
    Calculate a subjective progress score based on completed and pending tasks.

    Args:
        tasks (list): A list of task dictionaries, each containing a 'completed' key.

    Returns:
        float: The subjective progress score, where 1.0 indicates all tasks are completed and 0.0 indicates no tasks are completed.
    """
    total = len(tasks)
    if total == 0:
        return 0.0
    completed = completed_tasks(tasks)
    return completed / total

def total_time_by_category(tasks):
    """
    Calculate the total time required to complete tasks grouped by category.

    Args:
        tasks (list): A list of task dictionaries, each containing 'time' and 'category' keys.

    Returns:
        dict: A dictionary with categories as keys and total time as values.
    """
    category_time = {}
    for task in tasks:
        category = task.get('category') or 'Uncategorized'
        time = task.get('time') or 0
        if category in category_time:
            category_time[category] += time
        else:
            category_time[category] = time
    return category_time

def display_progress(tasks):
    """
    Display the progress of tasks, including total time, average time, completed tasks, pending tasks, and subjective progress.

    Args:
        tasks (list): A list of task dictionaries.
    """
    print("Progress Summary:")
    print(f"Total Time: {total_task_time(tasks)}")
    print(f"Average Time: {average_task_time(tasks):.2f}")
    print(f"Completed Tasks: {completed_tasks(tasks)}")
    print(f"Pending Tasks: {pending_tasks(tasks)}")
    print(f"Completed Task Percentage: {completed_task_percentage(tasks):.2f}%")
    print(f"Subjective Progress: {subjective_progress(tasks):.2f}")
    print("Hours by category:")
    for category, hours in total_time_by_category(tasks).items():
        print(f"  {category}: {hours:g}")

def get_subjective_progress_score(tasks):
    """
    Get the subjective progress score for a list of tasks.

    Args:
        tasks (list): A list of task dictionaries.

    Returns:
        float: The subjective progress score.
    """
    return subjective_progress(tasks)
