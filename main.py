"""One-line confession: the README told the truth, just not the
whole truth about that laptop. Deterministic, no network."""

import os

ENTRY = (
    "I wrote 'works on my machine' because the README had room for "
    "instructions or the truth: my laptop had been awake since March, "
    "held together by one charger, two sticky notes and a timezone "
    "nobody else lives in."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
