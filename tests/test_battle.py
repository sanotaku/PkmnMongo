from app.battle import Battle
from app import models
from app.db import Db


def test_battle():
    db = Db()
    battle = Battle()

    # =======================================
    # vsルカリオ
    # =======================================
    pokemon = db.get_pokemon_by_name('バンギラス')
    my_pokemon = models.TrainPokemon(pokemon, 2, 32, 0, 0, 0, 32)
    
    enemy_pokemon = db.get_pokemon_by_name('ルカリオ')
    move = db.get_move_by_move_name('インファイト')

    assert battle.calc_receive_damage(my_pokemon, enemy_pokemon, move) == 100


    # =======================================
    # vsリザードン
    # =======================================
    pokemon = db.get_pokemon_by_name('バンギラス')
    my_pokemon = models.TrainPokemon(pokemon, 2, 32, 0, 0, 0, 32)
    
    enemy_pokemon = db.get_pokemon_by_name('リザードン')
    move = db.get_move_by_move_name('フレアドライブ')

    assert battle.calc_receive_damage(my_pokemon, enemy_pokemon, move) == 23.7
