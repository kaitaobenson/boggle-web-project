from ..board import Board

board1 = Board([
    ["C", "A", "T", "X", "X"],
    ["X", "X", "X", "X", "X"],
    ["X", "X", "X", "X", "X"],
    ["X", "X", "X", "X", "X"],
    ["X", "X", "X", "X", "X"]
], [], 0)

# EXpected: [(0, 0), (1, 0), (2, 0)]
print(board1.find_word_path("CAT"))

board2 = Board([
    ["X", "X", "X", "R", "O"],
    ["X", "X", "D", "X", "X"],
    ["X", "A", "X", "X", "X"],
    ["X", "X", "QU", "X", "X"],
    ["X", "X", "X", "X", "X"]
], [], 0)

# Expected: [(2, 3), (1, 2), (2, 1), (3, 0), (4, 0)]
print(board2.find_word_path("QUADRO"))