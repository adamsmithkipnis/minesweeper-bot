"""Soundalike quips: a line of fun when a square's name sounds like something.

Players started answering K9 with "woof woof", so the bot joins in. The line
goes in the bot's reply to the player whose move opened the square, so they
see it answer their own move, and when several soundalike squares open on one
turn each player gets their own. It is added only while the reply still fits,
so a quip can never cost a player their score. The board post never carries
one: there it read as part of the next board, not as an answer to anybody.

Each square has at least two lines and the bot never uses the same one twice
running for a square. The memory of the last line is per process: a restart
can repeat one, which is harmless and not worth a database column.

Rows run A-Z and columns 1-26 on the biggest board, so squares past I or 9
only ever come up on Massive Monday. That needs no code: a square that is not
on the board cannot be played.
"""

from __future__ import annotations

import random

import gifs

QUIPS = {
    # Regular boards (A-I, 1-9)
    "A1": ["A1. Top-notch choice.",
           "A1: grade-A thinking.",
           "A1: the sauce of champions."],
    "A4": ["A4: paper-thin margin for error.",
           "A4s to be reckoned with!"],
    "B4": ["Better look B4 you leap.",
           "B4 you click, count to three.",
           "Seen this square B4?"],
    "B9": ["B9. Let's hope it stays that way.",
           "B9: nothing to worry about. Probably.",
           "Doctor says it's B9."],
    "C3": ["C3PO is calculating the odds. They are not encouraging.",
           "C3PO: 'Oh dear. Oh my.'",
           "C3: fluent in over six million forms of minesweeping."],
    "C4": ["C4?! On a minesweeper board?!",
           "C4: handle with care.",
           "C4. Bold choice for a bomb-disposal unit."],
    "D8": ["A D8 with destiny.",
           "D8 night with the mines.",
           "Is this a first D8?"],
    "E3": ["E3: the biggest reveal of the year. 🎮",
           "E3 live! Stay tuned for the big reveal.",
           "E3: world premiere, right here on the board."],
    "F1": ["F1: vroom vroom. 🏎️",
           "F1: help!",
           "This game is so much F1!",
           "We're gonna have F1, F1, F1! 🎶🚗"],
    "F5": ["F5: refreshing the board…",
           "F5. Still loading…",
           "F5: have you tried turning it off and on again?"],
    "F8": ["F8 has spoken.",
           "Tempting F8.",
           "F8 loves a bold click."],
    "G7": ["G7: a summit of world-class sweepers.",
           "G7 talks: mines on the agenda."],
    "H8": ["Don't H8 the player, H8 the mine.",
           "Love it or H8 it.",
           "Mines H8 this one trick."],
    "I1": ["I1! (Let's not jinx it.)",
           "I1? Bold claim.",
           "I1, said every sweeper before the boom.",
           "I1! There's no I in team."],
    "I4": ["An I4 an I…",
           "Keeping an I4 mines.",
           "I4 detail."],
    "I8": ["I8 what? Hopefully not a mine.",
           "I8 the whole board.",
           "I8 too much pie."],

    # Massive Monday only (rows J-Z, or columns 10-26)
    "K2": ["K2: the second-highest peak, the scariest climb.",
           "K2: summit or plummet.",
           "Base camp K2, checking in."],
    "K9": ["Woof woof! 🐕",
           "Good boy! 🦴",
           "K9 unit sniffing for mines.",
           "Bark bark!"],
    "L7": ["L7: being a square. Literally.",
           "L7, the squarest square.",
           "L7: it's hip to be… you know."],
    "L8": ["Better L8 than never.",
           "See you L8r.",
           "Is it too L8 to change your vote?"],
    "M8": ["Cheers, M8.",
           "No worries, M8.",
           "Good on ya, M8."],
    "N2": ["Diving N2 it.",
           "Getting N2 the thick of it.",
           "N2 the unknown."],
    "O2": ["O2: take a deep breath.",
           "O2: breathe in, click out.",
           "Running low on O2."],
    "O4": ["O4 crying out loud.",
           "O4 a little luck.",
           "O4 goodness' sake."],
    "R2": ["R2: beep boop. 🤖",
           "R2 whistles nervously.",
           "R2, you're our only hope."],
    "T2": ["T2: I'll be back.",
           "T2: Judgment Day.",
           "T2: hasta la vista, mine."],
    "U1": ["U1? Don't count your squares yet.",
           "U1! Or did U?"],
    "U2": ["U2? With or without a mine.",
           "U2? Still haven't found what we're looking for."],
    "U8": ["U8 the whole thing?",
           "What have U8?"],
    "V8": ["V8: full throttle. 🏎️",
           "Coulda had a V8.",
           "V8: all eight cylinders firing."],
    "W2": ["W2: the other form nobody wants to fill out.",
           "W2: a taxing decision."],
    "W8": ["W8 for it…",
           "W8, W8, W8!",
           "Worth the W8."],
    "B12": ["B12: an energy boost for the team.",
            "B12: vitamins for brave sweepers."],
    "F15": ["Incoming fighter jet! ✈️",
            "Danger zone! ✈️",
            "Cleared for takeoff. ✈️"],
    "F16": ["Incoming fighter jet! ✈️",
            "Danger zone! ✈️",
            "Cleared for takeoff. ✈️"],
    "G20": ["G20: a bigger summit for a bigger board.",
            "G20: mines top the agenda."],
}

_last: dict = {}


def pick(coord: str, rng=None) -> str:
    """A line for `coord`, or '' when its name does not sound like anything.

    Never the line this square got last time, so a square the crowd keeps
    returning to does not say the same thing twice in a row.
    """
    key = (coord or "").strip().upper()
    lines = QUIPS.get(key)
    if not lines:
        return ""
    choices = [line for line in lines if line != _last.get(key)] or lines
    line = (rng or random).choice(choices)
    _last[key] = line
    return line


_last_gif: dict = {}


def pick_gif(key: str, rng=None):
    """A GIF for `key` (a square, or gifs.CHECK), or None when it has none.

    Rotates like the text lines: never the one this square got last time.
    """
    key = (key or "").strip().upper()
    choices = gifs.GIFS.get(key)
    if not choices:
        return None
    fresh = [g for g in choices if g != _last_gif.get(key)] or choices
    gif = (rng or random).choice(fresh)
    _last_gif[key] = gif
    return gif
