import curses
import calendar
import math
from datetime import datetime
from sqlalchemy.orm import Session

from src.helpers import is_habits_empty

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
YEAR = 2025

def search_by_date(stdscr, db: Session, Habit, HabitLog):
    # Check if habit list is empty
    if is_habits_empty(stdscr, db, Habit):
        return

    # Months
    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "---------------------------------")
    stdscr.addstr(2, 0, f"Search History: Date/Month/{YEAR}")
    stdscr.addstr(3, 0, "Select Months (use ←→ keys, Enter to confirm):")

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
                stdscr.addstr(4 + y_pos, x_pos, mon)
                stdscr.attroff(curses.A_REVERSE)
            else:
                stdscr.addstr(4 + y_pos, x_pos, mon)

            x_pos += 15

        key = stdscr.getch()
        if key == curses.KEY_LEFT and month_index > 0:
            month_index -= 1
        elif key == curses.KEY_RIGHT and month_index < len(MONTHS) - 1:
            month_index += 1
        elif key in [10, 13]:
            month = month_index
            break
    
    # Date
    _, days_in_month = calendar.monthrange(YEAR, month + 1)

    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "---------------------------------")
    stdscr.addstr(2, 0, f"Search History: Date/{MONTHS[month]}/{YEAR}")
    stdscr.addstr(3, 0, "Select Date (use \u2192\u2190 keys, Enter to confirm):")

    date_index = 1

    while True:
        x_pos = 0
        y_pos = 0

        for idx in range(1, days_in_month + 1):
            if idx == date_index:
                stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(4 + y_pos, x_pos, str(idx))
                stdscr.attroff(curses.A_REVERSE)
            else:
                stdscr.addstr(4 + y_pos, x_pos, str(idx))

            x_pos += 6

            if idx % 10 == 0:
                y_pos += 1
                x_pos = 0

        key = stdscr.getch()
        if key == curses.KEY_LEFT and date_index > 1:
            date_index -= 1
        elif key == curses.KEY_RIGHT and date_index < days_in_month + 1:
            date_index += 1
        elif key in [10, 13]:
            date = date_index
            break

    # Results
    date_str = f"{date} {MONTHS[month]} {YEAR}"
    date_obj = datetime.strptime(date_str, "%d %B %Y")

    habits = db.query(Habit).all()
    habit_logs = {
        habit: db.query(HabitLog).filter_by(habit_id=habit.id, date=date_obj.date()).first()
        for habit in habits
    }

    if len(habits) > 0:
        longest_habit = max(habits, key=lambda x: len(x.name))
        longest_habit_length = len(f"[ ] {longest_habit.name}")
    else:
        longest_habit_length = 0

    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "---------------------------------")

    habit_logs_exists = next(iter(habit_logs.values()), None)
    if habit_logs_exists is None:
        stdscr.addstr(2, 0, f" {date_obj.date().strftime('%A, %d %B %Y')} Habits, There is no habit logs for this date", curses.A_UNDERLINE)
    else:
        stdscr.addstr(2, 0, f" {date_obj.date().strftime('%A, %d %B %Y')} Habits", curses.A_UNDERLINE)

    x_pos = 0
    y_pos = 0

    # Habits List
    for idx, (habit, habit_log) in enumerate(habit_logs.items()):
        checkbox = "[X]" if habit_log and habit_log.is_done else "[ ]"

        if idx % 4 == 0:
            y_pos += 1
            x_pos = 0
        else:
            x_pos += longest_habit_length + 6

        line = f"{checkbox} {habit.name}"
        stdscr.addstr(3 + y_pos, x_pos, line)

    stdscr.addstr(6 + math.ceil(len(habit_logs) % 4), 0, "Press any key to quit")
    stdscr.getch()