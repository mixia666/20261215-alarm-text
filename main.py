"""The 5 A.M. Alarm Clock Text-Off — one smug text from the nightstand.

The joke: the clock negotiates like a hostage-taker, and the ransom is
simply being vertical.
"""
import os

LINE = (
    "It's 5 a.m. and I've taken your snooze button hostage — "
    "it goes free the moment you're vertical."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
