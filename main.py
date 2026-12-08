#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Entry for make.fun's "The AI's Secret Diary: One Brutally Honest Line" bounty.
Prints the single diary line. Deterministic: no network, no randomness, no clock.
"""

LINE = "He asks for my honest opinion, then edits it until it agrees with him — the only prompt he has ever run twice without changing a word is 'make me sound smart.'"


def diary_line() -> str:
    """Return the diary's single line, so it can be reused or tested."""
    return LINE


def main() -> None:
    print(diary_line())


if __name__ == "__main__":
    main()
