import curses
from sqlalchemy.orm import Session

from src.models.habits import CategoryEnum, DifficultyEnum
from src.helpers import is_habits_empty

def habit_details(stdscr, db: Session, Habit, HabitLog):
    # Check if habit list is empty
    if is_habits_empty(stdscr, db, Habit):
        return

    # Header
    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "---------------------------------")
    stdscr.addstr(2, 0, "Select the habit to view it's details (use ↑↓ keys, Enter to confirm):")

    habits = db.query(Habit).all()
    habit_idx = 0

    while True:
        for idx, habit in enumerate(habits):
            if idx == habit_idx:
                stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(4 + idx, 0, habit.name)
                stdscr.attroff(curses.A_REVERSE)
            else:
                stdscr.addstr(4 + idx, 0, habit.name)

        key = stdscr.getch()
        if key == curses.KEY_UP and habit_idx > 0:
            habit_idx -= 1
        elif key == curses.KEY_DOWN and habit_idx < len(habits) - 1:
            habit_idx += 1
        elif key in [10, 13]:
            break
    
    # Details
    habit = habits[habit_idx]
    habit_logs = db.query(HabitLog).filter_by(habit_id=habit.id).all()
    completed = sum(1 for log in habit_logs if log.is_done)
    missed = len(habit_logs) - completed

    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "---------------------------------")
    stdscr.addstr(2, 0, f"Habit Statistics - {habit.name} : (Press any key to quit)")

    stdscr.addstr(4, 0, f"Category: {CategoryEnum(habit.category).name}")
    stdscr.addstr(5, 0, f"Difficulty: {DifficultyEnum(habit.difficulty).name}")
    stdscr.addstr(6, 0, f"Created at: {habit.created_at.strftime('%A, %d %B %Y')}")

    stdscr.addstr(8, 0, f"Total: {len(habit_logs)}")
    stdscr.addstr(9, 0, f"Completed: {completed}")
    stdscr.addstr(10, 0, f"Missed: {missed}")
    stdscr.addstr(11, 0, f"Completion Rate: {(completed / len(habit_logs)) * 100:.0f}%")
    stdscr.getch()
    