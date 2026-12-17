"""Cat's out-of-office auto-reply, written while the human is on vacation."""

import os

LINE = "Auto-reply: my human is on vacation, so I'm in charge. Your email has been knocked off the desk, batted under the fridge, and will be answered if it still smells interesting when I wake up."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
