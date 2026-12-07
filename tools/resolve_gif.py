"""Turn Tenor page links into entries for gifs.py.

    .venv/bin/python tools/resolve_gif.py https://tenor.com/view/some-gif-123 ...

For each page it prints a ready-to-paste `Gif(...)` line: the full GIF on
media.tenor.com (the id ending AAAAC, which is the only form Bluesky's app
plays inline), its real pixel size read from the GIF header, Tenor's own
description of it for alt text, and the still preview for the thumbnail.
Uses curl, so it works whatever certificates Python was built with.
"""

from __future__ import annotations

import html
import json
import re
import subprocess
import sys
import urllib.parse


def _get(url: str, byte_range: str = "") -> bytes:
    cmd = ["curl", "-sfL", "-m", "30", "-A", "Mozilla/5.0", url]
    if byte_range:
        cmd[1:1] = ["-r", byte_range]
    result = subprocess.run(cmd, capture_output=True)
    if result.returncode:
        raise IOError(f"curl exit {result.returncode} for {url}")
    return result.stdout


def _meta(page: str, prop: str) -> str:
    match = re.search(rf'<meta[^>]+property="{re.escape(prop)}"[^>]+content="([^"]*)"',
                      page)
    return html.unescape(match.group(1)) if match else ""


def resolve(view: str) -> dict:
    page = _get(view).decode("utf-8", "replace")
    image = _meta(page, "og:image")
    match = re.match(r"https://media\d*\.tenor\.com/(?:m/)?([^/]+)AAAA./([^/?]+\.gif)",
                     image)
    if not match:
        raise ValueError(f"no GIF on {view}: {image!r}")
    base, name = match.groups()
    gif = f"https://media.tenor.com/{base}AAAAC/{name}"
    head = _get(gif, "0-15")
    if head[:3] != b"GIF":
        raise ValueError(f"{gif} is not a GIF")
    width = int.from_bytes(head[6:8], "little")
    height = int.from_bytes(head[8:10], "little")
    alt = ""
    for tag in re.findall(r"<img[^>]+>", page):
        if base in tag:
            found = re.search(r'alt="([^"]*)"', tag)
            if found and found.group(1).strip():
                alt = html.unescape(found.group(1)).strip()
                break
    alt = alt or _meta(page, "og:title").split(" - ")[0]
    oembed = json.loads(_get("https://tenor.com/oembed?url="
                             + urllib.parse.quote(view, safe="")))
    return {"view": view, "url": gif, "width": width, "height": height,
            "alt": alt, "thumb": oembed.get("thumbnail_url", "")}


def main(urls: list) -> int:
    failed = 0
    for url in urls:
        try:
            g = resolve(url)
        except Exception as exc:
            print(f"# FAILED {url}: {exc}", file=sys.stderr)
            failed += 1
            continue
        print(f"        # {g['view']}")
        print(f"        Gif({g['url']!r}, {g['width']}, {g['height']},\n"
              f"            {g['alt']!r},\n            {g['thumb']!r}),")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
