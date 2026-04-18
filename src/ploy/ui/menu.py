"""Curses-based top-level menu."""

import curses

from ploy.constants import COLOR_NORMAL, COLOR_SELECTED, COLOR_TITLE, VERSION
from ploy.models import Action

_MENU: list[tuple[str, Action]] = [
    ("Setup New Server", Action.SETUP),
    ("List Servers", Action.LIST),
    ("Exit", Action.EXIT),
]


def _draw_item(stdscr, row: int, text: str, selected: bool) -> None:
    pair = COLOR_SELECTED if selected else COLOR_NORMAL
    attrs = curses.color_pair(pair) | (curses.A_BOLD if selected else 0)
    stdscr.attron(attrs)
    stdscr.addstr(row, 4, text)
    stdscr.attroff(attrs)


def _pick(stdscr) -> Action:
    curses.curs_set(0)
    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(COLOR_TITLE, curses.COLOR_CYAN, -1)
    curses.init_pair(COLOR_SELECTED, curses.COLOR_BLACK, curses.COLOR_CYAN)
    curses.init_pair(COLOR_NORMAL, curses.COLOR_WHITE, -1)

    sel = 0
    while True:
        stdscr.erase()
        h, w = stdscr.getmaxyx()

        stdscr.attron(curses.color_pair(COLOR_TITLE) | curses.A_BOLD)
        stdscr.addstr(1, 2, f"ploy  v{VERSION}")
        stdscr.attroff(curses.color_pair(COLOR_TITLE) | curses.A_BOLD)
        stdscr.addstr(2, 2, "-" * min(w - 4, 40))

        for i, (label, _) in enumerate(_MENU):
            row = 4 + i
            if row >= h - 2:
                break
            _draw_item(stdscr, row, f"  {label:<24}", i == sel)

        hint_row = min(4 + len(_MENU) + 1, h - 2)
        stdscr.attron(curses.A_DIM)
        stdscr.addstr(hint_row, 2, "up/down  navigate    enter  select    q  quit")
        stdscr.attroff(curses.A_DIM)

        stdscr.refresh()
        key = stdscr.getch()

        if key in (curses.KEY_UP, ord("k")) and sel > 0:
            sel -= 1
        elif key in (curses.KEY_DOWN, ord("j")) and sel < len(_MENU) - 1:
            sel += 1
        elif key in (curses.KEY_ENTER, 10, 13):
            return _MENU[sel][1]
        elif key in (ord("q"), 27):
            return Action.EXIT


def pick_action() -> Action:
    return curses.wrapper(_pick)
