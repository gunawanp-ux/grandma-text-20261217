"""The funniest one-line text a grandma would send (120 chars max)."""

import os

# Grandma logic: she searched for herself online, found nothing,
# concluded she legally does not exist -- and immediately monetizes
# the loophole. Cash only, sweetie.
ENTRY = (
    "Hi sweetie, I Googled myself, found nothing, so legally I don't "
    "exist. No more cards — cash only. Love, Grandma x"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, limit is 120"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
