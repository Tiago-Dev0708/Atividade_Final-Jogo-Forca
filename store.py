from typing import Dict, List

players: Dict[int, dict] = {}

games: Dict[int, dict] = {}

player_id_counter = 1
game_id_counter = 1

def get_next_player_id():
    global player_id_counter
    pid = player_id_counter
    player_id_counter += 1
    return pid

def get_next_game_id():
    global game_id_counter
    gid = game_id_counter
    game_id_counter += 1
    return gid

