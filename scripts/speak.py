#!/usr/bin/env python3
"""Generate natural-sounding speech from text using edge-tts.

Usage:
    python speak.py --text "要念的内容" --output "小布说.mp3"
    python speak.py --text-file input.txt --output "小布说.mp3"

Features:
    - Auto-installs edge-tts if missing
    - Splits long text into chunks and merges into one mp3
    - Default voice: zh-CN-XiaoxiaoNeural (warm female, Chinese)
"""

import argparse
import asyncio
import os
import subprocess
import sys
import tempfile
from datetime import datetime


DEFAULT_VOICE = "zh-CN-XiaoxiaoNeural"
MAX_CHUNK = 450  # characters per chunk; keeps edge-tts requests reliable


def ensure_edge_tts():
    """Import edge-tts, installing it automatically if absent."""
    try:
        import edge_tts
        return edge_tts
    except ImportError:
        print("edge-tts not found, installing...", file=sys.stderr)
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "edge-tts", "--quiet"]
        )
        import edge_tts
        return edge_tts


def split_text(text, max_len=MAX_CHUNK):
    """Split text on Chinese/English sentence boundaries, then by length."""
    import re
    parts = re.split(r"(?<=[。！？!?；;\n])", text)
    chunks, buf = [], ""
    for part in parts:
        if not part:
            continue
        if len(buf) + len(part) <= max_len:
            buf += part
        else:
            if buf:
                chunks.append(buf)
            while len(part) > max_len:
                chunks.append(part[:max_len])
                part = part[max_len:]
            buf = part
    if buf:
        chunks.append(buf)
    return chunks or [text]


async def _render(edge_tts, chunks, voice, tmp_dir):
    """Render each chunk to a temp mp3 and return their paths in order."""
    paths = []
    for i, chunk in enumerate(chunks):
        path = os.path.join(tmp_dir, f"chunk_{i:04d}.mp3")
        communicate = edge_tts.Communicate(chunk, voice)
        await communicate.save(path)
        paths.append(path)
    return paths


def merge_mp3(paths, output):
    """Concatenate mp3 files into a single playable file."""
    with open(output, "wb") as out:
        for path in paths:
            with open(path, "rb") as src:
                out.write(src.read())


def main():
    parser = argparse.ArgumentParser(description="Generate speech audio from text.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", help="Text to speak")
    group.add_argument("--text-file", help="Path to a UTF-8 file containing the text")
    parser.add_argument("--output", default=None,
                        help="Output mp3 path. Default: 小布说_HHMMSS.mp3 (unique name avoids player caching)")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help="edge-tts voice id")
    args = parser.parse_args()

    # Unique default filename prevents media players from caching a stale file
    if args.output is None:
        args.output = f"小布说_{datetime.now().strftime('%H%M%S')}.mp3"

    text = args.text if args.text is not None else open(
        args.text_file, "r", encoding="utf-8"
    ).read()
    text = text.strip()
    if not text:
        print("Error: empty text", file=sys.stderr)
        sys.exit(1)

    edge_tts = ensure_edge_tts()
    chunks = split_text(text)

    out_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(out_dir, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp_dir:
        paths = asyncio.run(_render(edge_tts, chunks, args.voice, tmp_dir))
        if len(paths) == 1:
            os.replace(paths[0], args.output)
        else:
            merge_mp3(paths, args.output)

    size = os.path.getsize(args.output)
    print(f"OK: {args.output} ({size} bytes, {len(chunks)} chunk(s), {args.voice})")


if __name__ == "__main__":
    main()
