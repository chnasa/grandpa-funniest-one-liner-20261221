LINE = (
    "Sweetheart, I did NOT lose your mother's casserole dish. I promoted it. "
    "It now holds 47 screws in my garage and answers to 'toolbox.' Love, Grandpa"
)

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
