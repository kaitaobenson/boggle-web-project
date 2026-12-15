from pathlib import Path
from copy import deepcopy
from typing import Self
import json
import random

FREQUENCY_FILE = Path(__file__).parent / "board_creation_freq.json"
with open(FREQUENCY_FILE, "r") as file:
    LETTER_FREQUENCIES = json.load(file)

class Board:
    ADJACENCY_DIRECTIONS = [
        (-1, 1), (0, 1), (1, 1),
        (-1, 0),         (1, 0),
        (-1,-1), (0,-1), (1,-1)
    ]

    def __init__(self, board_size: int, board: list[list[str]], swap_pool: list[str]):
        if len(board) != board_size:
            raise ValueError("Invalid board height")

        for row in board:
            if len(row) != board_size:
                raise ValueError("Invalid board width")

        self.board_size = board_size
        self.board = board
        self.swap_pool = swap_pool


    # --- Factory methods ---
    @staticmethod
    def get_random_letter() -> str:
        return random.choices(
            population=list(LETTER_FREQUENCIES.keys()),
            weights=list(LETTER_FREQUENCIES.values()),
            k=1 
        ) [0]

    @classmethod
    def generate_random_board(cls, board_size: int, swap_pool_size: int) -> Self:
        if board_size <= 0:
            raise ValueError("Invalid board size")

        board: list[list[str]] = []

        for i in range(board_size):
            board.append([])
            for j in range(board_size):
                board[i].append(Board.get_random_letter())

        swap_pool: list[str] = []
        for i in range(swap_pool_size):
            swap_pool.append(Board.get_random_letter())

        return cls(board_size, board, swap_pool)

    @classmethod
    def from_game_session(cls, game_session) -> Self:
        return cls(
            game_session.daily_game.board_size,
            deepcopy(game_session.current_board),
            deepcopy(game_session.current_swap_pool),
        )


    # --- Helpers ---
    def is_within_board(self, x: int, y: int) -> bool:
        return (x >= 0 and x < self.board_size) and (y >= 0 and y < self.board_size)

    def get_adjacent_positions(self, x: int, y: int) -> list[tuple[int, int]]:
        if not self.is_within_board(x, y):
            raise ValueError("Board position out of bounds")
       
        valid_adjacent_positions: list = []
        for coord in self.ADJACENCY_DIRECTIONS:
            new_coord = (coord[0] + x, coord[1] + y)

            if self.is_within_board(new_coord[0], new_coord[1]):
                valid_adjacent_positions.append(new_coord)
        
        return valid_adjacent_positions

    def get_tile(self, x: int, y: int) -> str:
        return self.board[y][x]

    def set_tile(self, value: str, x: int, y: int) -> None:
        self.board[y][x] = value


    # --- Actions ---
    def make_swap(self, x: int, y: int, pool_index: int) -> bool:
        if not self.is_within_board(x, y):
            return False

        if not (0 <= pool_index < len(self.swap_pool)):
            return False

        new_letter = self.swap_pool.pop(pool_index)

        self.set_tile(new_letter, x, y)
        return True

    def find_word_path(self, word: str) -> list[tuple[int, int]] | None:
        word = word.strip().lower()

        for y in range(len(self.board)):
            for x in range(len(self.board[y])):
                letter: str = self.get_tile(x, y)

                if word.startswith(letter):
                    new_word_left: str = word.removeprefix(letter)
                    new_path: list = [(x, y)]

                    if new_word_left == "":
                        return new_path 

                    result = self._dfs_word_path(new_word_left, (x, y), new_path)

                    if result is not None:
                        return result

        return None

    def _dfs_word_path(self, word_left: str, current_pos: tuple, path: list) -> list | None:
        adj_positions: list = self.get_adjacent_positions(current_pos[0], current_pos[1])

        for adj_pos in adj_positions:
            if adj_pos in path:
                continue

            letter: str = self.get_tile(adj_pos[0], adj_pos[1])

            if word_left.startswith(letter):
                new_word_left: str = word_left.removeprefix(letter)
                new_path: list = path + [adj_pos]

                if new_word_left == "":
                    return new_path 
                
                result = self._dfs_word_path(new_word_left, adj_pos, new_path)
                if result is not None:
                    return result

        return None

    