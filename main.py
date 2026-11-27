"""The Moon Finally Answers Back - make.fun entry.

Writes one line, in the voice of the Moon replying at last, to /output/entry.txt.
The line must be 1-240 characters, UTF-8, not only whitespace.
Tonight the Moon grants exactly one wish: let me sleep.
"""
import os

# The Moon's one line, after a thousand years of wishes, howls and 2 a.m. promises.
LINE = "I have heard a thousand years of wishes, howls, and 2 a.m. promises. Tonight, I am granting exactly one: let me sleep."

def write_entry():
    if not 1 <= len(LINE) <= 240 or not LINE.strip():
        raise ValueError("entry must be 1-240 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    write_entry()
