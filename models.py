from pydantic import BaseModel
from typing import List, Optional
from enum import Enum

class GameStatus(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    WIN = "WIN"
    LOSE = "LOSE"

class PlayerCreate(BaseModel):
    name: str

class PlayerResponse(BaseModel):
    player_id: int
    name: str

class GameStartRequest(BaseModel):
    player_id: int

class GameResponse(BaseModel):
    game_id: int
    masked_word: str
    attempts_left: int
    status: GameStatus

class GameStatusResponse(BaseModel):
    game_id: int
    masked_word: str
    attempts_left: int
    status: GameStatus
    guessed_letters: List[str]

class GuessRequest(BaseModel):
    game_id: int
    letter: Optional[str] = None
    word: Optional[str] = None

class GuessResponse(BaseModel):
    game_id: int
    masked_word: str
    attempts_left: int
    hit: bool
    status: GameStatus
    message: str

class ScoreboardEntry(BaseModel):
    player_name: str
    wins: int
    losses: int
    total_games: int

