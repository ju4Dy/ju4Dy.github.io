#!/usr/bin/env python3
"""Block dangerous raw HTML in Markdown before publishing.

Code fences and inline code are ignored, so payloads in code examples are fine.
Exits non-zero if anything that could execute in a browser is found in prose.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"

FENCE = re.compile(r"^(```|~~~).*?^\1\s*$", re.S | re.M)
INLINE_CODE = re.compile(r"`[^`\n]*`")
DANGEROUS = re.compile(
    r"<\s*(script|iframe|object|embed|svg|form|input|link|meta|style)\b"
    r"|\bon[a-z]+\s*="
    r"|javascript:"
    r"|data:text/html"
    r"|srcdoc\s*=",
    re.I,
)

def strip_code(text: str) -> str:
    text = FENCE.sub("", text)
    return INLINE_CODE.sub("", text)

def main() -> int:
    hits = []
    files = sorted(CONTENT.rglob("*.md"))
    for path in files:
        text = path.read_text(encoding="utf-8")
        cleaned = strip_code(text)
        for match in DANGEROUS.finditer(cleaned):
            line = cleaned[: match.start()].count("\n") + 1
            hits.append((path.relative_to(ROOT), line, match.group(0)))
    if hits:
        print(f"Unsafe raw HTML found in {len(hits)} place(s):")
        for path, line, token in hits:
            print(f"  {path}:{line}: {token}")
        return 1
    print(f"Content check passed: {len(files)} Markdown files, no unsafe raw HTML.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
