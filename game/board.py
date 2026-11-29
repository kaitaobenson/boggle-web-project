import json
import random
from pathlib import Path
from copy import deepcopy
from .dictionary import Dictionary

FREQUENCY_FILE = Path(__file__).parent / "letter_frequencies.json"
with open(FREQUENCY_FILE, "r") as file:
    LETTER_FREQUENCIES = json.load(file)

class Board:
    BOARD_SIZE: int = 5

    SWAP_POOL_SIZE: int = 5
    SWAP_AMOUNT: int = 3

    MINIMUM_WORD_LENGTH: int = 4

    def __init__(self, board_data: list[list[str]], swap_pool: list[str], swaps_used: int = 0):
        if len(board_data) != Board.BOARD_SIZE:
            raise ValueError("Invalid board height")

        for row in board_data:
            if len(row) != Board.BOARD_SIZE:
                raise ValueError("Invalid board width")

        if len(swap_pool) > Board.SWAP_POOL_SIZE:
            raise ValueError("Invalid swap pool size")

        self.board_data = board_data
        self.swap_pool = swap_pool
        self.swaps_used = swaps_used

    # --- Generating board ---

    @staticmethod
    def generate_random_board() -> Board:
        board_data: list[list[str]] = []

        for i in range(Board.BOARD_SIZE):
            board_data.append([])
            for j in range(Board.BOARD_SIZE):
                board_data[i].append(Board.get_random_letter())

        swap_pool: list[str] = []
        for i in range(Board.SWAP_POOL_SIZE):
            swap_pool.append(Board.get_random_letter())

        return Board(board_data, swap_pool)

    @classmethod
    def from_game_session(cls, game_session) -> Board:
        return cls(
            deepcopy(game_session.current_board_data),
            deepcopy(game_session.current_swap_pool_data),
            game_session.swaps_used
        )

    @staticmethod
    def get_random_letter() -> str:
        return random.choices(
            population=list(LETTER_FREQUENCIES.keys()),
            weights=list(LETTER_FREQUENCIES.values()),
            k=1 
        ) [0]

    # --- Helpers ---
    def is_within_board(self, x: int, y: int) -> bool:
        return (x >= 0 and x < Board.BOARD_SIZE) and (y >= 0 and y < Board.BOARD_SIZE)

    def get_adjacent_positions(self, x: int, y: int) -> list[tuple[int, int]]:
        if not self.is_within_board(x, y):
            raise ValueError("Board position out of bounds")

        relative_coords = [
            (-1, -1), (-1, 0), (-1, 1), 
            (0, -1), (0, 1), 
            (1, -1), (1, 0), (1, 1)
        ]
       
        valid_adjacent_positions: list = []
        for coord in relative_coords:
            new_coord = (coord[0] + x, coord[1] + y)

            if self.is_within_board(new_coord[0], new_coord[1]):
                valid_adjacent_positions.append(new_coord)
        
        return valid_adjacent_positions

    def get_tile_at(self, x: int, y: int) -> str:
        return self.board_data[y][x]

    def get_all_positions(self) -> list[tuple[int, int]]:
        positions = []
        for y in range(len(self.board_data)):
            for x in range(len(self.board_data[y])):
                positions.append((x, y))
        return positions

    # --- Actions ---
    def make_swap(self, x: int, y: int, pool_index: int) -> bool:
        if not self.is_within_board(x, y):
            return False

        if not (0 <= pool_index < len(self.swap_pool)):
            return False

        if self.swaps_used >= Board.SWAP_AMOUNT:
            return False

        new_letter = self.swap_pool.pop(pool_index)

        self.board_data[y][x] = new_letter
        self.swaps_used += 1
        return True

    def is_word_valid(self, word: str) -> bool:
        if len(word) < self.MINIMUM_WORD_LENGTH:
            return False
        
        return Dictionary.is_valid(word)

    def find_word_path(self, word: str) -> list[tuple[int, int]] | None:
        for y in range(len(self.board_data)):
            for x in range(len(self.board_data[y])):
                letter: str = self.board_data[y][x]

                if word.startswith(letter):
                    new_word_left: str = word.removeprefix(letter)
                    new_path: list = [(x, y)]

                    if new_word_left == "":
                        return new_path 

                    result = self.dfs_word_path(new_word_left, (x, y), new_path)

                    if result is not None:
                        return result

        return None

    def dfs_word_path(self, word_left: str, current_pos: tuple, path: list[tuple]):
        adj_positions: list = self.get_adjacent_positions(current_pos[0], current_pos[1])

        for adj_pos in adj_positions:
            if adj_pos in path:
                continue

            letter: str = self.get_tile_at(adj_pos[0], adj_pos[1])

            if word_left.startswith(letter):
                new_word_left: str = word_left.removeprefix(letter)
                new_path: list = path + [adj_pos]

                if new_word_left == "":
                    return new_path 
                
                result = self.dfs_word_path(new_word_left, adj_pos, new_path)
                if result is not None:
                    return result

        return None

    