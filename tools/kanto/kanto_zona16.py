# Kanto (postgame), tanda 16: la TORRE DESAFÍO de ISLA SÉTIMA por dentro.
# En RojoFuego los entrenadores de cada piso salían de datos del e-Reader y había contrarreloj; aquí son
# entrenadores fijos (tres por piso, de nivel 74 a 82) y el DUEÑO espera en la AZOTEA con un premio.
# Textos de la recepción y del DUEÑO: los oficiales en español; los de los entrenadores son nuevos.
from kanto_maps import simple
from kanto_zona13 import _t

OWNER = 'KantoTrainerTower_Roof_EventScript_Owner'
OWNER_S = f'''{OWNER}::
	lock
	faceplayer
	msgbox KantoTrainerTower_Roof_Text_Owner, MSGBOX_DEFAULT
	goto_if_set FLAG_KANTO_TRAINER_TOWER_PRIZE, {OWNER}Done
	msgbox KantoTrainerTower_Roof_Text_ThisIsForYou, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_PATCH
	goto_if_eq VAR_RESULT, FALSE, {OWNER}Full
	setflag FLAG_KANTO_TRAINER_TOWER_PRIZE
{OWNER}Done::
	msgbox KantoTrainerTower_Roof_Text_SeeYou, MSGBOX_DEFAULT
	release
	end

{OWNER}Full::
	msgbox gText_TooBadBagIsFull, MSGBOX_DEFAULT
	release
	end
'''
OWNER_T = {
    'KantoTrainerTower_Roof_Text_Owner': 'Hola.|Soy el dueño de esta TORRE.|La forma en que el cielo se extiende por encima de nosotros...|La manera en que nos acaricia el viento...|¡Es una maravilla!...|Y la forma en que has luchado... es también espectacular...',
    'KantoTrainerTower_Roof_Text_ThisIsForYou': 'Esto es para ti...',
    'KantoTrainerTower_Roof_Text_SeeYou': 'Los ENTRENADORES de la TORRE vuelven a estar en forma cada día.|Espero que no me defraudes.|Nos vemos.',
}

