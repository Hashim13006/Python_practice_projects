import string
import sys
from collections import Counter
from pathlib import Path

_TABLE = str.maketrans("", "", string.punctuation)


def normalize(msg: str) -> list[str]:
    if not isinstance(msg, str):
        raise TypeError(f"msg must be a string, got {type(msg).__name__}")
    return msg.lower().translate(_TABLE).split()

def count(normalized_msg: list[str]) -> dict[str, int]:
    if not isinstance(normalized_msg, list):
        raise TypeError("Expected a list of strings")
    return dict(Counter(normalized_msg))

def top_words(counts: dict[str, int], n: int = 5) -> list[tuple[str, int]]:
    if n <= 0:
        raise ValueError("n must be positive")
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ranked[:n]

def avg_word_length(words: list[str]) -> float:
    if not words:
        return 0.0
    return sum(len(word) for word in words) / len(words)

def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("Usage: python text_stats.py <file.txt>")
        return 1

    path = Path(args[0])
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"File not found: {path}")
        return 1

    words = normalize(text)
    counts = count(words)

    answer = input("How many top words to show? (press Enter for 5): ").strip()
    n = None
    if answer:
        try:
            n = int(answer)
        except ValueError:
            print("Not a whole number, using the default of 5.")
        else:
            if n <= 0:
                print("The number must be positive, using the default of 5.")
                n = None

    top = top_words(counts) if n is None else top_words(counts, n)

    print(f"Total words: {len(words)}")
    print(f"Unique words: {len(set(words))}")
    print(f"Average word length: {avg_word_length(words):.2f}")
    print("Top words:")
    for word, number in top:
        print(f"  {word}: {number}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


