# Kanto (postgame), tanda 10: Torre Pokémon, Casino y Guarida Rocket, y Silph S.A.
# Historia: sin GIOVANNI, los restos del TEAM ROCKET se reorganizan bajo sus administradores
# ATLAS (Guarida Rocket) y ATENEA (Silph S.A.). Textos de entrenadores: los oficiales de RojoFuego en
# español, retocados cuando hablaban de objetos de la historia (SCOPE SILPH, LLAVE DEL ASCENSOR…).
from kanto_maps import party, mon, simple

ROCKET = dict(gender='Male', music='Suspicious')
ROCKET_F = dict(gender='Female', music='Suspicious')
CHAN = dict(gender='Female', music='Intense')


def grunt(const, lv, mons, **k):
    return simple(const, 'SOLDADO', 'Team Rocket Frlg', 'Rocket Grunt M Frlg', lv, mons, **{**ROCKET, **k})


def channeler(const, name, lv, mons):
    return simple(const, name, 'Channeler Frlg', 'Channeler Frlg', lv, mons, **CHAN)


def scientist(const, name, lv, mons):
    return simple(const, name, 'Scientist Frlg', 'Scientist Frlg', lv, mons, music='Suspicious')


# ------------------------------------------------------------------ ascensores
def ascensor(nombre, pisos):
    """Panel de ascensor con menú de plantas. pisos: [(texto, MAPA, x, y)] (x, y: puerta del ascensor)."""
    p = f'{nombre}_EventScript_Panel'
    s = f'''{p}::
	lockall
	message {nombre}_Text_Which
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, {", ".join(f"{nombre}_Text_Floor{i}" for i in range(len(pisos)))}
'''
    for i in range(len(pisos)):
        s += f'\tgoto_if_eq VAR_RESULT, {i}, {p}{i}\n'
    s += '\tcloseMessage\n\treleaseall\n\tend\n\n'.replace('closeMessage', 'closemessage')
    texts = {f'{nombre}_Text_Which': '¿A qué planta quieres ir?'}
    data = ''
    for i, (txt, mapa, x, y) in enumerate(pisos):
        s += f'''{p}{i}::
	setdynamicwarp {mapa}, {x}, {y}
	closemessage
	playse SE_ELEVATOR
	delay 60
	msgbox {nombre}_Text_Arrived{i}, MSGBOX_DEFAULT
	releaseall
	end

'''
        largo = 'la planta baja' if txt == 'PB' else ('el sótano ' + txt[1:] if txt.startswith('S') else 'la planta ' + txt[1:])
        texts[f'{nombre}_Text_Arrived{i}'] = f'Has llegado a {largo}.'
        data += f'{nombre}_Text_Floor{i}:\n\t.string "{txt}$"\n\n'
    return p, s + data, texts


def planta(nombre, mapa, x, y):
    """Al entrar en una planta, el ascensor queda apuntando a ella (si sales sin elegir, vuelves aquí)."""
    ms = f'\tmap_script MAP_SCRIPT_ON_TRANSITION, {nombre}_OnTransition\n'
    sc = f'{nombre}_OnTransition:\n\tsetdynamicwarp {mapa}, {x}, {y}\n\tend\n'
    return dict(map_scripts=ms, extra_scripts=sc)


HIDEOUT_FLOORS = [('S1', 'MAP_KANTO_ROCKET_HIDEOUT_B1F', 24, 25), ('S2', 'MAP_KANTO_ROCKET_HIDEOUT_B2F', 28, 16),
                  ('S4', 'MAP_KANTO_ROCKET_HIDEOUT_B4F', 20, 23)]
SILPH_FLOORS = [('PB', 'MAP_KANTO_SILPH_CO_1F', 22, 3)] + [
    (f'P{i - 1}', f'MAP_KANTO_SILPH_CO_{i}F', x, 3) for i, x in
    [(2, 22), (3, 22), (4, 22), (5, 22), (6, 20), (7, 23), (8, 22), (9, 24), (10, 13), (11, 13)]]
H_PANEL, H_SCRIPTS, H_TEXTS = ascensor('KantoRocketHideout_Elevator', HIDEOUT_FLOORS)
S_PANEL, S_SCRIPTS, S_TEXTS = ascensor('KantoSilphCo_Elevator', SILPH_FLOORS)


def con_planta(spec, nombre, floors, mapa):
    f = [fl for fl in floors if fl[1] == mapa][0]
    extra = planta(nombre, mapa, f[2], f[3])
    spec['map_scripts'] = spec.get('map_scripts', '') + extra['map_scripts']
    spec['extra_scripts'] = spec.get('extra_scripts', '') + extra['extra_scripts']
    return spec


# ------------------------------------------------------------------ jefes y premios
def jefe(mapname, trainer, flag, items, t):
    """Combate de jefe que entrega objetos al ganar (y si la mochila estaba llena, al volver a hablarle)."""
    p = f'{mapname}_EventScript_Boss'
    give = ''.join(f'\tgiveitem {it}\n\tgoto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull\n' for it in items)
    s = f'''{p}::
	trainerbattle_single {trainer}, {mapname}_Text_BossIntro, {mapname}_Text_BossDefeat, {p}Defeated
	goto_if_unset {flag}, {p}Give
	msgbox {mapname}_Text_BossPost, MSGBOX_DEFAULT
	release
	end

{p}Defeated::
	msgbox {mapname}_Text_BossReward, MSGBOX_DEFAULT
	goto {p}Give
	end

{p}Give::
{give}	setflag {flag}
	msgbox {mapname}_Text_BossPost, MSGBOX_DEFAULT
	release
	end
'''
    texts = {f'{mapname}_Text_Boss{k}': v for k, v in t.items()}
    return p, s, texts


ATLAS_P, ATLAS_S, ATLAS_T = jefe('KantoRocketHideout_B4F', 'TRAINER_KANTO_ATLAS', 'FLAG_KANTO_RECEIVED_VENUSAURITE',
    ['ITEM_VENUSAURITE'], dict(
        Intro='ATLAS: Vaya, vaya. El famoso CAMPEÓN de HOENN en nuestra GUARIDA.|GIOVANNI nos abandonó, pero el TEAM ROCKET no ha muerto.|Yo, ATLAS, devolveré a la organización su antigua gloria.|¡Y empezaré quitándote de en medio!',
        Defeat='¡Imposible! ¿Cómo puede un crío…?',
        Reward='ATLAS: Ya veo… Contra alguien como tú, no tenemos nada que hacer.|Llévate esto. Lo robamos del laboratorio de un tal OAK.',
        Post='ATLAS: Hemos perdido la GUARIDA…|Pero ATENEA sigue en SILPH S.A. ¡Ella no será tan blanda!'))

