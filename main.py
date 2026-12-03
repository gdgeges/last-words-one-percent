"""Last Words at One Percent.

Writes one line to /output/entry.txt: the last words of a phone
battery at 1%, spoken to its owner before the screen goes black.
The text is fixed, so every run produces the same file.

First draft. The battery complained about the owner's timing:
the rescue settings only get switched on once the dying has
already started. It landed as an observation, but the laugh sat
in a comparison the reader had to finish, and the brief wants
the turn carried inside the line itself.

Revision (kept): the battery stops complaining and acts. It
watched the owner spend the charge at 4% on a search about how
to live in the moment, and its dying at 1% is the battery
granting the wish -- "this is me helping". The joke needs no
setup, the detail is a real dying-phone habit, and the premise
stays off the field's crowded ground of chargers, flashlights
and morning alarms.
"""

import os
from pathlib import Path

LINE = (
    "I watched you Google 'how to live in the moment' at 4%. "
    "This is me helping."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
