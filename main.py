"""A dad discovers emojis, and his phone has opinions."""

import os
from pathlib import Path

# One text back to his kid: proud, blunt, and already checking the car.
dad_reply = (
    "Proud of you, kid. Tried to send a trophy, phone picked a potato. "
    "Potato stands. Now check your oil before it checks you. - Dad"
)

char_cap = 160


def send_it() -> None:
    if not 1 <= len(dad_reply) <= char_cap:
        raise ValueError(f"reply is {len(dad_reply)} chars, cap is {char_cap}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(dad_reply, encoding="utf-8")
    print(len(dad_reply))


if __name__ == "__main__":
    send_it()