ATENEA_P, ATENEA_S, ATENEA_T = jefe('KantoSilphCo_11F', 'TRAINER_KANTO_ATENEA', 'FLAG_KANTO_DEFEATED_ATENEA_REWARD',
    ['ITEM_ULTRA_BALL'], dict(
        Intro='ATENEA: ¿Tú eres quien ha echado a ATLAS de la GUARIDA?|Con la tecnología de SILPH S.A., el TEAM ROCKET volverá a ser temido.|¡No pienso dejar que lo estropees!',
        Defeat='¡No…! ¡Mis POKéMON…!',
        Reward='ATENEA: Está bien, tú ganas.|El TEAM ROCKET se disuelve… al menos por ahora.|Toma, quédate con esto y déjanos marchar.',
        Post='ATENEA: Ve a hablar con el PRESIDENTE.|Estará deseando darte las gracias…'))

PRESIDENT = 'KantoSilphCo_11F_EventScript_President'
PRESIDENT_S = f'''{PRESIDENT}::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_CHARIZARDITES, {PRESIDENT}Done
	goto_if_not_defeated TRAINER_KANTO_ATENEA, {PRESIDENT}Help
	msgbox KantoSilphCo_11F_Text_PresidentThanks, MSGBOX_DEFAULT
	giveitem ITEM_CHARIZARDITE_X
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	giveitem ITEM_CHARIZARDITE_Y
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_CHARIZARDITES
	msgbox KantoSilphCo_11F_Text_PresidentStones, MSGBOX_DEFAULT
	release
	end

{PRESIDENT}Help::
	msgbox KantoSilphCo_11F_Text_PresidentHelp, MSGBOX_DEFAULT
	release
	end

{PRESIDENT}Done::
	msgbox KantoSilphCo_11F_Text_PresidentDone, MSGBOX_DEFAULT
	release
	end
'''

LAPRAS = 'KantoSilphCo_7F_EventScript_LaprasGuy'
LAPRAS_S = f'''{LAPRAS}::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_LAPRAS, {LAPRAS}Done
	msgbox KantoSilphCo_7F_Text_LaprasGift, MSGBOX_DEFAULT
	givemon SPECIES_LAPRAS, 60
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, {LAPRAS}Full
	playfanfare MUS_OBTAIN_ITEM
	message KantoSilphCo_7F_Text_ReceivedLapras
	waitmessage
	waitfanfare
	setflag FLAG_KANTO_RECEIVED_LAPRAS
	msgbox KantoSilphCo_7F_Text_LaprasInfo, MSGBOX_DEFAULT
	release
	end

{LAPRAS}Full::
	msgbox KantoSilphCo_7F_Text_LaprasFull, MSGBOX_DEFAULT
	release
	end

{LAPRAS}Done::
	msgbox KantoSilphCo_7F_Text_LaprasInfo, MSGBOX_DEFAULT
	release
	end
'''

HEAL = 'KantoSilphCo_9F_EventScript_HealWoman'
HEAL_S = f'''{HEAL}::
	lock
	faceplayer
	msgbox KantoSilphCo_9F_Text_Rest, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox KantoSilphCo_9F_Text_DontGiveUp, MSGBOX_DEFAULT
	release
	end
'''

FUJI = 'KantoPokemonTower_7F_EventScript_MrFuji'
FUJI_S = f'''{FUJI}::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_AUDINITE, {FUJI}Done
	goto_if_not_defeated TRAINER_KANTO_TOWER_GRUNT_1, {FUJI}Rockets
	goto_if_not_defeated TRAINER_KANTO_TOWER_GRUNT_2, {FUJI}Rockets
	goto_if_not_defeated TRAINER_KANTO_TOWER_GRUNT_3, {FUJI}Rockets
	msgbox KantoPokemonTower_7F_Text_FujiThanks, MSGBOX_DEFAULT
	giveitem ITEM_AUDINITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_AUDINITE
	msgbox KantoPokemonTower_7F_Text_FujiAudinite, MSGBOX_DEFAULT
	release
	end

{FUJI}Rockets::
	msgbox KantoPokemonTower_7F_Text_FujiRockets, MSGBOX_DEFAULT
	release
	end

{FUJI}Done::
	msgbox KantoPokemonTower_7F_Text_FujiDone, MSGBOX_DEFAULT
	release
	end
'''

MAROWAK = 'KantoPokemonTower_6F_EventScript_MarowakGhost'
MAROWAK_S = f'''{MAROWAK}::
	goto_if_set FLAG_KANTO_MAROWAK_GHOST, {MAROWAK}End
	lockall
	msgbox KantoPokemonTower_6F_Text_BeGoneIntruders, MSGBOX_DEFAULT
	closemessage
	setwildbattle SPECIES_MAROWAK_ALOLA, 66
	waitse
	playmoncry SPECIES_MAROWAK_ALOLA, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	setvar VAR_TEMP_1, 1
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, {MAROWAK}Ran
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, {MAROWAK}Ran
	setflag FLAG_KANTO_MAROWAK_GHOST
	msgbox KantoPokemonTower_6F_Text_GhostCalm, MSGBOX_DEFAULT
	releaseall
	end

{MAROWAK}Ran::
	msgbox KantoPokemonTower_6F_Text_GhostStill, MSGBOX_DEFAULT
	releaseall
	end

{MAROWAK}End::
	end
'''

T = lambda *a: ('trainer',) + a

