"""Soundalike GIFs: K9 gets a dog, and a GIF never costs anybody a reply."""

import os
import random
import tempfile
import unittest
import urllib.parse
from types import SimpleNamespace

from helpers import config, db, game, main

import bluesky
import gifs
import quips


def plays_inline_on_bluesky(uri: str) -> bool:
    """Bluesky's app's own test for a Tenor GIF (parseTenorGif in
    social-app's embed-player.ts): media.tenor.com exactly, two path parts,
    an id containing AAAAC, and positive hh/ww. Anything else shows as a
    plain link card, not a playing GIF."""
    url = urllib.parse.urlparse(uri)
    if url.scheme != "https" or url.hostname != "media.tenor.com":
        return False
    parts = url.path.split("/")
    if len(parts) != 3 or not parts[1] or not parts[2]:
        return False
    if "AAAAC" not in parts[1]:
        return False
    query = urllib.parse.parse_qs(url.query)
    try:
        return (float(query["hh"][0]) > 0 and float(query["ww"][0]) > 0)
    except (KeyError, ValueError):
        return False


class TheTable(unittest.TestCase):
    def test_every_gif_plays_inline(self):
        for key, choices in gifs.GIFS.items():
            self.assertTrue(choices, key)
            for gif in choices:
                self.assertTrue(plays_inline_on_bluesky(bluesky.gif_uri(gif)),
                                f"{key}: {gif.url}")
                self.assertTrue(gif.url.endswith(".gif"), gif.url)

    def test_every_gif_has_alt_text_and_a_still(self):
        for key, choices in gifs.GIFS.items():
            for gif in choices:
                self.assertTrue(gif.alt.strip(), f"{key}: {gif.url}")
                self.assertNotIn("Click to view", gif.alt, key)
                self.assertTrue(gif.thumb.startswith("https://media.tenor.com/"),
                                f"{key}: {gif.thumb}")

    def test_every_key_is_a_soundalike_square_or_the_check(self):
        for key in gifs.GIFS:
            self.assertTrue(key in quips.QUIPS or key == gifs.CHECK, key)

    def test_no_gif_is_listed_twice_for_a_square(self):
        for key, choices in gifs.GIFS.items():
            urls = [g.url for g in choices]
            self.assertEqual(len(urls), len(set(urls)), key)

    def test_the_check_has_its_gif(self):
        self.assertTrue(gifs.GIFS[gifs.CHECK])


class Picking(unittest.TestCase):
    def setUp(self):
        quips._last_gif.clear()

    def test_a_square_without_one_gets_none(self):
        self.assertIsNone(quips.pick_gif("D4"))
        self.assertIsNone(quips.pick_gif(""))
        self.assertIsNone(quips.pick_gif("B12"), "B12 has a line but no GIF")

    def test_k9_gets_a_dog(self):
        self.assertIn(quips.pick_gif("k9"), gifs.GIFS["K9"])

    def test_never_the_same_gif_twice_running(self):
        rng = random.Random(3)
        for key, choices in gifs.GIFS.items():
            if len(choices) < 2:
                continue
            previous = quips.pick_gif(key, rng)
            for _ in range(20):
                gif = quips.pick_gif(key, rng)
                self.assertNotEqual(gif, previous, key)
                previous = gif

    def test_a_square_with_one_gif_still_gets_it(self):
        self.assertEqual(quips.pick_gif("A1"), quips.pick_gif("A1"))


class _FakeClient:
    def __init__(self):
        self.uploads, self.sent = [], []

    def upload_blob(self, data):
        from atproto_client.models.blob_ref import BlobRef, IpldLink
        self.uploads.append(data)
        return SimpleNamespace(blob=BlobRef(
            mime_type="image/png", size=len(data),
            ref=IpldLink(link=f"bafkreiblob{len(self.uploads)}")))

    def send_post(self, **kw):
        self.sent.append(kw)
        return SimpleNamespace(uri="at://bot/reply/1", cid="c")


