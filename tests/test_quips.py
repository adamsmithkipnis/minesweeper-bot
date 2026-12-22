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

    def test_e3_is_a_show(self):
        # 17 December: a player opened E3 and answered with a G4TV
        # "E3 2011 Live" GIF, the K9 "woof woof" all over again.
        self.assertIn(quips.pick("E3"), quips.QUIPS["E3"])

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


class _Vote:
    caller = None


def _any_quip(text):
    return [line for lines in quips.QUIPS.values() for line in lines
            if line in text]


@unittest.skipUnless(HAS_PILLOW, "Pillow not installed (use .venv/bin/python)")
class InTheReply(unittest.TestCase):
    """The quip answers the player's own move, never the board post."""

    def setUp(self):
        quips._last.clear()
        self.state = game.new_game(1, rng=random.Random(5), mine_budget=2)
        self.state.turn_number = 7

    def play(self, coord, did="did:a", result=game.SAFE):
        return main.Play(did, f"{did[4:]}.bsky.social", coord, result, 3,
                         reply_uri=f"at://{did}/x", reply_cid="c")

    def test_the_board_post_never_carries_one(self):
        """Live on 29 Nov: the joke read as part of the next board."""
        voting = main.build_turn_text(self.state, "C4", None, "bot")
        knockout = main.build_knockout_turn_text(
            self.state, [self.play("K9"), self.play("C4", "did:b")])
        self.assertEqual(_any_quip(voting), [], voting)
        self.assertEqual(_any_quip(knockout), [], knockout)

    def test_voting_caller_gets_the_quip(self):
        text = main.build_credit_reply(self.state, "C4", _Vote(), 5, 5, 50)
        self.assertTrue(set(_any_quip(text)) & set(quips.QUIPS["C4"]), text)
        self.assertIn("+5 points", text)
        self.assertLessEqual(len(text), 300)

    def test_each_knockout_player_gets_their_own(self):
        b4 = main.build_knockout_credit_reply(self.state, self.play("B4"),
                                              10, 100)
        k9 = main.build_knockout_credit_reply(
            self.state, self.play("K9", "did:b"), 10, 100)
        self.assertTrue(set(_any_quip(b4)) <= set(quips.QUIPS["B4"])
                        and _any_quip(b4), b4)
        self.assertTrue(set(_any_quip(k9)) <= set(quips.QUIPS["K9"])
                        and _any_quip(k9), k9)

    def test_the_quip_sits_under_the_move(self):
        text = main.build_knockout_credit_reply(self.state, self.play("C4"),
                                                10, 100)
        lines = text.splitlines()
        self.assertIn("C4", lines[0])
        self.assertIn(lines[1], quips.QUIPS["C4"])

    def test_a_plain_square_gets_nothing(self):
        text = main.build_knockout_credit_reply(self.state, self.play("D4"),
                                                10, 100)
        self.assertEqual(_any_quip(text), [])

    def test_the_score_always_wins_the_room(self):
        """A first move's welcome line and huge totals leave no room: the
        quip gives way and the totals survive."""
        for coord in quips.QUIPS:
            text = main.build_knockout_credit_reply(
                self.state, self.play(coord), 10 ** 9, 10 ** 12,
                first_move=True)
            self.assertLessEqual(len(text), 300, coord)
            self.assertIn("All time:", text, coord)
            text = main.build_credit_reply(self.state, coord, _Vote(),
                                           10 ** 6, 10 ** 9, 10 ** 12,
                                           first_move=True)
            self.assertLessEqual(len(text), 300, coord)
            self.assertIn("All time:", text, coord)


if __name__ == "__main__":
    unittest.main()