MAPS = {
# ------------------------------------------------------------------ TORRE POKéMON
'KantoPokemonTower_1F': dict(
    src='PokemonTower_1F_Frlg',
    objects={
        0: ('npc', 'La TORRE POKéMON fue erigida en memoria de los POKéMON que se han debilitado.|Hace un rato subieron unos tipos de negro… y el SEÑOR FUJI fue tras ellos.'),
        1: ('npc', '¡Soy EXORCISTA!|¡Hay espíritus muy revoltosos en esta TORRE!'),
        2: ('npc', 'Mi GROWLITHE… ¿Por qué has tenido que debilitarte?'),
        3: ('npc', '¿Has venido a rendirles homenaje?|¡Qué maja!'),
        4: ('npc', 'Vine a rendir homenaje a mi CLEFAIRY.|¡Sniff! No puedo dejar de llorar…'),
    },
),
'KantoPokemonTower_2F': dict(
    src='PokemonTower_2F_Frlg',
    objects={1: ('npc', 'Desde que vinieron esos del TEAM ROCKET, los espíritus están muy inquietos.|En lo alto de la TORRE se siente algo extraño.')},
),
'KantoPokemonTower_3F': dict(
    src='PokemonTower_3F_Frlg',
    objects={
        0: T('TRAINER_KANTO_PATRICIA', '¡Fuera, espíritu malvado!', '¡El espíritu se fue!', '¡Mis amigos también estaban fuera de sí!'),
        1: T('TRAINER_KANTO_CARLY', 'Gaaaa… ¡Gaaah!', '¿Mmm? ¿Pero qué hago?', '¡Perdona! ¡Estaba fuera de mí!'),
        2: T('TRAINER_KANTO_HOPE', 'Urrg… aaa… Uuuu… graa…', '¡Uauu! ¡Estoy salvada!', 'Hay un espíritu en el sexto piso que no descansa en paz.'),
        3: ('item', 'ITEM_SPELL_TAG'),
    },
),
'KantoPokemonTower_4F': dict(
    src='PokemonTower_4F_Frlg',
    objects={
        0: T('TRAINER_KANTO_LAUREL', '¡Te vas a enterar! ¡Guaaah!', '¿Qué?', '¡Los espíritus están muy alterados!'),
        1: T('TRAINER_KANTO_JODY', 'Uuuuuu… ¡Vencerme no, tú a mí!', '¿Eh? ¿Quién? ¿Qué?', '¡Que descansen los POKéMON debilitados!'),
        2: T('TRAINER_KANTO_PAULA', '¡Un GHOST! ¡No! ¡Guaaah!', '¿Dónde está GHOST?', 'Debo de haberlo soñado…'),
        3: ('item', 'ITEM_MAX_ELIXIR'),
        4: ('item', 'ITEM_REAPER_CLOTH'),
        5: ('item', 'ITEM_DUSK_BALL'),
    },
),
'KantoPokemonTower_5F': dict(
    src='PokemonTower_5F_Frlg',
    objects={
        0: T('TRAINER_KANTO_RUTH', 'Ven… con… nosotros…', '¡Vaya pesadilla!', '¡Estaba fuera de mí!'),
        1: T('TRAINER_KANTO_TAMMY', 'Dame… tu… esencia…', '¿Uh?', '¡Estaba fuera de mí!'),
        2: T('TRAINER_KANTO_KARINA', '¡Zombis!', '¿Ja?', '¡He recuperado la razón!'),
        3: T('TRAINER_KANTO_JANAE', '¡Oooo!… ¡Uuuu!…', '¡Uuuu!', '¡A pesar de mi entrenamiento me atraparon los espíritus!'),
        4: ('npc', '¡Ven, ven! ¡Sellé este lugar con magia blanca! ¡Aquí puedes descansar!'),
        5: ('item', 'ITEM_NUGGET'),
        6: ('item', 'ITEM_CLEANSE_TAG'),
    },
),
'KantoPokemonTower_6F': dict(
    src='PokemonTower_6F_Frlg',
    objects={
        0: T('TRAINER_KANTO_ANGELICA', 'Da… me… tu… ser…', '¡Grrr!', 'Me siento anémica y débil…'),
        1: T('TRAINER_KANTO_JENNIFER', '¡¡¡Ki… ki… ki… ki… ki!!!', '¡Kiii!', '¿Qué está pasando aquí?'),
        2: T('TRAINER_KANTO_EMILIA', 'Uuff… ¡Guaa!', '¡Algo se ha caído!', '¡No me lo creo! ¡Era un malvado espíritu!'),
        3: ('item', 'ITEM_RARE_CANDY'),
        4: ('item', 'ITEM_PP_UP'),
    },
    coords=[{'x': 11, 'y': 15, 'script': MAROWAK}, {'x': 12, 'y': 16, 'script': MAROWAK}],
    extra_scripts=MAROWAK_S,
    texts={
        'KantoPokemonTower_6F_Text_BeGoneIntruders': '¡Vete… ya…! ¡Fueeera…!',
        'KantoPokemonTower_6F_Text_GhostCalm': 'El espíritu de MAROWAK por fin descansa en paz…',
        'KantoPokemonTower_6F_Text_GhostStill': 'El espíritu sigue sin encontrar la paz…',
    },
    _flags=['FLAG_KANTO_MAROWAK_GHOST'],
),
'KantoPokemonTower_7F': dict(
    src='PokemonTower_7F_Frlg',
    objects={
        0: ('script', FUJI),
        1: T('TRAINER_KANTO_TOWER_GRUNT_1', '¿Qué quieres? ¿Qué haces aquí?', '¡Me rindo!', '¡Voy a olvidar todo esto!'),
        2: T('TRAINER_KANTO_TOWER_GRUNT_2', 'El viejo se plantó aquí arriba y empezó a decir que estábamos molestando a los espíritus.|¡Nosotros solo buscábamos POKéMON fantasma para vender!', '¡Por favor! ¡Basta!', '¡Los POKéMON sólo sirven para ganar dinero!|¡No te metas en nuestros asuntos!'),
        3: T('TRAINER_KANTO_TOWER_GRUNT_3', '¡No vas a salvar a nadie!', '¡No luches contra nosotros, el TEAM ROCKET!', 'ATLAS nos espera en la GUARIDA, bajo el CASINO de AZULONA…|¡Uy! ¡Eso no tenía que decirlo!'),
    },
    extra_scripts=FUJI_S,
    _flags=['FLAG_KANTO_RECEIVED_AUDINITE'],
    texts={
        'KantoPokemonTower_7F_Text_FujiRockets': 'SR. FUJI: Esos jóvenes del TEAM ROCKET no dejan descansar a los espíritus de la TORRE…',
        'KantoPokemonTower_7F_Text_FujiThanks': 'SR. FUJI: ¡Gracias! Los espíritus de la TORRE por fin podrán descansar.|Por favor, acepta esto. Me lo regaló una entrenadora de KALOS hace muchos años.',
        'KantoPokemonTower_7F_Text_FujiAudinite': 'SR. FUJI: Es una AUDINITA. AUDINO megaevoluciona y cuida aún mejor de sus compañeros.|Trata bien a tus POKéMON. Ellos te lo devolverán siempre.',
        'KantoPokemonTower_7F_Text_FujiDone': 'SR. FUJI: Gracias a ti, la TORRE vuelve a estar en paz.',
    },
),
# ------------------------------------------------------------------ CASINO Y GUARIDA ROCKET
'KantoCeladonCity_GameCorner': dict(
    src='CeladonCity_GameCorner_Frlg',
    objects={
        0: ('npc', 'El CASINO está cerrado. Yo solo vengo a limpiar.|Pero últimamente oigo ruidos detrás de ese cartel del fondo…'),
        2: ('npc', 'Escucha y calla.|Dicen que el TEAM ROCKET ha vuelto a esconderse aquí.'),
        7: ('npc', '¡Los juegos dan miedo! ¡Es tan fácil enviciarse!|Menos mal que cerraron el CASINO.'),
        10: T('TRAINER_KANTO_GAMECORNER_GRUNT', '¡Yo protejo este cartel! ¡Lárgate de aquí!', '¡Auuu!', '¡Nuestra GUARIDA ha sido descubierta!|¡Voy a decírselo a ATLAS!'),
    },
    signs={34: '¡Oye!|Detrás del cartel hay un botón. Ya está pulsado y la escalera, abierta.'},
),
'KantoRocketHideout_B1F': con_planta(dict(
    src='RocketHideout_B1F_Frlg',
    objects={
        0: T('TRAINER_KANTO_HIDEOUT_GRUNT_1', '¡Has destrozado nuestros planes!', '¡Chamuscado!', '¡No te vas a salir con la tuya, impresentable!'),
        1: T('TRAINER_KANTO_HIDEOUT_GRUNT_2', '¿Quién eres tú? ¿Y cómo has llegado aquí?', '¡Auuu! ¡He perdido!', '¿Vas a luchar contra el TEAM ROCKET?'),
        2: T('TRAINER_KANTO_HIDEOUT_GRUNT_3', '¿Por qué has venido aquí?', '¡Esto no funcionará!', '¡Vale, hablaré! ¡Toma el ascensor para ver a ATLAS!'),
        3: T('TRAINER_KANTO_HIDEOUT_GRUNT_4', '¡Alerta! ¡Nos invaden!', '¡¡¡No lo he conseguido!!!', 'Desde que GIOVANNI se fue, aquí manda ATLAS.'),
        4: T('TRAINER_KANTO_HIDEOUT_GRUNT_5', '¿Te has perdido? Pobre…', '¿Por qué…?', '¡Con tanto lío se ha abierto la puerta!'),
        5: ('item', 'ITEM_MAX_REPEL'),
        6: ('item', 'ITEM_HYPER_POTION'),
    },
), 'KantoRocketHideout_B1F', HIDEOUT_FLOORS, 'MAP_KANTO_ROCKET_HIDEOUT_B1F'),
'KantoRocketHideout_B2F': con_planta(dict(
    src='RocketHideout_B2F_Frlg',
    objects={
        0: T('TRAINER_KANTO_HIDEOUT_GRUNT_6', '¡ATLAS dice que el TEAM ROCKET volverá a dominar KANTO!', '¡Me rindo!', 'La GUARIDA tiene 4 sótanos.|¿Podrás llegar hasta ATLAS?'),
        1: ('item', 'ITEM_FULL_RESTORE'),
        2: ('item', 'ITEM_MOON_STONE'),
        3: ('item', 'ITEM_PP_UP'),
        4: ('item', 'ITEM_MAX_POTION'),
    },
), 'KantoRocketHideout_B2F', HIDEOUT_FLOORS, 'MAP_KANTO_ROCKET_HIDEOUT_B2F'),
'KantoRocketHideout_B3F': dict(
    src='RocketHideout_B3F_Frlg',
    objects={
        0: T('TRAINER_KANTO_HIDEOUT_GRUNT_7', '¡Nos dijeron desde arriba que venías!', '¿Qué? ¿He perdido? ¡NO!', '¡Venga, adelante! ATLAS está en el último sótano.'),
        1: T('TRAINER_KANTO_HIDEOUT_GRUNT_8', '¡Deja de meterte en los asuntos del TEAM ROCKET!', '¡Uff! ¡Me ha machacado!', 'Robamos algo muy valioso del laboratorio de PUEBLO PALETA.|ATLAS lo guarda en su despacho.'),
        2: ('item', 'ITEM_RARE_CANDY'),
        3: ('item', 'ITEM_TM_TAUNT'),
        4: ('item', 'ITEM_BLACK_GLASSES'),
    },
),
'KantoRocketHideout_B4F': con_planta(dict(
    src='RocketHideout_B4F_Frlg',
    objects_gfx={0: {'gfx': 'OBJ_EVENT_GFX_ROCKET_M'}},
    objects={
        0: ('script', ATLAS_P),
        2: T('TRAINER_KANTO_HIDEOUT_GRUNT_9', '¿Vienes a por ATLAS? ¡Primero tendrás que pasar por encima de mí!', '¡No!', '¡Oh, no! ATLAS se va a enfadar…'),
        4: T('TRAINER_KANTO_HIDEOUT_GRUNT_10', '¿Acaso no ves la belleza de nuestros actos malvados?', '¡Ayayay!', '¡ATLAS! ¡Siento haberle fallado!'),
        5: T('TRAINER_KANTO_HIDEOUT_GRUNT_11', '¡Te conozco! ¡Eres el CAMPEÓN de HOENN!', '¡Me han vuelto a machacar!', '¿Tienes algo en contra del TEAM ROCKET?'),
        6: ('item', 'ITEM_TM_SLUDGE_BOMB'),
        7: ('item', 'ITEM_MAX_ETHER'),
        8: ('item', 'ITEM_CALCIUM'),
    },
    extra_scripts=ATLAS_S,
    texts=ATLAS_T,
    _flags=['FLAG_KANTO_RECEIVED_VENUSAURITE'],
), 'KantoRocketHideout_B4F', HIDEOUT_FLOORS, 'MAP_KANTO_ROCKET_HIDEOUT_B4F'),
'KantoRocketHideout_Elevator': dict(
    src='RocketHideout_Elevator_Frlg',
    objects={},
    signs={0: ('script', H_PANEL)},
    extra_scripts=H_SCRIPTS,
    texts=H_TEXTS,
),
# ------------------------------------------------------------------ SILPH S.A.
'KantoSilphCo_1F': con_planta(dict(
    src='SilphCo_1F_Frlg',
    objects={0: ('npc', '¡Socorro! ¡El TEAM ROCKET ha vuelto a ocupar el edificio!|Su jefa, ATENEA, está arriba del todo, en el P10, con el PRESIDENTE.')},
    signs={0: 'OFICINA CENTRAL DE SILPH S.A.|PB'},
), 'KantoSilphCo_1F', SILPH_FLOORS, 'MAP_KANTO_SILPH_CO_1F'),
'KantoSilphCo_2F': con_planta(dict(
    src='SilphCo_2F_Frlg',
    objects={
        0: T('TRAINER_KANTO_SILPH_GRUNT_1', '¡Oye, tú! ¿Qué haces aquí?', '¡He metido la pata!', '¡SILPH S.A. va a trabajar para el TEAM ROCKET!'),
        1: T('TRAINER_KANTO_JERRY', '¡Estás en zona prohibida! ¡Vuelve a casa!', '¡Eres genial!', '¿Puedes resolver este laberinto?'),
        2: T('TRAINER_KANTO_SILPH_GRUNT_2', '¡Aquí no pueden entrar los niños!', '¡Muy fuerte!', '¡Las baldosas con forma de diamante son puntos de teletransporte!|¡Son medios de transporte de alta tecnología!'),
        3: T('TRAINER_KANTO_CONNOR', '¡Socorro! ¡Soy un empleado de SILPH S.A.!', '¿Cómo sabías que yo era un ROCKET?', '¡Trabajo para SILPH S.A. y para el TEAM ROCKET!'),
        4: ('npc', 'Los ROCKET han abierto todas las puertas con LLAVE MAGNÉTICA.|Al menos ahora se puede ir de un sitio a otro…'),
    },
    signs={9: 'OFICINA CENTRAL DE SILPH S.A.|P1'},
), 'KantoSilphCo_2F', SILPH_FLOORS, 'MAP_KANTO_SILPH_CO_2F'),
'KantoSilphCo_3F': con_planta(dict(
    src='SilphCo_3F_Frlg',
    objects={
        0: T('TRAINER_KANTO_SILPH_GRUNT_3', '¡Eh, no nos molestes más!', '¡Me rindo!', '¿Una pista? Las baldosas te llevan a otras plantas.'),
        1: ('npc', 'Trabajo para SILPH S.A. ¿Qué debería hacer?'),
        2: T('TRAINER_KANTO_JOSE', '¡¡¡Apoyo más al TEAM ROCKET que a SILPH S.A.!!!', '¡Me has derrotado!', 'Mmmm…|¡El TEAM ROCKET me dijo que si les ayudaba, me dejarían estudiar a los POKéMON!'),
        3: ('item', 'ITEM_HYPER_POTION'),
    },
    signs={9: 'OFICINA CENTRAL DE SILPH S.A.|P2'},
), 'KantoSilphCo_3F', SILPH_FLOORS, 'MAP_KANTO_SILPH_CO_3F'),
'KantoSilphCo_4F': con_planta(dict(
    src='SilphCo_4F_Frlg',
    objects={
        0: T('TRAINER_KANTO_SILPH_GRUNT_4', '¡Nos invaden!', '¿Quién eres tú?', '¡Será mejor que se lo diga a ATENEA!'),
        1: T('TRAINER_KANTO_SILPH_GRUNT_5', '¡El TEAM ROCKET se ha apoderado de SILPH S.A.!', '¡Arrgh!', '¡Ja, ja, ja! ¡ATENEA quería este edificio!'),
        2: T('TRAINER_KANTO_RODNEY', '¡Mi POKéMON es mi fiel defensor!', '¡Has debilitado a mi POKéMON!', 'Las puertas están abiertas, pero el edificio sigue siendo un laberinto.'),
        3: ('npc', '¡Sssh! ¿Acaso no ves que me estoy escondiendo?'),
        4: ('item', 'ITEM_MAX_REVIVE'),
        5: ('item', 'ITEM_ESCAPE_ROPE'),
        6: ('item', 'ITEM_FULL_HEAL'),
        7: ('item', 'ITEM_TM_FLAMETHROWER'),
    },
    signs={9: 'OFICINA CENTRAL DE SILPH S.A.|P3'},
), 'KantoSilphCo_4F', SILPH_FLOORS, 'MAP_KANTO_SILPH_CO_4F'),
'KantoSilphCo_5F': con_planta(dict(
    src='SilphCo_5F_Frlg',
    objects={
        0: T('TRAINER_KANTO_SILPH_GRUNT_6', '¡Respeta un poco al TEAM ROCKET!', '(Tos)… (Tos)…', 'Eso me recuerda que…|¡KOFFING evoluciona y se transforma en WEEZING!'),
        1: T('TRAINER_KANTO_DALTON', '¿Qué?|¡Aquí no debería haber niños!', '¿Cómo me pasa esto a mí?', '¡Sólo has llegado al P4! ¡ATENEA aún está muy lejos!'),
        2: ('npc', 'El TEAM ROCKET está buscando a un intruso.|Te buscan a ti, ¿no?'),
        3: T('TRAINER_KANTO_BEAU', '¡En este piso estudiamos la tecnología de las POKé BALL!', '¡Uff! ¡Vaya!', '¡Los ROCKET quieren fabricar MASTER BALLS en serie!'),
        4: T('TRAINER_KANTO_SILPH_GRUNT_7', 'Dicen que se ha colado alguien…', '¡Boooom!', '¡No es que sea muy inteligente provocar al TEAM ROCKET!'),
        5: ('item', 'ITEM_PROTEIN'),
        6: ('item', 'ITEM_TM_FOCUS_PUNCH'),
        8: ('npc', 'Los ROCKET quieren nuestros planos de la MASTER BALL.|¡Por suerte, solo el PRESIDENTE sabe dónde están!'),
    },
    signs={
        13: '¡Un INFORME sobre los POKéMON!|Se ha confirmado que algunos POKéMON evolucionan cuando se realiza un intercambio.',
        14: '¡Un INFORME sobre los POKéMON!|¡Confirmadas más de 900 técnicas POKéMON!',
        15: '¡Un INFORME sobre los POKéMON!|PORYGON, el primer POKéMON virtual, se creó en SILPH S.A.',
        17: 'OFICINA CENTRAL DE SILPH S.A.|P4',
    },
), 'KantoSilphCo_5F', SILPH_FLOORS, 'MAP_KANTO_SILPH_CO_5F'),
'KantoSilphCo_6F': con_planta(dict(
    src='SilphCo_6F_Frlg',
    objects={
        0: T('TRAINER_KANTO_SILPH_GRUNT_8', '¡Soy uno de los 4 HERMANOS ROCKET!', '¡Qué paliza!', '¡No importa! ¡Mis hermanos me vengarán!'),
        1: ('npc', '¡Oh, por favor! ¡Ayúdame!'),
        2: ('npc', '¡Míralo! ¡Es tan cobarde!'),
        3: ('npc', 'Deben de haber elegido SILPH por nuestros productos POKéMON.'),
        4: ('npc', '¡Los ROCKET vinieron y se apoderaron de todo el edificio!'),
        5: ('npc', '¡El TEAM ROCKET quiere conquistar el mundo con sus POKéMON!'),
        6: T('TRAINER_KANTO_TAYLOR', 'No puedo con el PRESIDENTE…|¡No debía haberme enviado a la SUCURSAL TIKSI!', '¡Estoy acabado!', '¿La SUCURSAL TIKSI? ¡Está en medio de la nada!'),
        7: ('item', 'ITEM_HP_UP'),
        8: ('item', 'ITEM_ULTRA_BALL'),
        9: T('TRAINER_KANTO_SILPH_GRUNT_9', '¿Te atreves a traicionar al TEAM ROCKET?', '¡Debería darte vergüenza!', '¡Si apoyas la justicia, traicionarás al malvado!'),
    },
    signs={5: 'OFICINA CENTRAL DE SILPH S.A.|P5'},
), 'KantoSilphCo_6F', SILPH_FLOORS, 'MAP_KANTO_SILPH_CO_6F'),
'KantoSilphCo_7F': con_planta(dict(
    src='SilphCo_7F_Frlg',
    objects={
        1: ('script', LAPRAS),
        2: T('TRAINER_KANTO_SILPH_GRUNT_10', '¡Soy uno de los 4 HERMANOS ROCKET!', '¡Auch! ¡Hermanos, he perdido!', 'No importa. ¡Mis hermanos te devolverán el favor!'),
        3: T('TRAINER_KANTO_SILPH_GRUNT_11', '¿Que nos invaden? ¿No serás tú?', '¡Vale! ¡He perdido!', '¡Vete a casa antes de que se enfade ATENEA!'),
        4: T('TRAINER_KANTO_SILPH_GRUNT_19', '¡Oh, oh! ¿Qué tenemos por aquí?', '¡Luces fuera!', '¡No encontrarás a ATENEA con sólo merodear por ahí!'),
        5: ('npc', '¡Oye! ¡Este lugar es muy peligroso!|¿Has venido a salvarme? ¡Pues no puedes!'),
        6: ('npc', '¡El TEAM ROCKET busca la MASTER BALL para poder atrapar cualquier tipo de POKéMON!'),
        7: ('npc', '¡Sería horrible que el TEAM ROCKET se hiciera con SILPH S.A. o con nuestros POKéMON!'),
        8: T('TRAINER_KANTO_JOSHUA', '¡Ejem!|¿Me confundiste con un empleado de SILPH?', '¡Estoy acabado!', '¡A pesar de tu edad, eres genial entrenando POKéMON!'),
        9: ('item', 'ITEM_CALCIUM'),
        10: ('item', 'ITEM_TM_HYPER_BEAM'),
    },
    signs={13: 'OFICINA CENTRAL DE SILPH S.A.|P6'},
    extra_scripts=LAPRAS_S,
    texts={
        'KantoSilphCo_7F_Text_LaprasGift': '¡Hola! ¡Tú no eres de los ROCKET! ¿Has venido a salvarnos? ¡Pues gracias!|Voy a darte este POKéMON. Aquí lo tenían encerrado.',
        'KantoSilphCo_7F_Text_ReceivedLapras': '¡{PLAYER} ha recibido un LAPRAS!',
        'KantoSilphCo_7F_Text_LaprasInfo': 'Es un LAPRAS. Es muy inteligente y le encanta llevar gente sobre su lomo.|Seguro que contigo será feliz.',
        'KantoSilphCo_7F_Text_LaprasFull': 'Vaya, no tienes sitio para él.|Libera un hueco en el PC y vuelve.',
    },
    _flags=['FLAG_KANTO_RECEIVED_LAPRAS'],
), 'KantoSilphCo_7F', SILPH_FLOORS, 'MAP_KANTO_SILPH_CO_7F'),
'KantoSilphCo_8F': con_planta(dict(
    src='SilphCo_8F_Frlg',
    objects={
        0: T('TRAINER_KANTO_SILPH_GRUNT_12', '¡No podrás ir más lejos!', '¡No eres tan valiente!', '¡Si no retrocedes, pediré refuerzos!'),
        1: T('TRAINER_KANTO_SILPH_GRUNT_13', '¡Soy uno de los 4 HERMANOS ROCKET!', '¡Ahhhg! ¡Hermanos! ¡Tenéis que vengarme!', '¡Mis hermanos se encargarán de ti!'),
        2: T('TRAINER_KANTO_PARKER', '¡Nos estás dando muchos problemas!', '¿Qué? ¿He perdido?', '¿Qué opinas del laberinto del EDIFICIO SILPH?'),
        3: ('npc', 'Me pregunto si SILPH estará acabada.'),
        4: ('item', 'ITEM_IRON'),
        5: ('npc', 'Los ROCKET nos obligaban a trabajar para ellos.|¡Ojalá alguien les dé su merecido!'),
    },
    signs={5: 'OFICINA CENTRAL DE SILPH S.A.|P7'},
), 'KantoSilphCo_8F', SILPH_FLOORS, 'MAP_KANTO_SILPH_CO_8F'),
'KantoSilphCo_9F': con_planta(dict(
    src='SilphCo_9F_Frlg',
    objects={
        0: T('TRAINER_KANTO_ED', '¡Tus POKéMON tienen puntos débiles! ¡Yo puedo verlos!', '¡Me has machacado!', '¡Aprovechar sus puntos débiles funciona! ¡Piensa en los tipos!'),
        1: T('TRAINER_KANTO_SILPH_GRUNT_14', '¡Soy uno de los 4 HERMANOS ROCKET!', '¡Hermanos! ¡He perdido!', '¡Mis hermanos me vengarán!'),
        2: ('script', HEAL),
        3: T('TRAINER_KANTO_SILPH_GRUNT_15', '¡Tus POKéMON parecen adorarte!', '¡Buaah!', 'Si yo hubiera empezado como ENTRENADOR a tu edad…'),
    },
    signs={18: 'OFICINA CENTRAL DE SILPH S.A.|P8'},
    extra_scripts=HEAL_S,
    texts={
        'KantoSilphCo_9F_Text_Rest': '¡Tienes cara de cansancio! ¡Deberías echarte una siestecita!',
        'KantoSilphCo_9F_Text_DontGiveUp': '¡No te rindas!',
    },
), 'KantoSilphCo_9F', SILPH_FLOORS, 'MAP_KANTO_SILPH_CO_9F'),
'KantoSilphCo_10F': con_planta(dict(
    src='SilphCo_10F_Frlg',
    objects={
        0: T('TRAINER_KANTO_TRAVIS', '¡Ya está bien de tonterías!', '¡Se acabó lo que se daba!', '¿Te alegra haberme ganado? ¡Pues vete a casa!'),
        1: ('npc', '¡Buaaaa! ¡Tengo miedo!'),
        2: T('TRAINER_KANTO_SILPH_GRUNT_16', '¡Hola, éste es el P9! ¡Me alegra que hayas venido!', '¡Estoy aturdido!', '¡Bien hecho, pero la sala del consejo está un piso más arriba!'),
        3: ('item', 'ITEM_CARBOS'),
        4: ('item', 'ITEM_ULTRA_BALL'),
        5: ('item', 'ITEM_RARE_CANDY'),
    },
    signs={5: 'OFICINA CENTRAL DE SILPH S.A.|P9'},
), 'KantoSilphCo_10F', SILPH_FLOORS, 'MAP_KANTO_SILPH_CO_10F'),
'KantoSilphCo_11F': con_planta(dict(
    src='SilphCo_11F_Frlg',
    objects_gfx={2: {'gfx': 'OBJ_EVENT_GFX_ROCKET_F'}},
    objects={
        0: ('script', PRESIDENT),
        1: ('npc', 'SECRETARIA: ¡Gracias por venir!|Todos los que trabajamos para el PRESIDENTE admiramos tu valor.'),
        2: ('script', ATENEA_P),
        3: T('TRAINER_KANTO_SILPH_GRUNT_17', '¡Alto! ¿Tienes una cita con ATENEA?', '¡Auch! ¡Me han derribado!', 'Ten cuidado, ¡Los POKéMON de ATENEA son terribles!'),
        4: ('item', 'ITEM_ZINC'),
        5: T('TRAINER_KANTO_SILPH_GRUNT_18', '¡Alto ahí! ¡No te muevas!', 'No… ¡Por favor!', '¿¡Qué!? ¿Quieres ver a ATENEA?'),
    },
    signs={5: 'OFICINA CENTRAL DE SILPH S.A.|P10'},
    extra_scripts=ATENEA_S + PRESIDENT_S,
    texts={**ATENEA_T,
        'KantoSilphCo_11F_Text_PresidentHelp': 'PRESIDENTE: ¡Por favor, ayúdanos! ¡Esa mujer quiere los planos de la MASTER BALL!',
        'KantoSilphCo_11F_Text_PresidentThanks': 'PRESIDENTE: ¡Gracias! ¡Has salvado a SILPH S.A.!|No sé cómo agradecértelo… Ya tienes una MASTER BALL, ¿verdad?|Entonces acepta estas piedras. Las estudiábamos en nuestro laboratorio.',
        'KantoSilphCo_11F_Text_PresidentStones': 'PRESIDENTE: Son la CHARIZARDITA X y la CHARIZARDITA Y.|Con una de ellas, CHARIZARD megaevoluciona. ¡Cada una de una forma distinta!',
        'KantoSilphCo_11F_Text_PresidentDone': 'PRESIDENTE: SILPH S.A. siempre estará en deuda contigo.',
    },
    _flags=['FLAG_KANTO_DEFEATED_ATENEA_REWARD', 'FLAG_KANTO_RECEIVED_CHARIZARDITES'],
), 'KantoSilphCo_11F', SILPH_FLOORS, 'MAP_KANTO_SILPH_CO_11F'),
'KantoSilphCo_Elevator': dict(
    src='SilphCo_Elevator_Frlg',
    objects={},
    signs={0: ('script', S_PANEL)},
    extra_scripts=S_SCRIPTS,
    texts=S_TEXTS,
),
}

