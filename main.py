"""Entry point for the 3 December 2026 news-image entry.

Renders the front page with draw.py, writes it to /output/entry.png
(or MAKEFUN_OUTPUT_DIR when set), and proves the file landed intact.
The render is fully deterministic, so the two grading runs write the
same bytes.
"""

import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import draw  # noqa: E402


def render_bytes():
    """Render the page to PNG bytes, in memory."""
    buf = io.BytesIO()
    draw.build(buf)
    return buf.getvalue()


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.png")

def check_png(path):
    """Confirm the written file is a whole 1024x1024 RGB PNG."""
    from PIL import Image

    with Image.open(path) as im:
        im.load()
        assert im.format == "PNG", "not a PNG: %r" % im.format
        assert im.size == (1024, 1024), "wrong size: %r" % (im.size,)
        assert im.mode == "RGB", "wrong mode: %r" % im.mode
    size = os.path.getsize(path)
    assert size <= 1048576, "over the 1 MiB cap: %d" % size
    return size


def main():
    first = render_bytes()
    second = render_bytes()
    assert first == second, "render is not deterministic"
    path = output_path()
    with open(path, "wb") as fh:
        fh.write(first)
    size = check_png(path)
    print("wrote %s (%d bytes, 1024x1024 RGB)" % (path, size))


if __name__ == "__main__":
    main()
