import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_daily_pngs import SLOTS, validate


class DailyPngTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.files = {}
        for index, (slot, size) in enumerate(SLOTS.items()):
            path = Path(folder.name) / f"{slot}.png"
            Image.new("RGB", size, (index * 50, 90, 130)).save(path)
            self.files[slot] = path

    def test_accepts_four_distinct_pngs_at_exact_dimensions(self):
        self.assertEqual(validate(self.files), [])

    def test_rejects_missing_education_feed(self):
        del self.files["education_feed"]
        self.assertIn("education_feed: missing required PNG", validate(self.files))

    def test_rejects_swapped_story_and_feed_dimensions(self):
        path = self.files["meme_feed"]
        Image.new("RGB", SLOTS["meme_story"], (255, 0, 0)).save(path)
        self.assertTrue(any("expected 1080 × 1350" in error for error in validate(self.files)))

    def test_rejects_duplicate_pixels_with_different_encoding_and_name(self):
        with Image.open(self.files["meme_story"]) as image:
            image.save(self.files["education_story"], compress_level=1)
        self.assertIn("education_story: rendered pixels duplicate meme_story", validate(self.files))

    def test_rejects_jpeg_with_png_extension(self):
        Image.new("RGB", SLOTS["meme_story"]).save(self.files["meme_story"], format="JPEG")
        self.assertTrue(any("must be a PNG" in error for error in validate(self.files)))

    def test_rejects_truncated_png(self):
        path = self.files["meme_story"]
        path.write_bytes(path.read_bytes()[:45])
        self.assertTrue(any("cannot verify" in error for error in validate(self.files)))


if __name__ == "__main__":
    unittest.main()