class Embedding(unittest.TestCase):
    def setUp(self):
        import httpx
        self.httpx = httpx
        self._saved = (bluesky._client, config.POST_MODE, httpx.get,
                       dict(bluesky._gif_thumbs))
        bluesky._client = self.client = _FakeClient()
        bluesky._gif_thumbs.clear()
        config.POST_MODE = "live"
        self.fetched = []

        def fake_get(url, **kw):
            self.fetched.append(url)
            return SimpleNamespace(content=b"PNG", raise_for_status=lambda: None)
        httpx.get = fake_get
        self.gif = gifs.GIFS["K9"][0]

    def tearDown(self):
        (bluesky._client, config.POST_MODE, self.httpx.get, thumbs) = self._saved
        bluesky._gif_thumbs.clear()
        bluesky._gif_thumbs.update(thumbs)

    def test_the_embed_is_what_bluesky_plays(self):
        embed = bluesky.gif_embed(self.gif)
        ext = embed.external
        self.assertTrue(plays_inline_on_bluesky(ext.uri), ext.uri)
        self.assertEqual(ext.title, self.gif.alt)
        self.assertEqual(ext.description, f"ALT: {self.gif.alt}")
        self.assertEqual(ext.thumb.ref.link, "bafkreiblob1")

    def test_each_still_is_uploaded_once(self):
        bluesky.gif_embed(self.gif)
        bluesky.gif_embed(self.gif)
        self.assertEqual(len(self.client.uploads), 1)
        self.assertEqual(self.fetched, [self.gif.thumb])

    def test_a_missing_still_costs_only_the_thumbnail(self):
        def down(url, **kw):
            raise OSError("tenor is down")
        self.httpx.get = down
        embed = bluesky.gif_embed(self.gif)
        self.assertIsNone(embed.external.thumb)
        self.assertTrue(plays_inline_on_bluesky(embed.external.uri))

    def test_the_reply_carries_the_gif(self):
        bluesky.post_reply("🎯 You opened K9", "at://p/1", "cp", gif=self.gif)
        self.assertEqual(len(self.client.sent), 1)
        embed = self.client.sent[0]["embed"]
        self.assertEqual(embed.external.uri, bluesky.gif_uri(self.gif))

    def test_a_broken_gif_never_costs_the_reply(self):
        real = bluesky.gif_embed
        bluesky.gif_embed = lambda gif: (_ for _ in ()).throw(ValueError("x"))
        try:
            bluesky.post_reply("🎯 You opened K9", "at://p/1", "cp",
                               gif=self.gif)
        finally:
            bluesky.gif_embed = real
        self.assertEqual(len(self.client.sent), 1)
        self.assertIsNone(self.client.sent[0]["embed"])

    def test_no_gif_no_embed(self):
        bluesky.post_reply("🎯 You opened D4", "at://p/1", "cp")
        self.assertIsNone(self.client.sent[0]["embed"])
        self.assertEqual(self.client.uploads, [])


class DryRun(unittest.TestCase):
    def setUp(self):
        self._saved = (config.POST_MODE, config.DRY_DIR)
        config.POST_MODE = "dry"
        config.DRY_DIR = tempfile.mkdtemp()

    def tearDown(self):
        config.POST_MODE, config.DRY_DIR = self._saved

    def test_the_dry_run_shows_the_gif(self):
        gif = gifs.GIFS["C4"][0]
        bluesky.post_reply("🎯 You opened C4", "at://p/1", "cp", gif=gif)
        (name,) = [n for n in os.listdir(config.DRY_DIR) if n.endswith(".txt")]
        with open(os.path.join(config.DRY_DIR, name)) as handle:
            written = handle.read()
        self.assertIn(bluesky.gif_uri(gif), written)
        self.assertIn(gif.alt, written)


class EachPlayerGetsTheirOwn(unittest.TestCase):
    """Knockout: two players open two soundalike squares, two GIFs."""

    def setUp(self):
        quips._last_gif.clear()
        self._saved = (config.DB_PATH, bluesky.post_reply, main._remember)
        config.DB_PATH = os.path.join(tempfile.mkdtemp(), "gifs.db")
        db.init_db()
        self.state = game.new_game(1, rng=random.Random(5), mine_budget=2)
        self.state.turn_number = 7
        self.sent = []
        bluesky.post_reply = lambda text, **kw: (
            self.sent.append((text, kw)) or "at://reply/1")
        main._remember = lambda *a, **k: None

    def tearDown(self):
        config.DB_PATH, bluesky.post_reply, main._remember = self._saved

    def play(self, did, coord):
        return main.Play(did, f"{did[4:]}.bsky.social", coord, game.SAFE, 3,
                         reply_uri=f"at://{did}/x", reply_cid="c")

    def test_two_soundalikes_two_gifs_and_a_plain_square_none(self):
        main._credit_knockout_players(self.state, [
            self.play("did:a", "B4"), self.play("did:b", "C4"),
            self.play("did:c", "D4")])
        by_square = {text.split("opened ")[1][:2]: kw.get("gif")
                     for text, kw in self.sent}
        self.assertIn(by_square["B4"], gifs.GIFS["B4"])
        self.assertIn(by_square["C4"], gifs.GIFS["C4"])
        self.assertIsNone(by_square["D4"])


class TheCheckReply(unittest.TestCase):
    def test_the_check_gif_is_the_ice_cube_one(self):
        gif = quips.pick_gif(gifs.CHECK)
        self.assertIn("check yourself", gif.alt)


if __name__ == "__main__":
    unittest.main()
