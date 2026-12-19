"""Replies that cannot count should say so, once, instead of vanishing.

The case that prompted this: someone replied "I'll take F6" to a turn post
that had gone stale two turns earlier, naming a cell that was already open.
Either fault alone dropped the vote, and the bot said nothing about either.
"""

import os
import tempfile
import unittest
from datetime import datetime, timedelta, timezone

from helpers import config, db, game, main, votes


def reply(did, text, when="2026-10-15T04:08:08+00:00", uri=None):
    return votes.Reply(did=did, handle=f"{did}.bsky.social", text=text,
                       uri=uri or f"at://{did}/{when}", cid="c",
                       created_at=when)


class OpenCellVotes(unittest.TestCase):
    OPEN = {"F6", "A1"}

    def dead(self, *replies):
        return [(r.did, c) for r, c in
                votes.unplayable_votes(list(replies), self.OPEN, 11, 11)]

    def test_a_vote_for_an_open_cell_is_reported(self):
        self.assertEqual(self.dead(reply("a", "I'll take F6")), [("a", "F6")])

    def test_a_vote_for_a_hidden_cell_is_not(self):
        self.assertEqual(self.dead(reply("a", "I'll take J3")), [])

    def test_a_player_with_a_valid_vote_is_not_bothered(self):
        self.assertEqual(self.dead(reply("a", "F6", "1"),
                                   reply("a", "actually J3", "2")), [])

    def test_a_valid_vote_then_a_dead_one_still_counts_the_valid_one(self):
        # collect() keeps the valid vote, so there is nothing to explain.
        self.assertEqual(self.dead(reply("a", "J3", "1"),
                                   reply("a", "F6", "2")), [])

    def test_chat_without_a_coordinate_is_not_a_vote(self):
        self.assertEqual(self.dead(reply("a", "nice board!")), [])

    def test_a_flag_on_an_open_cell_is_not_a_dead_vote(self):
        self.assertEqual(self.dead(reply("a", "flag F6")), [])

    def test_actionable_means_vote_or_flag(self):
        self.assertTrue(votes.is_actionable("F6", 11, 11))
        self.assertTrue(votes.is_actionable("flag C3", 11, 11))
        self.assertTrue(votes.is_actionable("unflag C3", 11, 11))
        self.assertFalse(votes.is_actionable("good luck everyone", 11, 11))


class Wording(unittest.TestCase):
    def test_notices_fit_a_post_and_name_the_fix(self):
        open_cell = main.build_open_cell_reply("F6")
        stale = main.build_stale_post_reply()
        self.assertIn("F6 is already open", open_cell)
        self.assertIn("newest board post", open_cell)
        self.assertIn("newest board post", stale)
        for text in (open_cell, stale):
            self.assertLessEqual(len(text.encode()), 300)


