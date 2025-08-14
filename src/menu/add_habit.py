import curses
from datetime import datetime
from sqlalchemy.orm import Session

from src.helpers import get_indonesian_timezone

categories = ["Learning", "Practice", "Work", "Career", "Self Care","Research", "Hobby", "Exercise"]
difficulties = [("1", "Easy"), ("2", "Medium"), ("3", "Intermediate"), ("4", "Hard"), ("5", "Expert")]

def add_habit(stdscr, db: Session, Habit):
    # Header
    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "----------------------------------------------------")
    stdscr.addstr(2, 0, "Enter Habit Name:")
    stdscr.addstr(3, 0, "Press Enter to confirm. Leave it blank to return")

    # Name
    curses.curs_set(1)
    curses.echo()
    name = stdscr.getstr(2, 18, 60).decode("utf-8").strip()
    curses.noecho()
    curses.curs_set(0)

    if not name:
        stdscr.move(3, 0)
        stdscr.clrtoeol()
        stdscr.addstr("Press Enter again to return")
        stdscr.getch()
        return

    # Categories
    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "---------------------------------")
    stdscr.addstr(2, 0, "Select Category (use ↑↓ keys, Enter to confirm):")

    cat_index = 0
    while True:
        for idx, cat in enumerate(categories):
            if idx == cat_index:
                stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(3 + idx, 0, cat)
                stdscr.attroff(curses.A_REVERSE)
            else:
                stdscr.addstr(3 + idx, 0, cat)

        key = stdscr.getch()
        if key == curses.KEY_UP and cat_index > 0:
            cat_index -= 1
        elif key == curses.KEY_DOWN and cat_index < len(categories) - 1:
            cat_index += 1
        elif key in [10, 13]:
            category = categories[cat_index]
            break
    
    # Difficulty
    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "---------------------------------")
    stdscr.addstr(2, 0, "Select Difficulty (use ↑↓ keys, Enter to confirm):")

    diff_index = 0
    while True:
        for idx, (code, label) in enumerate(difficulties):
            display = f"{label} ({code})"
            if idx == diff_index:
                stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(3 + idx, 0, display)
                stdscr.attroff(curses.A_REVERSE)
            else:
                stdscr.addstr(3 + idx, 0, display)

        key = stdscr.getch()
        if key == curses.KEY_UP and diff_index > 0:
            diff_index -= 1
        elif key == curses.KEY_DOWN and diff_index < len(difficulties) - 1:
            diff_index += 1
        elif key in [10, 13]:
            difficulty = difficulties[diff_index][0]
            break

    # Create Habit
    new_habit = Habit(
        name=name,
        category=category,
        difficulty=difficulty,
        created_at=datetime.now(get_indonesian_timezone()),
        updated_at=datetime.now(get_indonesian_timezone())
    )

    db.add(new_habit)
    db.commit()

    stdscr.clear()
    stdscr.addstr(0, 0, "Personal Habit Tracker - TaraDesk", curses.A_BOLD)
    stdscr.addstr(1, 0, "---------------------------------")
    stdscr.addstr(2, 0, f"Habit '{name}' added successfully! Press any key to return.")
    stdscr.getch()