from pathlib import Path

WORDS_FILE = Path(__file__) / "../../word_list.txt"

words: set[str] = {}

FREQUENCIES_FILE = Path(__file__) / "../../word_freq.txt"

frequencies: dict[str, int] = {}

with open(WORDS_FILE, "r") as file:
    for line in file:
        word: str = line.strip().lower()
        words.add(word)

with open(FREQUENCIES_FILE, "r") as file:
    for line in file:
        parts: list[str] = line.strip().split()
        frequencies[parts[0]] = parts[1]