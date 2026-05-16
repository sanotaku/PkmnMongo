from pydantic import BaseModel


def conv_jname_type(eng_name) -> str:
    TYPES = [
        {"name": "Bug", "nameJa": "むし"},
        {"name": "Dark", "nameJa": "あく"},
        {"name": "Dragon", "nameJa": "ドラゴン"},
        {"name": "Electric", "nameJa": "でんき"},
        {"name": "Fairy", "nameJa": "フェアリー"},
        {"name": "Fighting", "nameJa": "かくとう"},
        {"name": "Fire", "nameJa": "ほのお"},
        {"name": "Flying", "nameJa": "ひこう"},
        {"name": "Ghost", "nameJa": "ゴースト"},
        {"name": "Grass", "nameJa": "くさ"},
        {"name": "Ground", "nameJa": "じめん"},
        {"name": "Ice", "nameJa": "こおり"},
        {"name": "Normal", "nameJa": "ノーマル"},
        {"name": "Poison", "nameJa": "どく"},
        {"name": "Psychic", "nameJa": "エスパー"},
        {"name": "Rock", "nameJa": "いわ"},
        {"name": "Steel", "nameJa": "はがね"},
        {"name": "Water", "nameJa": "みず"}
    ]
    for d in TYPES:
        if d['name'] == eng_name:
            return d['nameJa']
    raise ValueError


def conv_jname_category(eng_name) -> str:
    if eng_name == 'Physical': return '物理'
    if eng_name == 'Special': return '特殊'
    if eng_name == 'Status': return '変化'


class Pokemon(BaseModel):
    ID: str
    Name: str
    Type_1: str
    Type_2: str | None
    H: int
    A: int
    B: int
    C: int
    D: int
    S: int
    Ability_1: str
    Ability_2: str | None
    Ability_3: str | None
    Weight: float

    @classmethod
    def from_mongodb(cls, d) -> "Pokemon":
        type_1 = conv_jname_type(d['types'][0])
        type_2 = None
        if len(d['types']) == 2:
            type_2 = conv_jname_type(d['types'][1])

        abllity_1 = d['abilities'][0]
        abllity_2 = None
        abllity_3 = None
        if len(d['abilities']) == 2:
            abllity_2 = d['abilities'][1]
        if len(d['abilities']) == 3:
            abllity_3 = d['abilities'][1]

        return cls(ID=d['id'],
            Name=d['nameJa'],
            Type_1=type_1,
            Type_2=type_2,
            H=int(d['baseStats']['hp']),
            A=int(d['baseStats']['atk']),
            B=int(d['baseStats']['def']),
            C=int(d['baseStats']['spa']),
            D=int(d['baseStats']['spd']),
            S=int(d['baseStats']['spe']),
            Ability_1=abllity_1,
            Ability_2=abllity_2,
            Ability_3=abllity_3,
            Weight=float(d['weightkg'])
        )


class Move(BaseModel):
    ID: str
    Name: str
    Type: str
    Category: str
    Power: int
    Accuracy: int

    @classmethod
    def from_mongodb(cls, d) -> "Move":
        accuracy = d['accuracy']
        if accuracy == 'true':
            accuracy = 100

        return cls(ID=d['id'],
                   Name=d['nameJa'],
                   Type=conv_jname_type(d['type']),
                   Category=conv_jname_category(d['category']),
                   Power=d['basePower'],
                   Accuracy=accuracy)


class TrainPokemon:
    def __init__(self, pokemon: Pokemon, h_point: int, a_point: int, b_point: int, c_point: int, d_point: int, s_point: int):
        self.pokemon = pokemon
        self.h_point = h_point
        self.a_point = a_point
        self.b_point = b_point
        self.c_point = c_point
        self.d_point = d_point
        self.s_point = s_point

    @property
    def real_h(self):
        return self.pokemon.H + self.h_point + 75

    @property
    def real_a(self):
        return (self.pokemon.A + self.a_point + 20) * 1

    @property
    def real_b(self):
        return (self.pokemon.B + self.b_point + 20) * 1

    @property
    def real_c(self):
        return (self.pokemon.C + self.c_point + 20) * 1

    @property
    def real_d(self):
        return (self.pokemon.D + self.d_point + 20) * 1

    @property
    def real_s(self):
        return (self.pokemon.S + self.s_point + 20) * 1
