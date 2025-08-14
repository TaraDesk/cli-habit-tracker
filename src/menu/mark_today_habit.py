import curses
import math
from sqlalchemy.orm import Session

from src.helpers import is_habits_empty

def mark_today_habbit(stdscr, today, db: Session, Habit, HabitLog):
    curses.curs_set(0)

    # Check if habit list is empty
    if is_habits_empty(stdscr, db, Habit):
        return

    habits = db.query(Habit).all()
    habit_logs = {
        habit: db.query(HabitLog).filter_by(habit_id=habit.id, date=today).first()
        for habit in habits
    }

    longest_habit = max(habits, key=lambda x: len(x.name))
    longest_habit_length = len(f"[ ] {longest_habit.name}")
    option = 0

    # Header
    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "----------------------------------------------------")
    stdscr.addstr(3, 0, f"Today's Habits ({today.strftime('%A, %d %B %Y')}):", curses.A_UNDERLINE)

    while True:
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

            if option == idx:
                stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(4 + y_pos, x_pos, checkbox)
                stdscr.attroff(curses.A_REVERSE)
                stdscr.addstr(4 + y_pos, x_pos + 4, f"{habit.name}")
            else:
                line = f"{checkbox} {habit.name}"
                stdscr.addstr(4 + y_pos, x_pos, line)
        
        stdscr.addstr(7 + math.ceil(len(habit_logs) % 4), 0, "Press q to quit, use \u2192\u2190 keys to navigate, and Space to check")

        # Key Event
        key = stdscr.getch()
        
        if key == curses.KEY_LEFT and option > 0:
            option -= 1
        elif key == curses.KEY_RIGHT and option < len(habit_logs) - 1:
            option += 1
        elif key == ord(' '):
            habit_logs[habits[option]].is_done = not habit_logs[habits[option]].is_done                
        elif key in [ord('q'), ord('Q')]:
            db.commit()
            break