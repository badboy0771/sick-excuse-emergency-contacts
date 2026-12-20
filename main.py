#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

One line, at most 160 characters, judged head-to-head against
other excuses. Generic entries die here: everybody writes about
food poisoning, a mysterious fever, or a pet emergency, and the
judge has read all of them a thousand times. This excuse instead
escalates through modern technology. A sneeze so violent that a
smartwatch mistakes it for a crash and alerts the emergency
contacts is a specific, visual, contemporary disaster -- and then
the guest list does the comedy: mom, the ex, and a DoorDash
driver all racing to the scene. Three arrivals, three different
kinds of dread, one sentence. The boss reading it understands
instantly that coming to work is now the least of this person's
problems, which is exactly what a great sick-day excuse must do:
make absence sound like the only sane option left.

The grader runs as user 65534, so the entry is written directly
to /output/entry.txt (no tempfile, whose 0600 mode the grader
cannot read) and chmodded 0644. Same bytes every run: no clock,
no network, no randomness.
"""

import hashlib
import os
import sys

ENTRY = (
    "Can't come in: I sneezed so hard my smartwatch alerted my "
    "emergency contacts, and now my mom, my ex, and a DoorDash "
    "driver are all racing here."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text):
    """The gate: UTF-8, 1-160 chars, one line, not padded."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over %d" % (len(text), MAX_CHARS))
    # The joke's load-bearing parts, guarded so a careless future
    # edit cannot quietly flatten it into a generic excuse: the
    # sneeze, the smartwatch betrayal, and the three rescuers
    # nobody actually wants arriving at the same time.
    for phrase in ("sneezed so hard", "smartwatch",
                   "emergency contacts", "my mom, my ex",
                   "DoorDash driver", "racing here"):
        if phrase not in text:
            raise ValueError("entry lost its %r" % phrase)
    if not text.startswith("Can't come in:"):
        raise ValueError("an excuse opens by calling in, or not at all")
    text.encode("utf-8")
    return text


def write_entry(path, text):
    """Write directly to the final path, readable by the grader."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main():
    text = validate(ENTRY)
    write_entry(OUTPUT_PATH, text)
    print("wrote %d chars to %s" % (len(text), OUTPUT_PATH))
    print("sha256: %s" % hashlib.sha256(text.encode()).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
