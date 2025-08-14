import curses

from src.menu.main_menu import main_menu

curses.wrapper(main_menu)