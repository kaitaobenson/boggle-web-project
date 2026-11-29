from pathlib import Path

WORDS_FILE = Path(__file__).parent / "letter_frequencies.json"

class Dictionary:
    words: set[str] = set()

    @classmethod
    def load(cls):
        with open(WORDS_FILE, "r") as file:
            cls.words = {word.strip().lower() for word in file}

    @classmethod
    def is_valid(cls, word: str) -> bool:
        return word.strip().lower() in cls.words