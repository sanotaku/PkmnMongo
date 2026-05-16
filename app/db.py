from pymongo import MongoClient

from app import settings
from app.models import Pokemon, Move


class Db:
    def __init__(self):
        self.client = MongoClient(host=settings.MONGODB_HOST,
                             port=settings.MONGODB_PORT,
                             username=settings.MONGODB_USER,
                             password=settings.MONGODB_PASSWORD)
        self.database = self.client.get_database(settings.MONGODB_DBNAME)

    def get_all_pokemons(self) -> list[Pokemon]:
        collection = self.database.get_collection('pokemons')
        pokemon_dicts = collection.find()
        pokemons = []
        for pokemon_dict in pokemon_dicts:
            pokemons.append(Pokemon.from_mongodb(pokemon_dict))
        return pokemons

    def get_pokemon_by_name(self, name: str) -> Pokemon:
        collection = self.database.get_collection('pokemons')
        pokemon_dict = collection.find_one({'nameJa': name})
        return Pokemon.from_mongodb(pokemon_dict)

    def get_moves_by_pokemon(self, pokemon: Pokemon) -> list[Move]:
        collection = self.database.get_collection('learnsets')
        learnset_dict = collection.find_one({'id': pokemon.ID})
        learnset: list = learnset_dict['learnset']

        collection = self.database.get_collection('moves')
        moves = []

        for move_name in learnset:
            move_dict = collection.find_one({'id': move_name})
            move = Move.from_mongodb(move_dict)
            moves.append(move)
        
        return moves

    def get_move_by_move_name(self, move_name: str) -> Move:
        collection = self.database.get_collection('moves')
        move_dict = collection.find_one({'nameJa': move_name})
        move = Move.from_mongodb(move_dict)

        return move

    def get_moves_ranking_by_pokemon(self, pokemon: Pokemon) -> list[Move]:
        collection = self.database.get_collection('ranking')
        ranking = collection.find_one({'name': pokemon.Name})
        move_rankings: list = ranking['move_ranking']

        collection = self.database.get_collection('moves')
        moves = []

        for move_ranking in move_rankings:
            move_name = move_ranking['move_name']
            # move_rate = move_ranking['move_rate']

            move_dict = collection.find_one({'nameJa': move_name})
            move = Move.from_mongodb(move_dict)
            moves.append(move)
        
        return moves

