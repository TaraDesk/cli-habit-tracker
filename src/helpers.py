import curses
from zoneinfo import ZoneInfo

MIN_WIDTH = 30 * 4
MIN_HEIGHT = 22

# Change the zone info based on your timezone
def get_indonesian_timezone():
    return ZoneInfo("Asia/Jakarta")

# Checking if the terminal size is enough
def is_valid_terminal_size(stdscr):
    height, width = stdscr.getmaxyx()

    if width < MIN_WIDTH or height < MIN_HEIGHT:
        stdscr.clear()
        stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
        stdscr.addstr(1, 0, "----------------------------------------------------")
        stdscr.addstr(3, 0, f"(Warning) Terminal size must be at least {MIN_WIDTH}x{MIN_HEIGHT}")
        stdscr.addstr(4, 0, "Please resize your terminal and try again.")
        curses.curs_set(0)
        stdscr.getch()

        return False
    
    return True

# Check if habit list is empty
def is_habits_empty(stdscr, db, Habit):
    habits = db.query(Habit).all()

    if len(habits) == 0:
        stdscr.clear()
        stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
        stdscr.addstr(1, 0, "---------------------------------")
        stdscr.addstr(2, 0, "There is no any habit records, Press any key to quit")
        stdscr.getch()

        return True
    return False

# Get or Create the model data based on the given parameters
def get_or_create(db, model, defaults=None, **kwargs):
    instance = db.query(model).filter_by(**kwargs).first()
    if instance:
        return instance, False
    params = {**kwargs}
    if defaults:
        params.update(defaults)
    instance = model(**params)
    db.add(instance)
    db.commit()
    db.refresh(instance)
    return instance, True