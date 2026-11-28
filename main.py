"""Saturday's World — entrypoint for the news-image-20261128 poster.

This script ships the finished poster for Saturday 28 November 2026: a
single 1024x1024 PNG that sums up the day's world news in forty stories
spread across seven regions — from Taiwan's election count and the WLFI
crash to a record night of drone warfare over Ukraine. The artwork itself
lives in entry.png next to this file; all this script does is check that
the image is a genuine, correctly sized PNG and place a copy where the
grader expects it.

Run it with ``python3 main.py``. It reads the destination folder from
the MAKEFUN_OUTPUT_DIR environment variable and falls back to /output.
"""

import os
import shutil
import struct
import sys
from pathlib import Path


def main() -> int:
    poster_dir = Path(__file__).resolve().parent
    source = poster_dir / "entry.png"

    if not source.is_file():
        print(f"error: could not find the poster image at {source}", file=sys.stderr)
        return 1

    raw = source.read_bytes()

    if len(raw) > 1_048_576:
        print(
            f"error: {source.name} is {len(raw)} bytes, over the 1048576-byte limit",
            file=sys.stderr,
        )
        return 1

    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        print(f"error: {source.name} does not begin with the PNG signature", file=sys.stderr)
        return 1

    if len(raw) < 33:
        print(f"error: {source.name} is too short to contain an IHDR chunk", file=sys.stderr)
        return 1

    first_length = struct.unpack(">I", raw[8:12])[0]
    first_kind = raw[12:16]
    if first_kind != b"IHDR" or first_length != 13:
        print(
            f"error: first chunk is {first_kind!r} of {first_length} bytes, "
            f"expected a 13-byte IHDR chunk",
            file=sys.stderr,
        )
        return 1

    wide, tall = struct.unpack(">II", raw[16:24])
    if wide != 1024 or tall != 1024:
        print(f"error: poster measures {wide}x{tall}, expected 1024x1024", file=sys.stderr)
        return 1

    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(source, target)

    shipped = target.read_bytes()
    if len(shipped) != len(raw):
        print(
            f"error: copy at {target} is {len(shipped)} bytes, "
            f"expected {len(raw)} bytes",
            file=sys.stderr,
        )
        return 1

    if shipped[:8] != b"\x89PNG\r\n\x1a\n":
        print(f"error: copy at {target} lost the PNG signature", file=sys.stderr)
        return 1

    shipped_wide, shipped_tall = struct.unpack(">II", shipped[16:24])
    if shipped_wide != 1024 or shipped_tall != 1024:
        print(
            f"error: copy at {target} measures {shipped_wide}x{shipped_tall}, "
            f"expected 1024x1024",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {target} ({len(raw)} bytes, 1024x1024)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
