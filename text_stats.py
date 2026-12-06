import string
import sys
from collections import Counter
from pathlib import Path

_TABLE = str.maketrans("", "", string.punctuation)


def normalize(msg: str) -> list[str]:
    if not isinstance(msg, str):
        raise TypeError(f"msg must be a string, got {type(msg).__name__}")
    return msg.lower().translate(_TABLE).split()