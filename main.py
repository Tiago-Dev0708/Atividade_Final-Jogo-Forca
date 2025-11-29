from fastapi import FastAPI, HTTPException, Path
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict
import store
from models import (
    PlayerCreate, PlayerResponse, 
    GameStartRequest, GameResponse, GameStatus, GameStatusResponse,
    GuessRequest, GuessResponse,
    ScoreboardEntry
)
from game import HangmanGame

app = FastAPI(
    title="Jogo da Forca API",
    description="API para o jogo da Forca (Hangman) - Atividade Final de Desenvolvimento Rápido",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Root ---
@app.get("/")
def read_root():
    return {"message": "Bem-vindo à API do Jogo da Forca! Consulte /docs para documentação."}

@app.post("/players", response_model=PlayerResponse, status_code=201)
def create_player(player_data: PlayerCreate):
    new_id = store.get_next_player_id()
    store.players[new_id] = {
        "id": new_id,
        "name": player_data.name,
        "wins": 0,
        "losses": 0,
        "total_games": 0
    }
    return PlayerResponse(player_id=new_id, name=player_data.name)

@app.post("/hangman/start", response_model=GameResponse, status_code=201)
def start_game(request: GameStartRequest):
    player_id = request.player_id
    
    if player_id not in store.players:
        raise HTTPException(status_code=404, detail="Player not found")
    
    new_game_id = store.get_next_game_id()
    game = HangmanGame(game_id=new_game_id, player_id=player_id)
    
    store.games[new_game_id] = game
    
    return GameResponse(
        game_id=game.game_id,
        masked_word=game.masked_word,
        attempts_left=game.attempts_left,
        status=game.status
    )

@app.post("/hangman/guess", response_model=GuessResponse)
def guess_letter(request: GuessRequest):
    game_id = request.game_id
    
    if game_id not in store.games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    game: HangmanGame = store.games[game_id]
    
    if game.status != GameStatus.IN_PROGRESS:
         raise HTTPException(status_code=400, detail=f"Game ended. Status: {game.status}")

    if not request.letter and not request.word:
        raise HTTPException(status_code=400, detail="Either 'letter' or 'word' must be provided.")

    result = game.guess(letter=request.letter, word_guess=request.word)
    
    if game.status == GameStatus.WIN:
        store.players[game.player_id]["wins"] += 1
        store.players[game.player_id]["total_games"] += 1
    elif game.status == GameStatus.LOSE:
        store.players[game.player_id]["losses"] += 1
        store.players[game.player_id]["total_games"] += 1
        
    return GuessResponse(
        game_id=game.game_id,
        masked_word=game.masked_word,
        attempts_left=game.attempts_left,
        hit=result["hit"],
        status=game.status,
        message=result["message"]
    )

@app.get("/hangman/status/{game_id}", response_model=GameStatusResponse)
def get_game_status(game_id: int = Path(..., title="The ID of the game")):
    if game_id not in store.games:
        raise HTTPException(status_code=404, detail="Game not found")
    
    game: HangmanGame = store.games[game_id]
    
    return GameStatusResponse(
        game_id=game.game_id,
        masked_word=game.masked_word,
        attempts_left=game.attempts_left,
        status=game.status,
        guessed_letters=list(game.guessed_letters)
    )

@app.get("/hangman/scoreboard", response_model=List[ScoreboardEntry])
def get_scoreboard():
    scoreboard = []
    for pid, p_data in store.players.items():
        scoreboard.append(ScoreboardEntry(
            player_name=p_data["name"],
            wins=p_data["wins"],
            losses=p_data["losses"],
            total_games=p_data["total_games"]
        ))
    
    scoreboard.sort(key=lambda x: x.wins, reverse=True)
    return scoreboard

