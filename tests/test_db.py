from app.db import Db


def test_is_connection():
    _ = Db()


def test_find_all_pokemons():
    db = Db()
    pokemons = db.get_all_pokemons()
    assert pokemons[0].Name == 'ユキノオー'
    assert pokemons[0].H == 90
    assert pokemons[0].Weight == 135.5
    assert pokemons[0].Type_1 == 'くさ'
    assert pokemons[0].Type_2 == 'こおり'


def test_find_pokemon_by_name():
    db = Db()
    pokemon = db.get_pokemon_by_name('バンギラス')
    assert pokemon.Name == 'バンギラス'
    assert pokemon.H == 100
    assert pokemon.Weight == 202
    assert pokemon.Type_1 == 'いわ'
    assert pokemon.Type_2 == 'あく'


def test_get_move_by_pokemon():
    db = Db()
    pokemon = db.get_pokemon_by_name('バンギラス')
    r = db.get_moves_by_pokemon(pokemon)
    assert r[0].Name == 'つばめがえし'


def test_get_moves_ranking_by_pokemon():
    db = Db()
    pokemon = db.get_pokemon_by_name('ガブリアス')
    moves = db.get_moves_ranking_by_pokemon(pokemon)
    assert moves[0].Name == 'じしん'
    assert moves[1].Name == 'ステルスロック'
    assert moves[2].Name == 'げきりん'
    assert moves[3].Name == 'がんせきふうじ'
