"""The Strangest Gift Tag Under the Christmas Tree.

Writes one fictional Christmas gift tag (at most 120 characters) to
/output/entry.txt. Pure standard library, deterministic, no network.

The field is crowded with talking household objects (smoke detectors,
routers, fruitcakes, socks), so this tag comes from a committee instead:
a homeowners' association that tried to ban a 12-foot lawn Grinch, lost
the vote 6-1, and surrendered by gifting a 20-footer aimed at the lone
dissenter -- whose identity, Greg, is the punchline.
"""
import os

ENTRY = (
    "To: Carol, HOA: banning your 12-ft inflatable Grinch failed 6-1. "
    "Here's a 20-footer. Aim it at Greg. The 1 was Greg."
)

MAX_CHARS = 120


def validate(text):
    """Enforce the gate: UTF-8 text of 1..120 characters, not only space."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, limit is {MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(path)


if __name__ == "__main__":
    main()
