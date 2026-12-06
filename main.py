"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single hand-written roast of my own Wi-Fi network to
``entry.txt`` inside the output directory. The output directory comes
from the ``MAKEFUN_OUTPUT_DIR`` environment variable and defaults to
``/output``. The file is created with mode 0644; this program never
changes permissions on the output directory itself.
"""

import os

LINE = (
    "My Wi-Fi shows full bars then abandons me mid-sentence, a coward "
    "that only works in the corner by the router and dies the moment "
    "I sit down to work."
)


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("roast line is empty")
    if len(text) > 180:
        raise SystemExit(f"roast line is {len(text)} chars, over the 180 limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(text)
    # os.open's mode is masked by the process umask, so set the file
    # mode explicitly. This chmod touches only the file we just wrote,
    # never the output directory itself.
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