class Sending(unittest.TestCase):
    def setUp(self):
        self._db, self._mode = config.DB_PATH, config.POST_MODE
        config.DB_PATH = os.path.join(tempfile.mkdtemp(), "notices.db")
        db.init_db()
        self.sent = []
        self._real = (main.bluesky.post_reply, main.bluesky.get_replies,
                      main.bluesky.own_did, main.bluesky.notified_replies)
        main.bluesky.post_reply = lambda text, **kw: (
            self.sent.append((text, kw)) or f"at://bot/{len(self.sent)}")
        main.bluesky.own_did = lambda: "did:bot"
        self.replies_by_post = {}
        self.threads_read = []
        main.bluesky.get_replies = lambda uri: (
            self.threads_read.append(uri) or self.replies_by_post.get(uri, []))
        self.notified, self.asked_notified = {}, []
        main.bluesky.notified_replies = lambda uris: (
            self.asked_notified.append(list(uris))
            or {u: self.notified[u] for u in uris if u in self.notified})

    def tearDown(self):
        config.DB_PATH, config.POST_MODE = self._db, self._mode
        (main.bluesky.post_reply, main.bluesky.get_replies,
         main.bluesky.own_did, main.bluesky.notified_replies) = self._real

    def state(self):
        state = game.GameState(game_id=7, rows=11, cols=11, mine_count=1,
                               mine_cells={(0, 0)})
        state.last_post_uri = "at://bot/turn3"
        return state

    def seed_posts(self):
        """Three board posts; turn1 and turn2 are stale, turn3 is live."""
        for uri, kind, when in (("at://bot/turn1", "newgame", "10:00:00"),
                                ("at://bot/turn2", "turn", "10:30:00"),
                                ("at://bot/turn3", "turn", "11:00:00")):
            db.record_post(uri, kind, game_id=7)
            with db._connect() as conn:
                conn.execute("UPDATE posts SET created_at = ? WHERE uri = ?",
                             (f"2026-10-15 {when}", uri))

    def test_an_open_cell_vote_is_answered_once(self):
        state = self.state()
        replies = [reply("a", "I'll take F6")]
        for _ in range(3):                      # three ticks re-read it
            main._notify_open_cell_votes(state, replies, {"F6"}, 10)
        self.assertEqual(len(self.sent), 1)
        text, kw = self.sent[0]
        self.assertIn("F6 is already open", text)
        self.assertEqual(kw["parent_uri"], replies[0].uri)

    def test_a_failed_post_is_retried_next_tick(self):
        state = self.state()
        replies = [reply("a", "F6")]
        real = main.bluesky.post_reply

        def boom(*a, **k):
            raise RuntimeError("network")
        main.bluesky.post_reply = boom
        main._notify_open_cell_votes(state, replies, {"F6"}, 10)
        main.bluesky.post_reply = real
        main._notify_open_cell_votes(state, replies, {"F6"}, 10)
        self.assertEqual(len(self.sent), 1)

    def test_the_budget_caps_a_burst(self):
        state = self.state()
        replies = [reply(f"p{i}", "F6", f"2026-10-15T04:00:0{i}+00:00")
                   for i in range(5)]
        sent = main._notify_open_cell_votes(state, replies, {"F6"}, 2)
        self.assertEqual(sent, 2)
        main._notify_open_cell_votes(state, replies, {"F6"}, 10)
        self.assertEqual(len(self.sent), 5)     # the rest follow, none twice

    def test_a_late_reply_to_an_old_post_is_answered_once(self):
        self.seed_posts()
        late = reply("a", "I'll take J3", "2026-10-15T11:30:00+00:00")
        self.replies_by_post["at://bot/turn2"] = [late]
        state = self.state()
        main._notify_stale_post_replies(state, 10)
        main._notify_stale_post_replies(state, 10)
        self.assertEqual(len(self.sent), 1)
        self.assertIn("earlier turn's post", self.sent[0][0])
        self.assertEqual(self.sent[0][1]["parent_uri"], late.uri)

    def test_a_reply_made_while_that_post_was_live_is_left_alone(self):
        self.seed_posts()
        self.replies_by_post["at://bot/turn2"] = [
            reply("a", "J3", "2026-10-15T10:45:00+00:00"),   # live until 11:00
        ]
        self.replies_by_post["at://bot/turn1"] = [
            reply("b", "J3", "2026-10-15T10:20:00+00:00"),   # live until 10:30
        ]
        main._notify_stale_post_replies(self.state(), 10)
        self.assertEqual(self.sent, [])

    def test_chatter_and_the_bots_own_replies_are_not_answered(self):
        self.seed_posts()
        self.replies_by_post["at://bot/turn2"] = [
            reply("a", "good luck everyone", "2026-10-15T11:30:00+00:00"),
            reply("bot", "J3", "2026-10-15T11:30:00+00:00"),
        ]
        # The bot's DID in these fixtures is "bot"; own_did reports did:bot.
        main.bluesky.own_did = lambda: "bot"
        main._notify_stale_post_replies(self.state(), 10)
        self.assertEqual(self.sent, [])

    def seed_many_posts(self, count):
        """`count` board posts half an hour apart; the newest is live."""
        uris = [f"at://bot/t{n}" for n in range(1, count + 1)]
        for n, uri in enumerate(uris):
            db.record_post(uri, "newgame" if n == 0 else "turn", game_id=7)
            with db._connect() as conn:
                conn.execute("UPDATE posts SET created_at = ? WHERE uri = ?",
                             (f"2026-11-02 {n // 2:02d}:{30 * (n % 2):02d}:00",
                              uri))
        return uris

    def test_a_late_reply_far_behind_the_live_post_is_answered(self):
        # 2 November: "D7" went to Turn 13 while Turn 18 was live, five posts
        # back, and nothing answered it.
        uris = self.seed_many_posts(8)          # t8 is live, t3 is five back
        state = self.state()
        state.last_post_uri = uris[-1]
        late = reply("kifty", "D7", "2026-11-02T03:40:00+00:00")
        self.notified[uris[2]] = [late]
        main._notify_stale_post_replies(state, 10)
        main._notify_stale_post_replies(state, 10)
        self.assertEqual(len(self.sent), 1)
        self.assertEqual(self.sent[0][1]["parent_uri"], late.uri)
        # The four nearest stale posts are re-read; the rest are not.
        self.assertEqual(set(self.threads_read), set(uris[3:7]))
        self.assertEqual(set(self.asked_notified[0]), set(uris[:3]))

    def test_a_far_reply_made_while_its_post_was_live_is_left_alone(self):
        uris = self.seed_many_posts(8)
        state = self.state()
        state.last_post_uri = uris[-1]
        # t1 was live from 00:00 until t2 went up at 00:30.
        self.notified[uris[0]] = [reply("a", "J3", "2026-11-02T00:20:00+00:00")]
        main._notify_stale_post_replies(state, 10)
        self.assertEqual(self.sent, [])

    def seed_ended_board(self):
        """Board 6 ran 08:00-09:30 and ended; board 7 (seed_posts) is live."""
        for uri, kind, when in (("at://bot/b6t1", "newgame", "08:00:00"),
                                ("at://bot/b6t2", "turn", "08:30:00"),
                                ("at://bot/b6t3", "turn", "09:00:00"),
                                ("at://bot/b6end", "gameover", "09:30:00")):
            db.record_post(uri, kind, game_id=6)
            with db._connect() as conn:
                conn.execute("UPDATE posts SET created_at = ? WHERE uri = ?",
                             (f"2026-10-15 {when}", uri))
        self.seed_posts()

    def test_a_reply_to_a_finished_board_is_answered_once(self):
        # 2 November: E1 and J10 went to Board 105's Turn 14, hours after
        # Board 105 ended, and nothing answered either.
        self.seed_ended_board()
        late = [reply("perplexed", "E1", "2026-10-15T10:33:00+00:00"),
                reply("mariewest", "J10", "2026-10-15T11:39:00+00:00")]
        self.notified["at://bot/b6t2"] = late
        main._notify_stale_post_replies(self.state(), 10)
        main._notify_stale_post_replies(self.state(), 10)
        self.assertEqual([kw["parent_uri"] for _, kw in self.sent],
                         [r.uri for r in late])
        for text, _ in self.sent:
            self.assertIn("That board has ended", text)
            self.assertIn("Board 7 is live", text)
            self.assertLessEqual(len(text.encode()), 300)

    def test_its_old_posts_come_from_the_one_notification_read(self):
        self.seed_ended_board()
        main._notify_stale_post_replies(self.state(), 10)
        self.assertEqual(len(self.asked_notified), 1)
        self.assertTrue({"at://bot/b6t1", "at://bot/b6t3", "at://bot/b6end"}
                        <= set(self.asked_notified[0]))
        self.assertFalse(any(u.startswith("at://bot/b6")
                             for u in self.threads_read))

    def test_a_reply_made_while_the_old_board_was_live_is_left_alone(self):
        self.seed_ended_board()
        # b6t2 was live until b6t3 at 09:00; b6t3 until the board ended.
        self.notified["at://bot/b6t2"] = [
            reply("a", "E1", "2026-10-15T08:45:00+00:00")]
        self.notified["at://bot/b6t3"] = [
            reply("b", "J10", "2026-10-15T09:20:00+00:00")]
        main._notify_stale_post_replies(self.state(), 10)
        self.assertEqual(self.sent, [])

    def test_any_move_on_the_game_over_post_is_answered(self):
        self.seed_ended_board()
        self.notified["at://bot/b6end"] = [
            reply("a", "flag Q20", "2026-10-15T09:31:00+00:00"),  # a big board
            reply("b", "gg everyone", "2026-10-15T09:32:00+00:00")]
        main._notify_stale_post_replies(self.state(), 10)
        self.assertEqual(len(self.sent), 1)
        self.assertIn("That board has ended", self.sent[0][0])

    def seed_board_ended_ago(self, game_id, hours):
        """A one-turn board `game_id` whose game-over post went up `hours`
        ago, by the real clock the lookback window is judged on."""
        end = datetime.now(timezone.utc) - timedelta(hours=hours)
        for uri, kind, when in (
                (f"at://bot/b{game_id}t1", "newgame", end - timedelta(hours=1)),
                (f"at://bot/b{game_id}end", "gameover", end)):
            db.record_post(uri, kind, game_id=game_id)
            with db._connect() as conn:
                conn.execute("UPDATE posts SET created_at = ? WHERE uri = ?",
                             (when.strftime("%Y-%m-%d %H:%M:%S"), uri))

    def test_boards_past_the_lookback_are_not_asked_about(self):
        db.record_post("at://bot/ancient", "turn",
                       game_id=7 - 1 - main._ENDED_LOOKBACK)
        with db._connect() as conn:
            conn.execute("UPDATE posts SET created_at = ? WHERE uri = ?",
                         ("2026-10-01 00:00:00", "at://bot/ancient"))
        self.seed_posts()
        main._notify_stale_post_replies(self.state(), 10)
        self.assertNotIn("at://bot/ancient", self.asked_notified[0])

    def test_a_board_past_the_lookback_that_ended_recently_is_answered(self):
        # 16 December: "D16 / Flag C17, B16" went to Massive Monday's Turn 22
        # 40 hours after it ended. Three short boards had finished since, so
        # it was one board past the lookback, and nothing answered it.
        for game_id, hours in ((6, 4), (5, 15), (4, 26), (3, 38)):
            self.seed_board_ended_ago(game_id, hours)
        self.seed_posts()
        late = reply("pixelrory", "D16\nFlag C17, B16",
                     (datetime.now(timezone.utc) - timedelta(hours=1))
                     .isoformat())
        self.notified["at://bot/b3t1"] = [late]
        main._notify_stale_post_replies(self.state(), 10)
        self.assertEqual([kw["parent_uri"] for _, kw in self.sent], [late.uri])
        self.assertIn("That board has ended", self.sent[0][0])

    def test_a_board_past_the_lookback_that_ended_long_ago_is_not(self):
        for game_id, hours in ((6, 4), (5, 15), (4, 26), (3, 100)):
            self.seed_board_ended_ago(game_id, hours)
        self.seed_posts()
        main._notify_stale_post_replies(self.state(), 10)
        self.assertNotIn("at://bot/b3t1", self.asked_notified[0])
        self.assertIn("at://bot/b4t1", self.asked_notified[0])

    def test_the_window_never_reaches_past_the_hard_stop(self):
        self.seed_posts()
        state = self.state()
        state.game_id = main._ENDED_MAX_BOARDS + 10
        for back in range(main._ENDED_MAX_BOARDS + 3):
            self.seed_board_ended_ago(state.game_id - 1 - back, 1)
        uris = {p["uri"] for p, _ in main._ended_board_posts(state)}
        oldest = state.game_id - main._ENDED_MAX_BOARDS
        self.assertIn(f"at://bot/b{oldest}end", uris)
        self.assertNotIn(f"at://bot/b{oldest - 1}end", uris)

    def test_the_live_post_is_never_called_stale(self):
        self.seed_posts()
        self.replies_by_post["at://bot/turn3"] = [
            reply("a", "J3", "2026-10-15T11:30:00+00:00")]
        main._notify_stale_post_replies(self.state(), 10)
        self.assertEqual(self.sent, [])


if __name__ == "__main__":
    unittest.main()
