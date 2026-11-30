"""Soundalike quips: K9 says woof, and the joke never costs the post anything."""

import random
import string
import unittest

from helpers import config, game, main

import quips

try:
    import renderer  # noqa: F401
    HAS_PILLOW = True
except ImportError:                                   # pragma: no cover
    HAS_PILLOW = False


class TheTable(unittest.TestCase):
    def test_every_square_can_rotate(self):
        for coord, lines in quips.QUIPS.items():
            self.assertGreaterEqual(len(lines), 2, coord)
            self.assertEqual(len(set(lines)), len(lines), f"{coord} repeats")

    def test_every_square_exists_on_the_biggest_board(self):
        for coord in quips.QUIPS:
            self.assertIn(coord[0], string.ascii_uppercase, coord)
            self.assertTrue(1 <= int(coord[1:]) <= 26, coord)

    def test_lines_are_short(self):
        for coord, lines in quips.QUIPS.items():
            for line in lines:
                self.assertLessEqual(len(line), 60, f"{coord}: {line}")

    def test_t9_is_out(self):
        self.assertNotIn("T9", quips.QUIPS)


class Picking(unittest.TestCase):
    def setUp(self):
        quips._last.clear()

    def test_a_plain_square_gets_nothing(self):
        self.assertEqual(quips.pick("D4"), "")
        self.assertEqual(quips.pick(""), "")

    def test_k9_barks(self):
        self.assertIn(quips.pick("k9"), quips.QUIPS["K9"])

    def test_never_the_same_line_twice_running(self):
        rng = random.Random(1)
        for coord in quips.QUIPS:
            previous = quips.pick(coord, rng)
            for _ in range(30):
                line = quips.pick(coord, rng)
                self.assertNotEqual(line, previous, coord)
                previous = line

    def test_every_line_gets_used(self):
        rng = random.Random(2)
        seen = {quips.pick("F1", rng) for _ in range(200)}
        self.assertEqual(seen, set(quips.QUIPS["F1"]))

    def test_first_quip_skips_plain_squares(self):
        self.assertIn(quips.first_quip(["D4", "E5", "K9"]), quips.QUIPS["K9"])
        self.assertEqual(quips.first_quip(["D4", "E5"]), "")


@unittest.skipUnless(HAS_PILLOW, "Pillow not installed (use .venv/bin/python)")
class InThePost(unittest.TestCase):
    def setUp(self):
        quips._last.clear()
        self.state = game.new_game(1, rng=random.Random(5), mine_budget=2)
        self.state.turn_number = 7

    def has_quip(self, text, coord):
        return any(line in text for line in quips.QUIPS[coord])

    def test_voting_turn_carries_the_quip(self):
        text = main.build_turn_text(self.state, "C4", None, "bot")
        self.assertTrue(self.has_quip(text, "C4"), text)
        self.assertLessEqual(len(text), 300)

    def test_a_plain_square_gets_no_extra_line(self):
        text = main.build_turn_text(self.state, "D4", None, "bot")
        for lines in quips.QUIPS.values():
            for line in lines:
                self.assertNotIn(line, text)

    def test_knockout_turn_carries_the_quip(self):
        plays = [main.Play("did:a", "a.bsky.social", "D4", game.SAFE, 3),
                 main.Play("did:b", "b.bsky.social", "B4", game.SAFE, 2)]
        text = main.build_knockout_turn_text(self.state, plays)
        self.assertTrue(self.has_quip(text, "B4"), text)
        self.assertLessEqual(len(text), 300)

    def test_the_quip_gives_way_before_the_prompt(self):
        """A crowded turn has no room for a joke; the prompt must survive."""
        plays = [main.Play(f"did:{i}", f"averylongplayerhandle{i}.bsky.social",
                           "C4", game.SAFE, 9 - i) for i in range(12)]
        text = main.build_knockout_turn_text(self.state, plays)
        self.assertLessEqual(len(text), 300)
        self.assertIn("min.", text)
        self.assertIn("🏅", text)

    def test_a_long_explanation_keeps_the_post_in_limits(self):
        text = main.build_turn_text(self.state, "I8", None, "bot",
                                    why="x " * 200)
        self.assertLessEqual(len(text), 300)


if __name__ == "__main__":
    unittest.main()
