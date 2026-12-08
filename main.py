"""One-Shot TypeScript Prompt Formula entry: deterministic writer for make.fun.

The formula is ROLE + TYPES + CONSTRAINTS + EXAMPLE + TESTS: one paste-ready
prompt that gets a clean, zero-bug TypeScript app out of an AI coding agent
in a single pass, with proof before it calls the app shipped.
"""

import os
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def load_entry() -> str:
    text = ENTRY.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry must be 1-600 chars, got {len(text)}")
    return text


def main() -> None:
    text = load_entry()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "entry.txt"
    out.write_text(text, encoding="utf-8")
    if out.read_text(encoding="utf-8") != text:
        raise ValueError(f"read-back mismatch in {out}")
    print(text)
    print(f"[ok] {len(text)} chars -> {out} (read-back verified)")


if __name__ == "__main__":
    main()