# Por piso: (gráfico, constante, nombre, clase, retrato, ¿mujer?, equipo, intro, derrota, después)
PISOS = {
1: [('COOLTRAINER_M', 'TT_1A', 'ÓSCAR', 'Cooltrainer', 'Cooltrainer M', False, ['Arcanine', 'Starmie', 'Jolteon'],
     '¡Bienvenido a la TORRE DESAFÍO! Yo soy la primera prueba.', '¡Has pasado la primera prueba!', 'Arriba los ENTRENADORES son cada vez más duros.'),
    ('LASS', 'TT_1B', 'NURIA', 'Lass Frlg', 'Lass Frlg', True, ['Clefable', 'Wigglytuff', 'Togekiss'],
     '¡Mis POKéMON son monísimos y fortísimos!', '¡Ay, mis niños!', 'Subir hasta la azotea no es nada fácil, ¿eh?'),
    ('HIKER', 'TT_1C', 'BRUNO', 'Hiker', 'Hiker', False, ['Golem', 'Steelix', 'Rhyperior'],
     '¡Subo las escaleras de la TORRE para entrenar las piernas!', '¡Me fallan las rodillas!', '¡Las escaleras son peores que los combates!')],
2: [('PICNICKER', 'TT_2A', 'ALBA', 'Picnicker', 'Picnicker', True, ['Venusaur', 'Bellossom', 'Ludicolo'],
     '¡Hoy toca combate de altura!', '¡Me he quedado sin aliento!', 'Desde las ventanas se ve todo el ARCHI7.'),
    ('CAMPER', 'TT_2B', 'ROBER', 'Camper', 'Camper', False, ['Ursaring', 'Sandslash', 'Ninetales'],
     'He montado la tienda en el segundo piso. ¡Aquí no me echa nadie!', 'Vale, vale, ya recojo...', 'Mañana subiré un piso más.'),
    ('BLACK_BELT', 'TT_2C', 'KENJI', 'Black Belt', 'Black Belt', False, ['Machamp', 'Hitmontop', 'Lucario', 'Conkeldurr'],
     '¡Huah! ¡Mis puños no conocen el miedo!', '¡Uf! ¡Buen golpe!', 'La fuerza sin técnica no sirve de nada.')],
3: [('HEX_MANIAC', 'TT_3A', 'ESTELA', 'Hex Maniac', 'Hex Maniac', True, ['Gengar', 'Mismagius', 'Chandelure'],
     'Los espíritus me dijeron que vendrías...', 'Los espíritus... se han callado...', 'Hay algo en la azotea que brilla...'),
    ('GENTLEMAN', 'TT_3B', 'ALFONSO', 'Gentleman Frlg', 'Gentleman Frlg', False, ['Persian', 'Arcanine', 'Kangaskhan'],
     'Un caballero siempre acepta un desafío.', 'Mis respetos.', 'Subir a pie es de buena educación. El ascensor está averiado.'),
    ('BEAUTY', 'TT_3C', 'LUCÍA', 'Beauty', 'Beauty', True, ['Milotic', 'Vaporeon', 'Lopunny'],
     'La belleza también sabe pelear.', '¡Me has despeinado!', 'Me arreglaré antes de que suba el siguiente.')],
4: [('NINJA_BOY', 'TT_4A', 'HAYATE', 'Ninja Boy', 'Ninja Boy', False, ['Crobat', 'Weavile', 'Greninja'],
     '¡Te esperaba escondido en la esquina!', '¡Me has descubierto!', 'Un ninja nunca se rinde... pero hoy, sí.'),
    ('LASS', 'TT_4B', 'IRENE', 'Lass Frlg', 'Lass Frlg', True, ['Sylveon', 'Gardevoir', 'Azumarill'],
     '¡Voy a por el récord de la TORRE!', '¡Mi récord!', 'A este paso nunca llegaré al dueño.'),
    ('PSYCHIC_M', 'TT_4C', 'TEO', 'Psychic', 'Psychic M', False, ['Alakazam', 'Espeon', 'Slowking', 'Bronzong'],
     'Veo el futuro... y en él pierdes.', 'El futuro ha cambiado...', 'Mis visiones no siempre aciertan.')],
5: [('EXPERT_F', 'TT_5A', 'AMPARO', 'Expert', 'Expert F', True, ['Blissey', 'Machamp', 'Gyarados'],
     'Llevo cincuenta años combatiendo. ¡A ver qué traes!', '¡Qué juventud!', 'Me recuerdas a mí cuando empecé.'),
    ('COOLTRAINER_F', 'TT_5B', 'VERA', 'Cooltrainer', 'Cooltrainer F', True, ['Dragonite', 'Ninetales', 'Lapras'],
     'La mitad de la TORRE. Aquí se acaba el paseo.', 'Vaya, el paseo sigue...', 'Arriba están los mejores.'),
    ('MANIAC', 'TT_5C', 'CRISTIAN', 'Pokemaniac', 'Pokemaniac', False, ['Rhyperior', 'Kangaskhan', 'Tyranitar', 'Aerodactyl'],
     '¡Colecciono POKéMON prehistóricos y gigantes!', '¡Mis gigantes!', 'Algún día tendré un POKéMON de cada tipo.')],
6: [('BLACK_BELT', 'TT_6A', 'RIKI', 'Black Belt', 'Black Belt', False, ['Hariyama', 'Breloom', 'Gallade', 'Hitmonlee'],
     '¡El sexto piso es mi dojo!', '¡Me inclino ante ti!', 'Seguiré entrenando en el dojo de CIUDAD AZAFRÁN.'),
    ('BEAUTY', 'TT_6B', 'MARINA', 'Beauty', 'Beauty', True, ['Milotic', 'Togekiss', 'Ninetales', 'Primarina'],
     '¿Tienes prisa? Pues tendrás que esperar.', '¡Cuánta prisa!', 'Corre, corre, que el dueño te espera.'),
    ('EXPERT_M', 'TT_6C', 'ANSELMO', 'Expert', 'Expert M', False, ['Machamp', 'Snorlax', 'Heracross', 'Scizor'],
     'Los años me han enseñado a no perder.', 'Pues parece que no aprendí bien...', 'Quedan dos pisos. No te confíes.')],
7: [('COOLTRAINER_M', 'TT_7A', 'GERARDO', 'Cooltrainer', 'Cooltrainer M', False, ['Salamence', 'Metagross', 'Gyarados', 'Magnezone'],
     'Penúltimo piso. Te toca demostrar lo que vales.', 'Lo has demostrado.', 'El último piso es otra historia.'),
    ('HEX_MANIAC', 'TT_7B', 'SELENE', 'Hex Maniac', 'Hex Maniac', True, ['Gengar', 'Dusknoir', 'Spiritomb', 'Aegislash'],
     'Las sombras de la TORRE me susurran tu nombre...', 'Las sombras callan...', 'En la azotea sopla un viento extraño.'),
    ('PSYCHIC_M', 'TT_7C', 'FAUSTINO', 'Psychic', 'Psychic M', False, ['Alakazam', 'Metagross', 'Gardevoir', 'Starmie'],
     'He leído tu mente. Sé todas tus jugadas.', '¿Cómo? ¡No lo vi venir!', 'Tu mente es difícil de leer.')],
8: [('EXPERT_F', 'TT_8A', 'CARMELA', 'Expert', 'Expert F', True, ['Blissey', 'Gyarados', 'Alakazam', 'Dragonite', 'Scizor'],
     'El último piso. Más allá solo está el cielo.', '¡Qué fuerza tienes!', 'Sube. El dueño te espera en la azotea.'),
    ('COOLTRAINER_F', 'TT_8B', 'VALERIA', 'Cooltrainer', 'Cooltrainer F', True, ['Garchomp', 'Gardevoir', 'Volcarona', 'Milotic', 'Togekiss'],
     'Nadie ha pasado de aquí esta semana.', 'Bueno, ahora ya sí.', 'Enhorabuena, has superado la TORRE DESAFÍO.'),
    ('COOLTRAINER_M', 'TT_8C', 'MARCOS', 'Cooltrainer', 'Cooltrainer M', False, ['Tyranitar', 'Metagross', 'Salamence', 'Gyarados', 'Garchomp', 'Lucario'],
     'Soy el último guardián de la TORRE. ¡En guardia!', '¡Increíble! ¡Eres la leyenda de la TORRE!', 'Vuelve cuando quieras. Siempre estaré aquí.')],
}

