from fastapi import APIRouter
from fastapi.requests import Request
from fastapi.responses import JSONResponse

from app.templates import templates
from app.db import Db
from app.battle import Battle
from app.models import Pokemon
from app.models import TrainPokemon


router = APIRouter()


@router.get('/')
def index(req: Request):
    ctx = {'title': 'Home Page'}
    return templates.TemplateResponse(req, 'pages/index.html', context=ctx)


@router.get('/api/pokemon')
def api_pokemon(req: Request, enemy_pokemon_name: str):
    db = Db()
    enemy_pokemon = db.get_pokemon_by_name(enemy_pokemon_name)
    moves = db.get_moves_ranking_by_pokemon(enemy_pokemon)

    pokemon = db.get_pokemon_by_name('バンギラス')
    my_pokemon = TrainPokemon(pokemon, 2, 32, 0, 0, 0, 32)


    battle = Battle()
    damages = []

    for move in moves:
        damages.append(battle.calc_receive_damage(my_pokemon, enemy_pokemon, move))

    ctx = {'pokemon_name': enemy_pokemon.Name, 'move_names': [[move.Name, damage] for move, damage in zip(moves, damages)]}

    return templates.TemplateResponse(req, 'api/profile_card.html', context=ctx)
