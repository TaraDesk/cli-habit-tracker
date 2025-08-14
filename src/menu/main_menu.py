import curses
from datetime import datetime

from src.helpers import is_valid_terminal_size, get_or_create, get_indonesian_timezone
from src.session import SessionLocal
from src.models.base import Habit, HabitLog

from .mark_today_habit import mark_today_habbit
from .add_habit import add_habit
from .view_habit import view_habit
from .habit_details import habit_details
from .search_by_date import search_by_date

menu = ["Mark Today Habit", "Add Habit", "View Habits", "Habit Details", "Search by Date", "Quit"]
today = datetime.now(get_indonesian_timezone()).date()

def main_menu(stdscr):

    curses.start_color()
    curses.use_default_colors()
    stdscr.bkgd(' ', curses.color_pair(0))
    curses.curs_set(0)

    current_option = 0
    db = SessionLocal()

    while True:
        is_valid = is_valid_terminal_size(stdscr)
        if not is_valid:
            break
        
        # Header
        stdscr.clear()
        stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
        stdscr.addstr(1, 0, "----------------------------------------------------")

        x_pos = 0
        horizontal_pos = 0
        vertical_pos = 0

        habits = db.query(Habit).order_by(Habit.name).all()

        if len(habits) > 0:
            longest_habit = max(habits, key=lambda x: len(x.name))
            longest_habit_length = len(f"[ ] {longest_habit.name}")
        
        # Menu
        for idx, item in enumerate(menu):
            if idx == current_option:
                stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(2, x_pos, f" {item} ")
                stdscr.attroff(curses.A_REVERSE)
            else:
                stdscr.addstr(2, x_pos, f" {item} ")
            x_pos += len(item) + 3
        
        stdscr.addstr(4, 0, f"Today's Habits ({today.strftime('%A, %d %B %Y')}):", curses.A_UNDERLINE)

        # Habits List
        for idx, habit in enumerate(habits):
            log, created = get_or_create(
                db,
                HabitLog,
                defaults={"is_done": False},
                habit_id=habit.id,
                date=today
            )
            checkbox = "[X]" if log and log.is_done else "[ ]"
            line = f"{checkbox} {habit.name}"
            if idx % 4 == 0:
                vertical_pos += 1
                horizontal_pos = 0
                stdscr.addstr(5 + vertical_pos, horizontal_pos, line)
                horizontal_pos += longest_habit_length + 3
            else:
                stdscr.addstr(5 + vertical_pos, horizontal_pos, line)
                horizontal_pos += longest_habit_length + 3

        # Key Event
        key = stdscr.getch()

        if key == curses.KEY_LEFT and current_option > 0:
            current_option -= 1
        elif key == curses.KEY_RIGHT and current_option < len(menu) - 1:
            current_option += 1
        elif key in [10, 13]:
            match menu[current_option]:
                case "Mark Today Habit":
                    pass
                    mark_today_habbit(stdscr, today, db, Habit, HabitLog)
                case "Add Habit":
                    add_habit(stdscr, db, Habit)
                case "View Habits":
                    view_habit(stdscr, db, Habit, HabitLog)
                case "Habit Details":
                    habit_details(stdscr, db, Habit, HabitLog)
                case "Search by Date":
                    search_by_date(stdscr, db, Habit, HabitLog)
                case "Quit":
                    break