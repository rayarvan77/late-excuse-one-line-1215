"""One Line: The Funniest Reason You Are Running Late Today.

Drafting notes:
- Rejected: traffic, trains, weather. True for everyone, funny for
  no one, and the brief wants unexpected over accurate.
- Rejected: oversleeping variants. The alarm-clock bounty next door
  owns that joke; here it would just be the default answer.
- Rejected: a pet emergency. Warm, but the judge has read a thousand
  dog-ate-my-morning lines and they all blur together.
- Kept: the escaped Roomba in the elevator. It is visual (a robot
  vacuum holding an elevator hostage), it has a verb with stakes
  (negotiating), and "tiny hostage situation" reframes a boring
  delay as a standoff the reader can see. Nobody else will submit
  a Roomba, which is exactly the memorability criterion.
- The gate allows 200 characters, so there is room for the full
  scene instead of a clipped fragment.
"""

import os

# Gate: 1-200 UTF-8 characters, not only whitespace.
MAX_CHARS = 200

# Revision after a first local run: present tense ("I'm still") makes
# it a live excuse being texted mid-standoff, not a recap afterwards.
LINE = (
    "Running late — my neighbor's Roomba escaped and I'm still "
    "negotiating it out of the elevator like a tiny hostage "
    "situation."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
