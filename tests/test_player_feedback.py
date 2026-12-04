"""Three reports from players on 3 December 2026.

* @lhbm replied "Flag I2⏎I1" and both cells were flagged: the line break was
  read as a connector, so the flag carried to I1 instead of I1 being opened.
* @pxleyes replied "K1⏎K3⏎K6⏎K7" and heard nothing. Four cells and no
  choosing word was not a vote, and the bot said so to nobody. Now the first
  hidden cell of a list is the move, and the player is told only one
  counted. The reply also
  landed in the second between the turn's replies being read and the next
  post going up, which the stale-post check counted as "still live".
* @calamityandrew asked for the 💥 reply to say which turn you are back on,
  and for a reply, with a link, when you are.
"""

import os
import tempfile
import unittest

from helpers import config, db, game, main, votes

import bluesky


def reply(did, text, when="2026-12-03T21:36:00+00:00", uri=None,
          indexed_at=""):
    return votes.Reply(did=did, handle=f"{did}.bsky.social", text=text,
                       uri=uri or f"at://{did}/app.bsky.feed.post/{when}",
                       cid="c", created_at=when, indexed_at=indexed_at)


class LineBreaksEndAnInstruction(unittest.TestCase):
    def test_flag_then_a_new_line_opens_the_second_cell(self):
        text = "Flag I2\nI1"
        self.assertEqual(votes.parse_flags(text, 11, 11), ({"I2"}, set()))
        self.assertEqual(votes.parse_vote(text, 11, 11), "I1")

    def test_a_trailing_newline_cannot_join_either(self):
        self.assertEqual(votes.parse_vote("I1\nflag I2", 11, 11), "I1")
        self.assertEqual(votes.parse_flags("I1\nflag I2", 11, 11),
                         ({"I2"}, set()))

    def test_a_flag_list_on_one_line_still_carries(self):
        self.assertEqual(votes.parse_flags("flag C3, D5 and E6", 11, 11),
                         ({"C3", "D5", "E6"}, set()))
        self.assertEqual(votes.parse_flags("C3 and D4 are mines", 11, 11),
                         ({"C3", "D4"}, set()))


class SeveralCellsAndNoChoice(unittest.TestCase):
    def test_a_list_of_cells_counts_as_its_first(self):
        text = "K1\nK3\nK6\nK7"
        self.assertIsNone(votes.parse_vote(text, 11, 11))
        self.assertEqual(votes.ambiguous_picks(text, 11, 11),
                         ["K1", "K3", "K6", "K7"])
        self.assertTrue(votes.is_actionable(text, 11, 11))
        replies = [reply("p", text)]
        self.assertEqual(votes.collect(replies, set(), 11, 11)[0], {"p": "K1"})
        self.assertEqual(votes.tally(replies, set(), 11, 11).coord, "K1")
        (move,) = votes.moves(replies, set(), 11, 11)
        self.assertEqual(move.coord, "K1")

    def test_open_cells_are_skipped_for_the_first_hidden_one(self):
        replies = [reply("p", "K1\nK3\nK6")]
        (move,) = votes.moves(replies, {"K1"}, 11, 11)
        self.assertEqual(move.coord, "K3")
        (got, coord, listed), = votes.list_votes(replies, {"K1"}, 11, 11)
        self.assertEqual((coord, listed), ("K3", ["K1", "K3", "K6"]))
        self.assertEqual(votes.moves(replies, {"K1", "K3", "K6"}, 11, 11), [])
        self.assertEqual(votes.list_votes(replies, {"K1", "K3", "K6"},
                                          11, 11), [])

    def test_a_question_to_the_others_is_still_just_chat(self):
        text = "who wants to fall on the H1/H2 sword"
        self.assertEqual(votes.ambiguous_picks(text, 11, 11), [])
        self.assertEqual(votes.moves([reply("p", text)], set(), 11, 11), [])

    def test_a_clear_vote_is_not_a_list(self):
        self.assertEqual(votes.ambiguous_picks("A1 or B2, probably B2",
                                               11, 11), [])
        self.assertEqual(votes.ambiguous_picks("flag C3, open D4", 11, 11),
                         [])

    def test_a_later_clear_vote_wins_and_needs_no_notice(self):
        replies = [reply("p", "K1 K3 K6", "2026-12-03T21:10:00+00:00"),
                   reply("p", "K3", "2026-12-03T21:11:00+00:00")]
        self.assertEqual(votes.collect(replies, set(), 11, 11)[0], {"p": "K3"})
        self.assertEqual(votes.list_votes(replies, set(), 11, 11), [])

    def test_a_cancelled_list_is_withdrawn(self):
        replies = [reply("p", "K1 K3", "2026-12-03T21:10:00+00:00"),
                   reply("p", "cancel K1", "2026-12-03T21:11:00+00:00")]
        self.assertEqual(votes.collect(replies, set(), 11, 11)[0], {})
        self.assertEqual(votes.list_votes(replies, set(), 11, 11), [])

    def test_a_list_after_an_open_cell_vote_gets_no_open_cell_notice(self):
        replies = [reply("p", "K1", "2026-12-03T21:10:00+00:00"),
                   reply("p", "K3 K6", "2026-12-03T21:11:00+00:00")]
        self.assertEqual(votes.unplayable_votes(replies, {"K1"}, 11, 11), [])

    def test_the_reply_fits_and_says_which_cell(self):
        listed = ["K1", "K3", "K6", "K7", "A1", "B2", "C3", "D4"]
        for knockout in (True, False):
            old = config.KNOCKOUT
            config.KNOCKOUT = knockout
            try:
                first = main.build_one_cell_reply("K1", listed)
                later = main.build_one_cell_reply("K3", listed)
            finally:
                config.KNOCKOUT = old
            self.assertIn("K1, K3, K6, K7, A1 and B2 and more", first)
            self.assertIn("K1, the first.", first)
            self.assertIn("K3, the first still hidden", later)
            self.assertIn("one cell can be opened per turn" if knockout
                          else "one vote per turn", first)
            self.assertLessEqual(len(later), 300)