def _piso(n):
    objs, gfx = {}, {}
    for i, (g, const, *_r, intro, defeat, after) in enumerate(PISOS[n], start=1):
        objs[i] = ('trainer', f'TRAINER_KANTO_{const}', intro, defeat, after)
        gfx[i] = {'gfx': f'OBJ_EVENT_GFX_{g}'}
    return dict(src=f'TrainerTower_{n}F_Frlg', objects=objs, objects_gfx=gfx)

MAPS = {
'KantoTrainerTower_Lobby': dict(
    src='TrainerTower_Lobby_Frlg',
    objects={
        0: ('nurse',),
        1: ('mart', ['ITEM_ULTRA_BALL', 'ITEM_FULL_RESTORE', 'ITEM_MAX_POTION', 'ITEM_MAX_REVIVE', 'ITEM_FULL_HEAL',
                     'ITEM_MAX_ELIXIR', 'ITEM_X_ATTACK', 'ITEM_X_DEFENSE', 'ITEM_X_SPEED', 'ITEM_X_SP_ATK']),
        2: ('npc', '¡Hola!|¡Ésta es la TORRE DESAFÍO, punto de encuentro de ENTRENADORES de todos sitios!|Sube los ocho pisos derrotando a los ENTRENADORES y llega hasta el DUEÑO en la azotea.|¡Ah, piensa que aquí no se ganan puntos de EXP.! El ascensor está averiado: toca ir por las escaleras.'),
        3: ('npc', 'Yo he venido para ver lo fuerte que soy.|¿Cómo serán los ENTRENADORES con los que me tendré que enfrentar?|¡Qué nervios!'),
        4: ('npc', 'Uffffff... Estoy agotado...|¡No por los combates, no! ¡Es por las escaleras!...|¡Son peores que las peleas!'),
    },
    signs={0: 'TORRE DESAFÍO|Ocho pisos de ENTRENADORES. El DUEÑO espera en la azotea.'},
),
**{f'KantoTrainerTower_{n}F': _piso(n) for n in range(1, 9)},
'KantoTrainerTower_Roof': dict(
    src='TrainerTower_Roof_Frlg',
    objects={0: ('script', OWNER)},
    extra_scripts=OWNER_S, texts=OWNER_T, _flags=['FLAG_KANTO_TRAINER_TOWER_PRIZE'],
),
}

TRAINERS = []
for n, piso in PISOS.items():
    for i, (g, const, name, cls, pic, f, mons, *_txt) in enumerate(piso):
        TRAINERS.append(_t(f'TRAINER_KANTO_{const}', name, cls, pic, 73 + n + (i == 2), mons, f=f))

WILD = []
HEAL = []
