from __future__ import annotations

import io

import pytest

from atlasx import colour


class Terminal(io.StringIO):
    """A stream that says it is a terminal."""

    def isatty(self) -> bool:
        return True


class Console:
    """Windows' console functions, answering as a console whose mode is [mode]."""

    def __init__(self, mode: int, *, is_console: bool = True, accepts: bool = True) -> None:
        self.mode = mode
        self.is_console = is_console
        self.accepts = accepts
        self.asked: list[int] = []

    def GetConsoleMode(self, handle: int, mode: object) -> int:
        if not self.is_console:
            return 0
        mode._obj.value = self.mode  # type: ignore[attr-defined]
        return 1

    def SetConsoleMode(self, handle: int, mode: int) -> int:
        self.asked.append(mode)
        return 1 if self.accepts else 0


def windows_with(monkeypatch: pytest.MonkeyPatch, console: Console) -> None:
    monkeypatch.setattr(colour, "_console", lambda stream: (console, 7))


def test_a_terminal_gets_colour():
    assert colour.enabled(Terminal(), {}, windows=False)


def test_output_that_is_not_a_terminal_stays_plain():
    assert not colour.enabled(io.StringIO(), {}, windows=False)


def test_no_color_keeps_a_terminal_plain():
    assert not colour.enabled(Terminal(), {"NO_COLOR": "1"}, windows=False)


def test_force_color_colours_output_that_is_not_a_terminal():
    assert colour.enabled(io.StringIO(), {"FORCE_COLOR": "1"}, windows=False)


def test_force_color_zero_keeps_a_terminal_plain():
    assert not colour.enabled(Terminal(), {"FORCE_COLOR": "0"}, windows=False)


def test_no_color_wins_over_force_color():
    assert not colour.enabled(Terminal(), {"NO_COLOR": "1", "FORCE_COLOR": "1"}, windows=False)


def test_a_dumb_terminal_stays_plain():
    assert not colour.enabled(Terminal(), {"TERM": "dumb"}, windows=False)


def test_a_windows_console_is_asked_for_colour(monkeypatch):
    console = Console(mode=0x0003)
    windows_with(monkeypatch, console)
    assert colour.enabled(Terminal(), {}, windows=True)
    assert console.asked == [0x0003 | 0x0004]


def test_a_windows_console_already_reading_colour_is_left_alone(monkeypatch):
    console = Console(mode=0x0007)
    windows_with(monkeypatch, console)
    assert colour.enabled(Terminal(), {}, windows=True)
    assert console.asked == []


def test_a_windows_console_that_refuses_stays_plain(monkeypatch):
    windows_with(monkeypatch, Console(mode=0x0003, accepts=False))
    assert not colour.enabled(Terminal(), {}, windows=True)


def test_a_windows_stream_that_is_not_a_console_stays_plain(monkeypatch):
    windows_with(monkeypatch, Console(mode=0x0003, is_console=False))
    assert not colour.enabled(Terminal(), {}, windows=True)


def test_a_windows_stream_without_a_handle_stays_plain(monkeypatch):
    def no_handle(stream):
        raise OSError("not a console")

    monkeypatch.setattr(colour, "_console", no_handle)
    assert not colour.enabled(Terminal(), {}, windows=True)


def test_a_missing_path_is_red_only_when_colour_is_on():
    assert colour.Palette(True).missing("src/gone.py") == "\x1b[1;31msrc/gone.py\x1b[0m"
    assert colour.Palette(False).missing("src/gone.py") == "src/gone.py"


def test_the_count_is_green_when_good_and_red_when_not():
    assert colour.Palette(True).count("No references", True) == "\x1b[32mNo references\x1b[0m"
    assert colour.Palette(True).count("2 references", False) == "\x1b[1;31m2 references\x1b[0m"
    assert colour.Palette(False).count("2 references", False) == "2 references"
