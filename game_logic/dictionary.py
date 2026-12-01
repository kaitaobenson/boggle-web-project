from pathlib import Path

# Word and frequency lists are from https://github.com/BartMassey/wordlists/tree/main
# Using Enable2k word list 

WORDS_FILE = Path(__file__).parent / "word_list.txt"

class Dictionary:
    words: set[str] = set()

    @classmethod
    def load(cls):
        with open(WORDS_FILE, "r") as file:
            cls.words = {word.strip().lower() for word in file}

    @classmethod
    def is_valid(cls, word: str) -> bool:
        return word.strip().lower() in cls.words