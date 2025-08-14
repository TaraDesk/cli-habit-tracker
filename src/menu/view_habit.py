import curses
import calendar
from datetime import datetime
from sqlalchemy.orm import Session

from src.helpers import is_habits_empty

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
YEAR = 2025

def view_habit(stdscr, db: Session, Habit, HabitLog):
    # Check if habit list is empty
    if is_habits_empty(stdscr, db, Habit):
        return

    # Header
    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "---------------------------------")
    stdscr.addstr(2, 0, "Select the months to view records (use ←→ keys, Enter to confirm):")

    # Select Month 
    month_index = 0

    while True:
        x_pos = 0
        y_pos = 0

        for idx, mon in enumerate(MONTHS):
            if idx % 6 == 0:
                y_pos += 1
                x_pos = 0

            if idx == month_index:
                stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(3 + y_pos, x_pos, mon)
                stdscr.attroff(curses.A_REVERSE)
            else:
                stdscr.addstr(3 + y_pos, x_pos, mon)

            x_pos += 15

        key = stdscr.getch()
        if key == curses.KEY_LEFT and month_index > 0:
            month_index -= 1
        elif key == curses.KEY_RIGHT and month_index < len(MONTHS) - 1:
            month_index += 1
        elif key in [10, 13]:
            month = month_index
            break
    
    # Results
    _, days_in_month = calendar.monthrange(YEAR, month + 1)
    habits = db.query(Habit).all()
    habits_logs = {
        habit: [
            db.query(HabitLog)
            .filter_by(habit_id=habit.id, date=datetime(YEAR, month + 1, day).date())
            .first()
            for day in range(1, days_in_month + 1)
        ]
        for habit in habits
    }

    longest_habit = max(habits, key=lambda x: len(x.name))
    longest_habit_length = len(longest_habit.name)

    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "---------------------------------")
    stdscr.addstr(2, 0, f"{MONTHS[month]} 2025 — Habit Records:")

    x_pos = 0

    # Column
    for idx in range(days_in_month + 1):
        if idx == 0:
            stdscr.addstr(4, x_pos, "Habit")
            x_pos += longest_habit_length + 5
        else:
            stdscr.addstr(4, x_pos, f"|{idx:02}|")
            x_pos += 3

    # Habits Log
    coor_x = 0

    for idx, (habit, monthly_logs) in enumerate(habits_logs.items()):
        stdscr.addstr(5 + idx, 0, habit.name)
        coor_x += longest_habit_length + 5

        for log in monthly_logs:
            checkbox = f"|{'X' if log and log.is_done else '':2}|"
            stdscr.addstr(5 + idx, coor_x, checkbox)
            coor_x += 3
        
        coor_x = 0

    stdscr.addstr(6 + len(habits), 0, "Press any key to quit")
    stdscr.getch()