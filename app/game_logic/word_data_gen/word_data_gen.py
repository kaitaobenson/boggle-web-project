from pathlib import Path
from math import log10
from json import dumps

# Word and frequency lists are from https://github.com/BartMassey/wordlists/tree/main

WORDS_FILE = Path(__file__) / "../word_list.txt"
FREQUENCIES_FILE = Path(__file__) / "../word_freq.txt"
OUTPUT_FILE = Path(__file__) / "../../word_data.json"

words: set[str] = set()

# Not all words in WORDS_FILE have frequencies collected in FREQUENCIES_FILE
# In that case, they should default to the highest rarity
frequencies: dict[str, int] = {}

RARITY_BOUNDS: dict[float, str] = {
    "Ultra Rare" : 5,
    "Rare" : 20,
    "Uncommon" : 70,
    "Common": 100
}

# --- Read data from files ---
with open(WORDS_FILE, "r") as file:
    for line in file:
        word: str = line.strip().lower()
        words.add(word)

with open(FREQUENCIES_FILE, "r") as file:
    for line in file:
        parts: list[str] = line.strip().split()
        frequencies[parts[0]] = int(parts[1])

# --- Normalize score with a log_10 scale ---
log_scores: dict[str, float] = {
    word : log10(frequencies.get(word, 0) + 1) # 0 default freq if not found
    for word in words
}

max_log: float = max(log_scores.values())
min_log: float = min(log_scores.values())
log_range: float = max_log - min_log

# Normalized from 0 = rarest, 100 = most common
normalized_log_scores: dict[str, float] = {
    word : ((score - min_log) / log_range) * 100
    for word, score in log_scores.items()
}

# --- Assign rarities and create data file ---
data: dict = {}
for word in words:
    this_log_score: float = normalized_log_scores[word]
    this_rarity: str = ""

    for rarity, score in RARITY_BOUNDS.items():
        if this_log_score <= score:
            this_rarity = rarity
            break
    
    data[word] = this_rarity

json_string: str = dumps(data, indent=2)

with open(OUTPUT_FILE, "w") as file:
    file.write(json_string)

