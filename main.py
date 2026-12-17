"""Cat's out-of-office auto-reply, written while the human is on vacation.

The joke is built from three beats: the cat takes charge, the email gets
the classic cat treatment (desk, then under the fridge), and any reply is
conditional on the cat waking up and still caring.
"""

import os

OPENING = "Auto-reply: my human is on vacation, so I'm in charge."
TREATMENT = "Your email has been knocked off the desk, batted under the fridge,"
CONDITION = "and will be answered if it still smells interesting when I wake up."

LINE = f"{OPENING} {TREATMENT} {CONDITION}"

# Gate: /output/entry.txt must be 1 to 200 characters.
assert 1 <= len(LINE) <= 200, len(LINE)


def main() -> None:
    # Deterministic output: the same line on every run, no trailing newline,
    # so the judged text is exactly the 189-character auto-reply above.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
