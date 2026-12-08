from pathlib import Path
from dataclasses import dataclass
import json

WORD_DATA_FILE = Path(__file__).parent / "word_data.json"

# --- Scoring settings ---
MIN_WORD_LENGTH: int = 4
RARITY_BONUSES: dict = {
    "Common" : 0,
    "Uncommon" : 1,
    "Rare" : 2,
    "Ultra Rare" : 3,
}

@dataclass
class DictionaryQueryResult:
    word: str
    valid: bool
    rarity: str
    score: int


class Dictionary:
    words: dict[str, str] = {}

    @classmethod
    def load(cls):
        with open(WORD_DATA_FILE, "r") as file:
            cls.words = json.load(file)

    @classmethod
    def query_word(cls, word: str) -> bool:
        word = word.strip().lower()

        if len(word) < MIN_WORD_LENGTH:
            return DictionaryQueryResult(word, False, "", 0)

        rarity: str = cls.words.get(word)

        if rarity is None:
            # Word does not exist
            return DictionaryQueryResult(word, False, "", 0)

        score: int = (
            (len(word) - MIN_WORD_LENGTH + 1) + 
            (RARITY_BONUSES[rarity])
        )

        return DictionaryQueryResult(
            word, True, rarity, score
        )
