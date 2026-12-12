"""Instant noodles' one-line Yelp review of its 2am owner.

Draft thinking: first person from inside the packet, star rating up
front, one exact night detail (third packet, unwashed mug), and a
payoff that lands on the person, not the snack. V1 below is the
plain version; will sharpen time/deadline detail in revision.
"""
import os

ENTRY = "★☆☆☆☆ 2:13am, third packet this week, eaten from the unwashed mug over a thesis due at nine — I'm not his dinner, I'm the only deadline he's met, and he still ate me half-raw."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(len(ENTRY))
