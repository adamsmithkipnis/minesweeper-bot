"""The branded soundalike animations: every frame carries the handle."""

import os
import sys
import unittest

from helpers import config  # noqa: F401  (config must load before renderer)

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))), "tools"))

try:
    import soundalike_gifs
    import quips
    HAS_PILLOW = True
except ImportError:                                   # pragma: no cover
    HAS_PILLOW = False

ASSETS = os.path.join(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))), "assets", "gifs")


@unittest.skipUnless(HAS_PILLOW, "Pillow not installed (use .venv/bin/python)")
class BrandedGifs(unittest.TestCase):
    def test_every_animation_is_a_soundalike_square(self):
        for square in soundalike_gifs.GAGS:
            self.assertIn(square, quips.QUIPS)

    def test_every_animation_has_alt_text(self):
        for square in soundalike_gifs.GAGS:
            self.assertTrue(soundalike_gifs.alt_text(square).strip(), square)

    def test_it_holds_the_punchline_and_has_no_end_card(self):
        for square in soundalike_gifs.GAGS:
            frames, durations = soundalike_gifs.frames_for(square)
            self.assertEqual(len(frames), len(durations))
            self.assertEqual(durations[-1], soundalike_gifs.PUNCHLINE_HOLD_MS)
            self.assertEqual(len(frames), soundalike_gifs.INTRO
                             + soundalike_gifs.PRESS + soundalike_gifs.GAG)
            self.assertFalse(hasattr(soundalike_gifs, "end_card"))
            self.assertEqual(frames[0].size, (soundalike_gifs.W,
                                              soundalike_gifs.H))

    def test_drawing_is_deterministic(self):
        a, _ = soundalike_gifs.frames_for("K9")
        b, _ = soundalike_gifs.frames_for("K9")
        self.assertEqual([f.tobytes() for f in a], [f.tobytes() for f in b])

    def test_the_committed_gifs_exist_and_stay_small(self):
        for square in soundalike_gifs.GAGS:
            path = os.path.join(ASSETS, f"{square}.gif")
            self.assertTrue(os.path.exists(path), path)
            self.assertLess(os.path.getsize(path), 1024 * 1024, path)


if __name__ == "__main__":
    unittest.main()
