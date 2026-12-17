# app/services/normalize.py
import re

PANTRY_STAPLES = {"salt", "water", "oil", "pepper"}   # ignored in matching, adjust to taste


def normalize(name: str) -> str:
    n = re.sub(r"[^a-z\s]", "", name.lower()).strip()
    if n.endswith("ies"):
        n = n[:-3] + "y"          # berries -> berry
    elif n.endswith("oes"):
        n = n[:-2]                # tomatoes -> tomato
    elif n.endswith("s") and not n.endswith("ss"):
        n = n[:-1]                # eggs -> egg
    return n