class Posting(unittest.TestCase):
    def setUp(self):
        self._db = config.DB_PATH
        config.DB_PATH = os.path.join(tempfile.mkdtemp(), "feedback.db")
        db.init_db()
        self.sent = []
        self._real = (bluesky.post_reply, bluesky.get_replies,
                      bluesky.own_did, bluesky.notified_replies)
        bluesky.post_reply = lambda text, **kw: (
            self.sent.append((text, kw)) or f"at://bot/r{len(self.sent)}")
        bluesky.own_did = lambda: "did:bot"
        self.replies_by_post = {}
        bluesky.get_replies = lambda uri: self.replies_by_post.get(uri, [])
        bluesky.notified_replies = lambda uris: {}

    def tearDown(self):
        config.DB_PATH = self._db
        (bluesky.post_reply, bluesky.get_replies,
         bluesky.own_did, bluesky.notified_replies) = self._real

    def state(self, live="at://bot/turn11"):
        state = game.GameState(game_id=7, rows=11, cols=11, mine_count=1,
                               mine_cells={(0, 0)})
        state.last_post_uri = live
        return state

    def test_a_list_is_answered_once(self):
        replies = [reply("p", "K1\nK3\nK6\nK7")]
        for _ in range(3):
            main._notify_list_votes(self.state(), replies, set(), 10)
        self.assertEqual(len(self.sent), 1)
        self.assertIn("K1, K3, K6 and K7", self.sent[0][0])
        self.assertIn("K1, the first", self.sent[0][0])
        self.assertEqual(self.sent[0][1]["parent_uri"], replies[0].uri)

    def test_a_benched_player_gets_no_list_notice(self):
        old = config.KNOCKOUT
        config.KNOCKOUT = True
        try:
            state = self.state()
            state.turn_number = 8
            db.eliminate(state.game_id, "p", "p.bsky.social", "A1", 7)
            main._notify_list_votes(state, [reply("p", "K1 K3")], set(), 10)
        finally:
            config.KNOCKOUT = old
        self.assertEqual(self.sent, [])

    def seed(self, read_at):
        for uri, when in (("at://bot/turn10", "21:06:21"),
                          ("at://bot/turn11", "21:36:24")):
            db.record_post(uri, "turn", game_id=7)
            with db._connect() as conn:
                conn.execute("UPDATE posts SET created_at = ? WHERE uri = ?",
                             (f"2026-12-03 {when}", uri))
        if read_at:
            with db._connect() as conn:
                conn.execute("UPDATE posts SET read_at = ? WHERE uri = ?",
                             (f"2026-12-03 {read_at}", "at://bot/turn10"))

    def test_a_reply_between_the_read_and_the_next_post_is_answered(self):
        self.seed(read_at="21:36:21.500")
        late = reply("p", "K1\nK3\nK6\nK7", "2026-12-03T21:36:22.793Z",
                     indexed_at="2026-12-03T21:36:22.900Z")
        self.replies_by_post["at://bot/turn10"] = [late]
        main._notify_stale_post_replies(self.state(), 10)
        self.assertEqual(len(self.sent), 1)
        self.assertIn("earlier turn's post", self.sent[0][0])

    def test_a_reply_the_read_saw_is_not_called_late(self):
        # Its author's clock runs fast, but Bluesky saw it before the read.
        self.seed(read_at="21:36:21.500")
        seen = reply("p", "K3", "2026-12-03T21:36:30Z",
                     indexed_at="2026-12-03T21:36:20Z")
        self.replies_by_post["at://bot/turn10"] = [seen]
        main._notify_stale_post_replies(self.state(), 10)
        self.assertEqual(self.sent, [])

    def test_without_a_read_time_the_next_post_still_decides(self):
        self.seed(read_at=None)
        self.replies_by_post["at://bot/turn10"] = [
            reply("p", "K3", "2026-12-03T21:36:22.793Z")]
        main._notify_stale_post_replies(self.state(), 10)
        self.assertEqual(self.sent, [])

    def test_reading_a_post_records_when(self):
        db.record_post("at://bot/turn10", "turn", game_id=7)
        db.mark_post_read("at://bot/turn10")
        post, = db.get_posts(7)
        self.assertTrue(main._as_utc(post["read_at"]))

    # -- back in ------------------------------------------------------------

    def bench(self, turn=7):
        move = reply("andrew", "A2 YOLO", uri="at://andrew/app.bsky.feed.post/a2")
        db.eliminate(7, "andrew", "andrew.bsky.social", "A2", turn, reply=move)
        return move

    def test_the_player_is_told_once_when_the_bench_ends(self):
        old = config.ELIMINATION_TURNS
        config.ELIMINATION_TURNS = 4
        try:
            move = self.bench(turn=7)
            state = self.state()
            for turn in (8, 9, 10):
                state.turn_number = turn
                main._notify_returning_players(state, "at://bot/x")
            self.assertEqual(self.sent, [])
            state.turn_number = 11
            post = "at://did:plc:bot/app.bsky.feed.post/3n3saam2kor26"
            main._notify_returning_players(state, post)
            main._notify_returning_players(state, post)
        finally:
            config.ELIMINATION_TURNS = old
        self.assertEqual(len(self.sent), 1)
        text, kw = self.sent[0]
        self.assertEqual(kw["parent_uri"], move.uri)
        self.assertIn("Turn 11 post", text)
        self.assertIn("https://bsky.app/profile/did:plc:bot/post/3n3saam2kor26",
                      text)
        self.assertLessEqual(len(text), 300)

    def test_a_second_mine_moves_the_return(self):
        old = config.ELIMINATION_TURNS
        config.ELIMINATION_TURNS = 4
        try:
            self.bench(turn=7)
            self.bench(turn=12)
            state = self.state()
            state.turn_number = 11
            main._notify_returning_players(state, "at://bot/x")
            self.assertEqual(self.sent, [])
            state.turn_number = 16
            main._notify_returning_players(state, "at://bot/x")
        finally:
            config.ELIMINATION_TURNS = old
        self.assertEqual(len(self.sent), 1)

    def test_a_whole_board_bench_has_no_return(self):
        old = config.ELIMINATION_TURNS
        config.ELIMINATION_TURNS = 0
        try:
            self.bench(turn=7)
            state = self.state()
            state.turn_number = 7
            main._notify_returning_players(state, "at://bot/x")
            text = main._bench_line(state)
        finally:
            config.ELIMINATION_TURNS = old
        self.assertEqual(self.sent, [])
        self.assertIn("rest of this board", text)

    def test_the_mine_reply_names_the_post_to_come_back_to(self):
        old = config.ELIMINATION_TURNS
        config.ELIMINATION_TURNS = 4
        try:
            state = self.state()
            state.turn_number = 7
            play = main.Play("andrew", "andrew.bsky.social", "A2", game.MINE,
                             reply_uri="at://andrew/x", reply_cid="c")
            text = main.build_knockout_credit_reply(state, play, 18, 4838)
        finally:
            config.ELIMINATION_TURNS = old
        self.assertIn("out for 4 turns, back from the Turn 11 post", text)
        self.assertIn("reply here then", text)

    def test_the_bench_matches_the_post_named(self):
        # Out on 7 for 4: replies to the Turn 10 post are still held, and
        # replies to the Turn 11 post (turn 12's moves) are played.
        db.eliminate(7, "andrew", "andrew.bsky.social", "A2", 7)
        self.assertIn("andrew", db.benched(7, 11, 4))
        self.assertNotIn("andrew", db.benched(7, 12, 4))


class Links(unittest.TestCase):
    def test_web_url_and_its_facet(self):
        url = bluesky.web_url("at://did:plc:abc/app.bsky.feed.post/3xyz")
        self.assertEqual(url, "https://bsky.app/profile/did:plc:abc/post/3xyz")
        text = f"🟢 back\n{url}\n#Minesweeper"
        links = [f for f in bluesky.facet_ranges(text) if f[0] == "link"]
        (_, value, start, end), = links
        self.assertEqual(value, url)
        self.assertEqual(text.encode()[start:end].decode(), url)
        self.assertTrue(bluesky.build_facets(text))

    def test_web_url_of_nothing_is_nothing(self):
        self.assertEqual(bluesky.web_url(""), "")


if __name__ == "__main__":
    unittest.main()
