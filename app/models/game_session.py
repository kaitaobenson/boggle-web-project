from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, JSON, UniqueConstraint
from sqlalchemy.orm import relationship, Mapped
from datetime import datetime, timezone
from enum import StrEnum
from copy import deepcopy
from dataclasses import dataclass

from app.game_logic import Board, DictionaryQueryResult, Dictionary

from .base import Base
from .word_submission import WordSubmission
from .daily_game import DailyGame
from .exceptions import GameError, InvalidGamePhaseError

class GamePhase(StrEnum):
    SWAP = "swap_phase"
    WORDS = "word_phase"
    FINISHED = "finished"

@dataclass
class WordSubmissionResult:
    word: str
    valid: bool
    message: str
    score: int = 0
    rarity: str = ""

class GameSession(Base):

    __tablename__ = "game_sessions"

    __table_args__ = (
        UniqueConstraint("user_id", "game_id", name="unique_user_game"),
    )

    id: Mapped[int] = Column(Integer, primary_key=True)

    user_id: Mapped[int] = Column(ForeignKey("users.id"))
    game_id: Mapped[int] = Column(ForeignKey("daily_games.id"))
    created_at: Mapped[datetime] = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    current_board: Mapped[list[list[str]]] = Column(JSON, nullable=False)
    current_swap_pool: Mapped[list[str]] = Column(JSON, nullable=False)

    # "swap_phase" or "words_phase" or "finished"
    phase: Mapped[str] = Column(String, nullable=False, default=GamePhase.SWAP) 

    swaps_used: Mapped[int] = Column(Integer, nullable=False, default=0)
    swap_history: Mapped[list[dict]] = Column(JSON, nullable=False, default=list)

    current_score: Mapped[int] = Column(Integer, nullable=False, default=0)

    word_submissions: Mapped[list[WordSubmission]] = relationship(
        "WordSubmission", 
        back_populates="game_session",
        cascade="all, delete-orphan"
    )

    daily_game: Mapped[DailyGame] = relationship(
        "DailyGame",
        back_populates="game_sessions"
    )

    # --- Helper methods ---

    def update_board(self, board: Board) -> None:
        self.current_board = deepcopy(board.board_data)
        self.current_swap_pool = deepcopy(board.swap_pool) 

    def add_to_swap_history(self, x: int, y: int, swap_index: int) -> None:
        if self.phase != GamePhase.SWAP:
            raise InvalidGamePhaseError()

        # Do this so that sqlalchemy detects the change
        history = self.swap_history.copy()
        history.append({"x" : x, "y" : y, "swap_index" : swap_index})
        self.swap_history = history

    def submit_word(self, word: str) -> WordSubmissionResult:
        if self.phase != GamePhase.WORDS:
            raise InvalidGamePhaseError()

        board: Board = Board.from_game_session(self)

        # Check if the word is on the board
        if board.find_word_path(word) is None:
            return WordSubmissionResult(
                valid=False, message="Word not found on board"
            )

        # Check if word is in dictionary
        dictionary_result: DictionaryQueryResult = Dictionary.query_word(word)

        if not dictionary_result.valid:
            return WordSubmissionResult(
                valid=False, message="Word not in dictionary"
            )

        # Prevent duplicate submissions
        for submission in self.word_submissions:
            if submission.word == word:
                return WordSubmissionResult(
                    valid=False, message="Word already submitted"
                )

        # Create submission and score the word
        self._score_word(word, dictionary_result.rarity, dictionary_result.score)

        return WordSubmissionResult(
            word=word,
            valid=True, 
            message="Word accepted!", 
            score=dictionary_result.score, 
            rarity=dictionary_result.rarity
        )

    def _score_word(self, word: str, rarity: str, score: int):
        submission = WordSubmission(
            word, rarity, score
        )

        self.word_submissions.append(submission)
        self.current_score += score

    # --- Phase change helpers ---

    def start_word_phase(self) -> None:
        if self.phase != GamePhase.SWAP:
            raise InvalidGamePhaseError()

        self.phase = GamePhase.WORDS

    def finish(self) -> None:
        if self.phase != GamePhase.WORDS:
            raise InvalidGamePhaseError()

        self.phase = GamePhase.FINISHED