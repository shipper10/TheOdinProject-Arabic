#!/usr/bin/env python3
"""Restore fenced code blocks in a translated file from the English source, byte for byte.

Usage (from the repository root):
    python3 i18n-pipeline/restore_code_blocks.py PATH [PATH...]

PATH is relative to curriculum/en (and curriculum/ar). Handles both ``` and ~~~ fences.
Fails (exit 1, file untouched) if the number of fenced blocks differs between English and Arabic.
Never modifies curriculum/en.
"""
import re
import sys

FENCE = re.compile(r"^[ \t]*(```|~~~)[^\n]*\n.*?^[ \t]*\1[^\n]*$", re.S | re.M)


def restore(rel):
    en = open("curriculum/en/" + rel, encoding="utf-8").read()
    ar_path = "curriculum/ar/" + rel
    ar = open(ar_path, encoding="utf-8").read()
    src = [m.group(0) for m in FENCE.finditer(en)]
    dst = list(FENCE.finditer(ar))
    if len(src) != len(dst):
        print(f"FAIL {rel}: {len(src)} English blocks vs {len(dst)} Arabic blocks")
        return False
    it = iter(src)
    out = FENCE.sub(lambda m: next(it), ar)
    if out != ar:
        open(ar_path, "w", encoding="utf-8").write(out)
        print(f"restored {rel}")
    else:
        print(f"unchanged {rel}")
    return True


if __name__ == "__main__":
    ok = all([restore(p) for p in sys.argv[1:]])
    sys.exit(0 if ok else 1)
