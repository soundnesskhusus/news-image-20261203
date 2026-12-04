"""Entry point for the 4 December 2026 (evening edition) news-image entry.

Stdlib only: the grader runs a stock python:3.13 image with no Pillow,
so this program never draws anything. It finds the pre-built entry.png
next to this file, verifies it is a whole 1024x1024 RGB PNG (signature,
chunk CRCs, IHDR fields, IDAT inflate), copies the exact bytes to
MAKEFUN_OUTPUT_DIR (or /output), then re-reads the copy and proves it
is byte-identical. Any failure exits non-zero with a plain message.
"""
import hashlib
import os
import struct
import sys
import zlib

EXPECTED_W, EXPECTED_H = 1024, 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def fail(message):
    sys.stderr.write("main.py: %s\n" % message)
    sys.exit(1)


def check_chunks(data):
    """Walk the PNG chunk list, verifying every CRC and the IHDR."""
    if data[:8] != PNG_MAGIC:
        fail("entry.png: bad PNG signature")
    pos = 8
    seen_ihdr = False
    seen_iend = False
    idat_total = 0
    while pos < len(data):
        if pos + 8 > len(data):
            fail("entry.png: truncated chunk header")
        length, ctype = struct.unpack(">I4s", data[pos:pos + 8])
        end = pos + 8 + length + 4
        if end > len(data):
            fail("entry.png: truncated %s chunk" % ctype.decode("latin-1"))
        body = data[pos + 8:pos + 8 + length]
        want = zlib.crc32(ctype + body) & 0xFFFFFFFF
        got = struct.unpack(">I", data[pos + 8 + length:end])[0]
        if want != got:
            fail("entry.png: bad CRC in %s chunk" % ctype.decode("latin-1"))
        if ctype == b"IHDR":
            if seen_ihdr:
                fail("entry.png: duplicate IHDR")
            seen_ihdr = True
            width, height, depth, colour = struct.unpack(">IIBB", body[:10])
            if (width, height) != (EXPECTED_W, EXPECTED_H):
                fail("entry.png: size %dx%d, want 1024x1024"
                     % (width, height))
            if depth != 8 or colour not in (2, 6):
                fail("entry.png: bit depth %d colour type %d, want 8-bit "
                     "RGB/RGBA" % (depth, colour))
        elif ctype == b"IDAT":
            idat_total += length
        elif ctype == b"IEND":
            seen_iend = True
            if end != len(data):
                fail("entry.png: trailing bytes after IEND")
        pos = end
    if not seen_ihdr:
        fail("entry.png: missing IHDR")
    if not seen_iend:
        fail("entry.png: missing IEND")
    return idat_total


def inflate_check(data, idat_total):
    """Inflate the concatenated IDAT stream and check its pixel size."""
    raw = bytearray()
    pos = 8
    while pos < len(data):
        length, ctype = struct.unpack(">I4s", data[pos:pos + 8])
        if ctype == b"IDAT":
            raw += data[pos + 8:pos + 8 + length]
        pos += 8 + length + 4
    try:
        pixels = zlib.decompress(bytes(raw))
    except zlib.error as exc:
        fail("entry.png: IDAT does not inflate: %s" % exc)
    # Each scanline is 1 filter byte + width * channels (3 or 4).
    width, height, depth, colour = struct.unpack(
        ">IIBB", data[16:26])
    channels = 3 if colour == 2 else 4
    want = height * (1 + width * channels)
    if len(pixels) != want:
        fail("entry.png: inflated %d bytes, want %d" % (len(pixels), want))
    return len(pixels)


def deliver(data):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        fail("cannot create output dir %s: %s" % (out_dir, exc))
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as fh:
        fh.write(data)
    # The grader requires output files to be mode 0644 regardless of
    # the umask the program happens to run under.
    try:
        os.chmod(path, 0o644)
    except OSError as exc:
        fail("cannot chmod output file %s: %s" % (path, exc))
    with open(path, "rb") as fh:
        back = fh.read()
    if back != data:
        fail("output copy differs from entry.png")
    return path


def main():
    src = source_path()
    try:
        with open(src, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        fail("cannot read %s: %s" % (src, exc))
    if len(data) == 0:
        fail("entry.png is empty")
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    idat_total = check_chunks(data)
    if idat_total == 0:
        fail("entry.png: no IDAT data")
    inflate_check(data, idat_total)
    digest = hashlib.sha256(data).hexdigest()
    path = deliver(data)
    print("wrote %s (%d bytes, sha256 %s)" % (path, len(data), digest))


if __name__ == "__main__":
    main()
