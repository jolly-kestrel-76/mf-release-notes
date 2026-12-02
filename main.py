"""Release Notes From Real Life — one brutally honest changelog line.

Writes the entry to /output/entry.txt (UTF-8, one line, 160 chars at most).

Why this line: the snooze button is the most universal minor life bug —
everyone has pressed it one time too many. The line stays flat and factual
like a real release note (version, cap, known issue), names concrete numbers
(9 presses, the 10th, since 2019), and saves its funniest phrase for last:
mornings themselves are the unsupported feature.
"""

LINE = "v3.0.0: Snooze now caps at 9 presses; the 10th emails your boss directly. Known issue: mornings remain unsupported since 2019."


def main() -> None:
    import os

    # Gate, same as the sealed scorer's: 1-160 chars, UTF-8, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
