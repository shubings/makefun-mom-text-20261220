"""First text from a mom who just learned to text (at most 120 chars).

Construction: three authentic beginner tells stack up -- all caps, a
formal announcement that she is texting, and an instruction not to
reply-all that she immediately violates herself. The specific,
slightly-too-personal detail about Kevin's rash, broadcast to the whole
family group chat and then retroactively declared private, is the turn.
"""

import os

ENTRY = (
    "HELLO FAMILY THIS IS MOM TEXTING. DO NOT REPLY ALL. "
    "KEVIN, YOUR RASH LOOKS BETTER. THAT WAS FOR KEVIN ONLY."
)

LIMIT = 120  # contest cap; asserted before writing so edits stay safe


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    path = output_path()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
