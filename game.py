import random
from models import GameStatus

WORDS = [
    "ABACAXI", "BANANA", "CARRO", "DADO", "ELEFANTE", "FUTEBOL", 
    "GIRAFA", "HOTEL", "IGREJA", "JANELA", "KIWI", "LIMAO", 
    "MACACO", "NAVIO", "OVO", "PATO", "QUEIJO", "RATO", 
    "SAPO", "TATU", "UVA", "VACA", "WAFFLE", "XADREZ", 
    "YOGA", "ZEBRA", "COMPUTADOR", "PYTHON", "DESENVOLVIMENTO", "API"
]

class HangmanGame:
    def __init__(self, game_id: int, player_id: int, word: str = None):
        self.game_id = game_id
        self.player_id = player_id
        self.word = word.upper() if word else random.choice(WORDS).upper()
        self.guessed_letters = set()
        self.max_attempts = 6
        self.wrong_attempts = 0
        self.status = GameStatus.IN_PROGRESS

    @property
    def masked_word(self) -> str:
        return " ".join([char if char in self.guessed_letters else "_" for char in self.word])

    @property
    def attempts_left(self) -> int:
        return self.max_attempts - self.wrong_attempts

    def guess(self, letter: str = None, word_guess: str = None):
        if self.status != GameStatus.IN_PROGRESS:
            return {
                "hit": False,
                "message": "Game is already finished."
            }

        if word_guess:
            word_guess = word_guess.upper()
            if word_guess == self.word:
                self.status = GameStatus.WIN
                self.guessed_letters = set(self.word)
                return {
                    "hit": True,
                    "message": "Congratulations! You guessed the word!"
                }
            else:
                self.wrong_attempts += 1
                if self.wrong_attempts >= self.max_attempts:
                    self.status = GameStatus.LOSE
                return {
                    "hit": False,
                    "message": f"Wrong guess! '{word_guess}' is not the word."
                }

        if not letter:
             return {
                "hit": False,
                "message": "No letter or word provided."
            }

        letter = letter.upper()
        
        if not letter.isalpha() or len(letter) != 1:
             return {
                "hit": False,
                "message": "Invalid input. Please provide a single letter."
            }

        if letter in self.guessed_letters:
            return {
                "hit": False,
                "message": f"Letter '{letter}' already guessed."
            }

        self.guessed_letters.add(letter)

        if letter in self.word:
            if all(char in self.guessed_letters for char in self.word):
                self.status = GameStatus.WIN
            return {
                "hit": True,
                "message": f"Hit! '{letter}' is in the word."
            }
        else:
            self.wrong_attempts += 1
            if self.wrong_attempts >= self.max_attempts:
                self.status = GameStatus.LOSE
            return {
                "hit": False,
                "message": f"Miss! '{letter}' is not in the word."
            }

    def to_dict(self):
        return {
            "game_id": self.game_id,
            "player_id": self.player_id,
            "word": self.word,
            "masked_word": self.masked_word,
            "attempts_left": self.attempts_left,
            "status": self.status,
            "guessed_letters": list(self.guessed_letters)
        }