TRAINERS = [
    # Torre Pokémon (Lavanda)
    channeler('TRAINER_KANTO_PATRICIA', 'PATRICIA', 64, ['Haunter', 'Misdreavus', 'Banette']),
    channeler('TRAINER_KANTO_CARLY', 'CARI', 64, ['Gengar', 'Dusclops']),
    channeler('TRAINER_KANTO_HOPE', 'ESPE', 64, ['Sableye', 'Haunter', 'Mismagius']),
    channeler('TRAINER_KANTO_LAUREL', 'LORENA', 65, ['Chandelure', 'Drifblim']),
    channeler('TRAINER_KANTO_JODY', 'JIMENA', 65, ['Gengar', 'Froslass', 'Cofagrigus']),
    channeler('TRAINER_KANTO_PAULA', 'PAULA', 65, ['Golurk', 'Dusknoir']),
    channeler('TRAINER_KANTO_RUTH', 'RENATA', 65, ['Mismagius', 'Sableye', 'Banette']),
    channeler('TRAINER_KANTO_TAMMY', 'TAMARA', 65, ['Gourgeist', 'Trevenant']),
    channeler('TRAINER_KANTO_KARINA', 'LINA', 66, ['Marowak-Alola', 'Runerigus', 'Gengar']),
    channeler('TRAINER_KANTO_JANAE', 'JANA', 66, ['Dragapult', 'Mimikyu']),
    channeler('TRAINER_KANTO_ANGELICA', 'ANGÉLICA', 66, ['Chandelure', 'Dusknoir', 'Spiritomb']),
    channeler('TRAINER_KANTO_JENNIFER', 'JULIANA', 66, ['Aegislash', 'Gengar']),
    channeler('TRAINER_KANTO_EMILIA', 'EMILIA', 67, ['Mismagius', 'Froslass', 'Polteageist']),
    grunt('TRAINER_KANTO_TOWER_GRUNT_1', 66, ['Golbat', 'Arbok', 'Raticate']),
    grunt('TRAINER_KANTO_TOWER_GRUNT_2', 66, ['Weezing', 'Muk', 'Hypno']),
    grunt('TRAINER_KANTO_TOWER_GRUNT_3', 67, ['Crobat', 'Houndoom', 'Weezing']),
    # Casino y Guarida Rocket (Azulona)
    grunt('TRAINER_KANTO_GAMECORNER_GRUNT', 66, ['Raticate', 'Golbat', 'Arbok']),
    grunt('TRAINER_KANTO_HIDEOUT_GRUNT_1', 66, ['Muk', 'Weezing', 'Golbat']),
    grunt('TRAINER_KANTO_HIDEOUT_GRUNT_2', 66, ['Persian', 'Arbok', 'Raticate']),
    grunt('TRAINER_KANTO_HIDEOUT_GRUNT_3', 67, ['Houndoom', 'Crobat']),
    grunt('TRAINER_KANTO_HIDEOUT_GRUNT_4', 67, ['Weezing-Galar', 'Skuntank', 'Hypno']),
    grunt('TRAINER_KANTO_HIDEOUT_GRUNT_5', 67, ['Drapion', 'Honchkrow', 'Muk']),
    grunt('TRAINER_KANTO_HIDEOUT_GRUNT_6', 67, ['Golbat', 'Mightyena', 'Arbok']),
    grunt('TRAINER_KANTO_HIDEOUT_GRUNT_7', 68, ['Crobat', 'Toxicroak', 'Houndoom']),
    grunt('TRAINER_KANTO_HIDEOUT_GRUNT_8', 68, ['Weavile', 'Muk-Alola', 'Weezing']),
    grunt('TRAINER_KANTO_HIDEOUT_GRUNT_9', 68, ['Hypno', 'Persian-Alola', 'Arbok']),
    grunt('TRAINER_KANTO_HIDEOUT_GRUNT_10', 69, ['Drapion', 'Crobat', 'Bisharp']),
    grunt('TRAINER_KANTO_HIDEOUT_GRUNT_11', 69, ['Honchkrow', 'Houndoom', 'Weezing-Galar']),
    party('TRAINER_KANTO_ATLAS', 'ATLAS', 'Team Rocket Frlg', 'Rocket Grunt M Frlg', [
        mon('Houndoom', 71, 'Flash Fire', 'Timid', 'Houndoominite', ['Dark Pulse', 'Fire Blast', 'Sludge Bomb', 'Nasty Plot']),
        mon('Crobat', 70, 'Infiltrator', 'Jolly', 'Leftovers', ['Brave Bird', 'Cross Poison', 'U-turn', 'Roost']),
        mon('Weezing-Galar', 70, 'Neutralizing Gas', 'Bold', 'Black Sludge', ['Strange Steam', 'Sludge Bomb', 'Will-O-Wisp', 'Pain Split']),
        mon('Tyranitar', 71, 'Sand Stream', 'Adamant', 'Choice Band', ['Stone Edge', 'Crunch', 'Earthquake', 'Ice Punch']),
        mon('Honchkrow', 72, 'Moxie', 'Adamant', 'Life Orb', ['Brave Bird', 'Sucker Punch', 'Night Slash', 'Superpower']),
    ], items=['Full Restore', 'Full Restore'], **ROCKET),
    # Silph S.A. (Azafrán)
    grunt('TRAINER_KANTO_SILPH_GRUNT_1', 68, ['Golbat', 'Weezing', 'Raticate']),
    scientist('TRAINER_KANTO_JERRY', 'JERÓNIMO', 68, ['Magnezone', 'Porygon2', 'Electrode']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_2', 68, ['Arbok', 'Muk', 'Persian']),
    scientist('TRAINER_KANTO_CONNOR', 'ROGELIO', 68, ['Weezing', 'Magneton', 'Rotom-Wash']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_3', 68, ['Hypno', 'Crobat', 'Skuntank']),
    scientist('TRAINER_KANTO_JOSE', 'JOSE', 68, ['Porygon-Z', 'Klinklang', 'Electrode']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_4', 69, ['Weezing', 'Golbat', 'Houndoom']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_5', 69, ['Raticate-Alola', 'Arbok', 'Muk']),
    scientist('TRAINER_KANTO_RODNEY', 'RODOLFO', 69, ['Metagross', 'Magnezone']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_6', 69, ['Weezing', 'Weezing-Galar', 'Koffing']),
    simple('TRAINER_KANTO_DALTON', 'RODRIGO', 'Juggler Frlg', 'Juggler Frlg', 69, ['Mr. Mime', 'Hypno', 'Alakazam'], music='Suspicious'),
    scientist('TRAINER_KANTO_BEAU', 'BENITO', 69, ['Magnezone', 'Electivire', 'Klefki']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_7', 69, ['Electrode', 'Weezing', 'Muk']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_8', 70, ['Crobat', 'Drapion', 'Houndoom']),
    scientist('TRAINER_KANTO_TAYLOR', 'TIRSO', 70, ['Porygon2', 'Magnezone', 'Rotom-Frost']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_9', 70, ['Honchkrow', 'Muk-Alola', 'Arbok']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_10', 70, ['Crobat', 'Weavile', 'Weezing']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_11', 70, ['Houndoom', 'Skuntank', 'Hypno']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_19', 70, ['Golbat', 'Muk', 'Weezing']),
    scientist('TRAINER_KANTO_JOSHUA', 'JOSUÉ', 70, ['Metagross', 'Porygon-Z', 'Electrode-Hisui']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_12', 71, ['Drapion', 'Toxicroak', 'Golbat']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_13', 71, ['Crobat', 'Houndoom', 'Bisharp']),
    scientist('TRAINER_KANTO_PARKER', 'PASCUAL', 71, ['Magnezone', 'Rotom-Heat', 'Klinklang']),
    scientist('TRAINER_KANTO_ED', 'MANU', 71, ['Porygon-Z', 'Electivire', 'Magmortar']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_14', 71, ['Weezing-Galar', 'Honchkrow', 'Muk']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_15', 71, ['Arbok', 'Persian-Alola', 'Crobat']),
    scientist('TRAINER_KANTO_TRAVIS', 'TOBÍAS', 72, ['Metagross', 'Magnezone', 'Porygon2']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_16', 72, ['Houndoom', 'Drapion', 'Crobat']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_17', 72, ['Weavile', 'Toxicroak', 'Honchkrow']),
    grunt('TRAINER_KANTO_SILPH_GRUNT_18', 72, ['Bisharp', 'Muk-Alola', 'Weezing']),
    party('TRAINER_KANTO_ATENEA', 'ATENEA', 'Team Rocket Frlg', 'Rocket Grunt F Frlg', [
        mon('Arbok', 73, 'Intimidate', 'Jolly', 'Black Sludge', ['Gunk Shot', 'Sucker Punch', 'Coil', 'Earthquake']),
        mon('Vileplume', 73, 'Effect Spore', 'Bold', 'Leftovers', ['Giga Drain', 'Sludge Bomb', 'Sleep Powder', 'Moonlight']),
        mon('Toxicroak', 73, 'Dry Skin', 'Adamant', 'Life Orb', ['Drain Punch', 'Gunk Shot', 'Sucker Punch', 'Swords Dance']),
        mon('Hydreigon', 74, 'Levitate', 'Timid', 'Choice Specs', ['Dark Pulse', 'Draco Meteor', 'Flamethrower', 'Earth Power']),
        mon('Gengar', 75, 'Cursed Body', 'Timid', 'Gengarite', ['Shadow Ball', 'Sludge Wave', 'Focus Blast', 'Nasty Plot']),
    ], items=['Full Restore', 'Full Restore'], **ROCKET_F),
]

WILD = [
    {'map': f'MAP_KANTO_POKEMON_TOWER_{n}F', 'base_label': f'gKantoPokemonTower{n}F', 'land_mons': {'encounter_rate': 10, 'mons': [
        {'min_level': b + a, 'max_level': b + c, 'species': 'SPECIES_' + s} for (a, c), s in zip(
            [(0, 2), (0, 2), (1, 3), (1, 3), (2, 4), (2, 4), (2, 4), (2, 4), (3, 5), (3, 5), (4, 6), (4, 6)],
            ['GASTLY', 'HAUNTER', 'GASTLY', 'CUBONE', 'MISDREAVUS', 'DUSKULL', 'HAUNTER', 'LITWICK', 'SHUPPET', 'DUSCLOPS', 'GENGAR', 'LAMPENT'])]}}
    for n, b in [(3, 60), (4, 61), (5, 62), (6, 63), (7, 64)]
]

HEAL = []
