"""Tests for what this fork adds (see FORK.md). They need no deck."""
import io
import sys
import unittest
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "io.github.kastro5.ulanzi-d200.sdPlugin"))
import d200x_plugin as plugin  # noqa: E402


def png(size, colour):
    out = io.BytesIO()
    Image.new("RGB", size, colour).save(out, format="PNG")
    return out.getvalue()


class Overlay(unittest.TestCase):
    def render(self, size):
        raw = plugin.render_overlay(png(size, (255, 0, 0)), png((196, 196), (0, 0, 255)))
        return Image.open(io.BytesIO(raw)).convert("RGB")

    def test_square_picture_is_centred_over_the_background(self):
        image = self.render((196, 196))
        self.assertEqual(image.size, (plugin.ICON_SIZE, plugin.ICON_SIZE))
        self.assertEqual(image.getpixel((98, 98)), (255, 0, 0))
        self.assertEqual(image.getpixel((5, 98)), (0, 0, 255))

    def test_wide_picture_fills_the_screen(self):
        self.assertEqual(self.render((458, 196)).getpixel((5, 98)), (255, 0, 0))


if __name__ == "__main__":
    unittest.main()
