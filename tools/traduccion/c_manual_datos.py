# Traducciones a mano (no hay texto oficial para estas cadenas en las fuentes).
# Terminología oficial: nombres de objetos, movimientos, lugares y menús de
# Esmeralda / RFVH / juegos recientes en español.
# Formato: fichero -> [(literal inglés exacto, literal español), ...]
# Las secuencias \n, \p, \l se escriben tal cual aparecen en el C.

TIPOS = [('NORMAL', 'Normal'), ('FIGHTING', 'Lucha'), ('FLYING', 'Volador'),
         ('POISON', 'Veneno'), ('GROUND', 'Tierra'), ('ROCK', 'Roca'),
         ('BUG', 'Bicho'), ('GHOST', 'Fantasma'), ('STEEL', 'Acero'),
         ('???', '???'), ('FIRE', 'Fuego'), ('WATER', 'Agua'), ('GRASS', 'Planta'),
         ('PSYCHIC', 'Psíquico'), ('DRAGON', 'Dragón'), ('DARK', 'Siniestro'),
         ('FAIRY', 'Hada'), ('STELLAR', 'Estelar')]

TRAD = {
'src/battle_info.c': [
    ('Attack', 'Ataque'), ('Defense', 'Defensa'), ('Speed', 'Velocidad'),
    ('Accuracy', 'Precisión'), ('Evasion', 'Evasión'),
    ('None', 'Nada'), ('Ability', 'Habilidad'), ('Tera\\nType:', 'Tipo\\nTera:'),
    (' turns', ' turnos'), ('Active States and Effects', 'Estados y efectos activos'),
    ('its last move', 'su último movimiento'), ('A move', 'Un movimiento'),
    ('Fire', 'Fuego'), ('Rock', 'Roca'), ('Grass', 'Planta'), ('Water', 'Agua'),
],
'src/data/types_info.h':
    [('a move', 'un movimiento')] +
    [('a %s move' % en, 'un ataque de tipo %s' % es) for en, es in TIPOS] +
    [('an ELECTRIC move', 'un ataque de tipo Eléctrico'), ('an ICE move', 'un ataque de tipo Hielo')],
'src/strings.c': [
    ('ARCHIE', 'AQUILES'), ('MAXIE', 'MAGNO'),
    ('{A_BUTTON}NEXT', '{A_BUTTON}SIG.'),
    ('{A_BUTTON}NEXT {B_BUTTON}BACK', '{A_BUTTON}SIG. {B_BUTTON}ATRÁS'),
    ('BOY', 'CHICO'), ('GIRL', 'CHICA'),
    ('What would you like to do?', '¿Qué quieres hacer?'),
    ('BILL\'S PC', 'PC de BILL'),
    ('{STR_VAR_1} learned\\n{STR_VAR_2}!{PAUSE_UNTIL_PRESS}', '¡{STR_VAR_1} ha aprendido\\n{STR_VAR_2}!{PAUSE_UNTIL_PRESS}'),
    ('{STR_VAR_1} regained health.{PAUSE_UNTIL_PRESS}', '{STR_VAR_1} ha recuperado la salud.{PAUSE_UNTIL_PRESS}'),
    ('FIFTH', 'Quinto'),
    ('This can\'t be placed here.\\nIt must be on a Desk, etc.', 'Esto no se puede poner aquí.\\nTiene que ir sobre una mesa, etc.'),
    ('The entire text can\'t be deleted.', 'No se puede borrar todo el texto.'),
    ('The edited text will not be saved.', 'El texto editado no se guardará.'),
    ('Is that okay?', '¿Te parece bien?'),
    ('Please enter a phrase or word.', 'Escribe una palabra o locución.'),
    ('That\'s trendy already!', '¡Eso ya está de moda!'),
    ('Quit giving information?', '¿Dejar de dar información?'),
    ('Set the answer!', '¡Elige la respuesta!'),
    ('Cancel the selection?', '¿Cancelar la selección?'),
    ('MIXED', 'MIXTO'),
    ('Times cleared:{CLEAR 5}{STR_VAR_1}', 'Superado:{CLEAR 5}{STR_VAR_1}'),
    ('.\\pThese include ', '.\\pEntre ellos: '),
    (' are inelegible', ' no pueden participar'),
    ('W/{COLOR RED}{SHADOW LIGHT_RED}{STR_VAR_1}{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}  STRAIGHT/{COLOR RED}{SHADOW LIGHT_RED}{STR_VAR_2}',
     'V/{COLOR RED}{SHADOW LIGHT_RED}{STR_VAR_1}{COLOR DARK_GRAY}{SHADOW LIGHT_GRAY}  SEGUIDAS/{COLOR RED}{SHADOW LIGHT_RED}{STR_VAR_2}'),
    ('EXIT', 'SALIR'),
    ('Friend', 'Amigo'),
    ('{STR_VAR_1}/{STR_VAR_2}\\nBALLS  {STR_VAR_3}', '{STR_VAR_1}/{STR_VAR_2}\\nBALLS  {STR_VAR_3}'),
    ('{CLEAR_TO 83}WIN{CLEAR_TO 128}LOSE{CLEAR_TO 176}DRAW', '{CLEAR_TO 83}VIC.{CLEAR_TO 128}DERR.{CLEAR_TO 176}EMP.'),
    ('Teach which {STR_VAR_3} to\\n{STR_VAR_1}?', '¿Qué {STR_VAR_3} quieres\\nenseñarle a {STR_VAR_1}?'),
    ('Teach {STR_VAR_2}?\\nThis will consume one {STR_VAR_3}.', '¿Enseñar {STR_VAR_2}?\\nSe gastará: {STR_VAR_3}.'),
    ('{STR_VAR_1} did not learn the\\nmove {STR_VAR_2}.', '{STR_VAR_1} no ha aprendido\\n{STR_VAR_2}.'),
    ('Stop trying to learn new\\nmoves for {STR_VAR_1}?', '¿Quieres que {STR_VAR_1} deje\\nde aprender movimientos nuevos?'),
    ('TYPE/', 'TIPO/'),
    ('GHOST', 'FANTASMA'),
    ('BOULDERBADGE', 'MEDALLA ROCA'), ('CASCADEBADGE', 'MEDALLA CASCADA'),
    ('THUNDERBADGE', 'MEDALLA TRUENO'), ('RAINBOWBADGE', 'MEDALLA ARCOÍRIS'),
    ('SOULBADGE', 'MEDALLA ALMA'), ('MARSHBADGE', 'MEDALLA PANTANO'),
    ('VOLCANOBADGE', 'MEDALLA VOLCÁN'), ('EARTHBADGE', 'MEDALLA TIERRA'),
    ('KANTO', 'Kanto'),
],
'src/data/script_menu.h': [
    ('GLASS CHAIR', 'SILLA CRISTAL'), ('GLASS DESK', 'MESA CRISTAL'),
    ('RECORD CORNER', 'Centro de récords'), ('BERRY CRUSH', 'Machacabayas'),
    ('Quit looking.', 'Dejar de mirar.'),
    ('SEVII ISLANDS', 'ARCHIPIÉLAGO SETE'),
    ('ONE ISLAND', 'ISLA PRIMA'), ('TWO ISLAND', 'ISLA SECUNDA'),
    ('THREE ISLAND', 'ISLA TERA'), ('FOUR ISLAND', 'ISLA QUARTA'),
    ('FIVE ISLAND', 'ISLA QUINTA'), ('SIX ISLAND', 'ISLA EXTA'),
    ('SEVEN ISLAND', 'ISLA INTA'), ('VERMILION', 'CARMÍN'),
    ('{FONT_SMALL} 50 COINS{CLEAR_TO 69}¥1,000', '{FONT_SMALL} 50 FICHAS{CLEAR_TO 69}¥1.000'),
    ('{FONT_SMALL}500 COINS{CLEAR_TO 64}¥10,000', '{FONT_SMALL}500 FICHAS{CLEAR_TO 64}¥10.000'),
    ('LINKED GAME PLAY', 'JUEGO CONECTADO'), ('DIRECT CORNER', 'SALA DIRECTA'),
    ('UNION ROOM', 'SALA UNIÓN'),
    ('2 TINYMUSHROOMS', '2 MINISETAS'), ('1 BIG MUSHROOM', '1 SETA GRANDE'),
    ('NO THANKS', 'NO, GRACIAS'),
    ('ABRA{CLEAR_TO 85}{FONT_SMALL} 180 COINS', 'Abra{CLEAR_TO 85}{FONT_SMALL} 180 FICHAS'),
    ('CLEFAIRY{CLEAR_TO 85}{FONT_SMALL} 500 COINS', 'Clefairy{CLEAR_TO 85}{FONT_SMALL} 500 FICHAS'),
    ('DRATINI{CLEAR_TO 75}{FONT_SMALL} 2,800 COINS', 'Dratini{CLEAR_TO 75}{FONT_SMALL} 2.800 FICHAS'),
    ('SCYTHER{CLEAR_TO 75}{FONT_SMALL} 5,500 COINS', 'Scyther{CLEAR_TO 75}{FONT_SMALL} 5.500 FICHAS'),
    ('PORYGON{CLEAR_TO 75}{FONT_SMALL} 9,999 COINS', 'Porygon{CLEAR_TO 75}{FONT_SMALL} 9.999 FICHAS'),
    ('ABRA{CLEAR_TO 85}{FONT_SMALL} 120 COINS', 'Abra{CLEAR_TO 85}{FONT_SMALL} 120 FICHAS'),
    ('CLEFAIRY{CLEAR_TO 85}{FONT_SMALL} 750 COINS', 'Clefairy{CLEAR_TO 85}{FONT_SMALL} 750 FICHAS'),
    ('PINSIR{CLEAR_TO 75}{FONT_SMALL} 2,500 COINS', 'Pinsir{CLEAR_TO 75}{FONT_SMALL} 2.500 FICHAS'),
    ('DRATINI{CLEAR_TO 75}{FONT_SMALL} 4,600 COINS', 'Dratini{CLEAR_TO 75}{FONT_SMALL} 4.600 FICHAS'),
    ('PORYGON{CLEAR_TO 75}{FONT_SMALL} 6,500 COINS', 'Porygon{CLEAR_TO 75}{FONT_SMALL} 6.500 FICHAS'),
    ('EEVEE', 'Eevee'), ('FLAREON', 'Flareon'), ('JOLTEON', 'Jolteon'), ('VAPOREON', 'Vaporeon'),
    ('COINS', 'FICHAS'), ('RECORD', 'RÉCORD'),
],
'src/roulette.c': [
    ('The minimum wager at this table\\nis {STR_VAR_1}. Do you want to play?', 'La apuesta mínima en esta mesa es\\nde {STR_VAR_1}. ¿Quieres jugar?'),
    ('You don\'t have enough COINS.', 'No tienes suficientes FICHAS.'),
    ('Special rate table right now!', '¡Ahora la mesa da premios especiales!'),
    ('Place your wager with the + Control\\nPad, then press the A Button.', 'Elige tu apuesta con la cruceta\\ny pulsa el Botón A.'),
    ('It\'s a hit!', '¡Acierto!'),
    ('Jackpot!', '¡Premio gordo!'),
    ('Nothing doing!', '¡Nada!'),
    ('You\'ve won {STR_VAR_1} COINS!', '¡Has ganado {STR_VAR_1} FICHAS!'),
    ('No COINS left…', 'No te quedan FICHAS…'),
    ('Keep playing?', '¿Sigues jugando?'),
    ('The ROULETTE board will be cleared.', 'Se va a limpiar el tablero\\nde la RULETA.'),
    ('Your COIN CASE is full!\\nCoins can be exchanged for prizes.', '¡Tu MONEDERO está lleno!\\nCambia las fichas por premios.'),
],
'src/mining_minigame.c': [
    ('Something pinged in the wall!\\n{STR_VAR_1} confirmed!', '¡Algo brilla en la pared!\\n¡Hay {STR_VAR_1}!'),
    ('Too bad!\\nYour Bag is full!', '¡Qué pena!\\n¡Tu mochila está llena!'),
    ('The wall collapsed!', '¡La pared se ha derrumbado!'),
    ('Everything was dug up!', '¡Lo has desenterrado todo!'),
    ('{STR_VAR_1}\\nwas obtained!', '¡Has obtenido\\n{STR_VAR_1}!'),
],
'src/berry_blender.c': [
    ('Starting up the BERRY BLENDER.\\pPlease select a BERRY from your BAG\\nto put in the BERRY BLENDER.\\p',
     'Poniendo en marcha el LICUABAYAS.\\pElige una BAYA de tu MOCHILA\\npara echarla en el LICUABAYAS.\\p'),
    ('Would you like to blend another BERRY?', '¿Quieres licuar otra BAYA?'),
    ('You\'ve run out of BERRIES for\\nblending in the BERRY BLENDER.\\p', 'Ya no te quedan BAYAS para\\nechar en el LICUABAYAS.\\p'),
    ('Your {POKEBLOCK} CASE is full.\\p', 'Tu TUBO {POKEBLOCK} está lleno.\\p'),
    (' has no BERRIES to put in\\nthe BERRY BLENDER.', ' no tiene BAYAS para echar\\nen el LICUABAYAS.'),
    ('\'s {POKEBLOCK} CASE is full.\\p', ': su TUBO {POKEBLOCK} está lleno.\\p'),
    ('RESULTS OF BLENDING', 'RESULTADO'),
    (' BERRY', ''),
    ('Time:', 'Tiempo:'), (' min. ', ' min '), (' sec.', ' s'),
    ('MAXIMUM SPEED', 'VELOCIDAD MÁXIMA'), (' RPM', ' RPM'),
    ('RANKING', 'CLASIFICACIÓN'),
    ('The level is ', 'El nivel es '), (', and the feel is ', ' y la suavidad es '),
    ('SAVING…\\nDON\'T TURN OFF THE POWER.', 'GUARDANDO…\\nNO APAGUES LA CONSOLA.'),
],
'src/data/union_room.h': [
    ('Awaiting communication\\nfrom another player.', 'Esperando la conexión\\ncon otro jugador.'),
    ('4 players\\nneeded.', 'Faltan 4\\njugadores.'),
    ('Communicating…\\nPlease wait.', 'Comunicando…\\nEspera un momento.'),
    ('{STR_VAR_1}: Want to do anything else?', '{STR_VAR_1}: ¿Quieres hacer algo más?'),
    ('TRAINERS wishing to make a trade\\nwill be listed.', 'Aparecerán los ENTRENADORES que\\nquieran hacer un intercambio.'),
    ('Please wait for other TRAINERS to\\ngather and get ready.', 'Espera a que los demás ENTRENADORES\\nse reúnan y estén listos.'),
],
'src/data/trade.h': [
    ('{BACKGROUND WHITE}{TEXT_COLORS DARK_GRAY LIGHT_GRAY WHITE}The trade has\\nbeen canceled.', '{BACKGROUND WHITE}{TEXT_COLORS DARK_GRAY LIGHT_GRAY WHITE}Se ha cancelado\\nel intercambio.'),
    ('{BACKGROUND WHITE}{TEXT_COLORS DARK_GRAY LIGHT_GRAY WHITE}Waiting for your friend\\nto finish…', '{BACKGROUND WHITE}{TEXT_COLORS DARK_GRAY LIGHT_GRAY WHITE}Esperando a que tu\\namigo termine…'),
],
'src/item_menu.c': [
    ('The {STR_VAR_1} can\'t be held\\nhere.', 'No se puede llevar\\n{STR_VAR_1} aquí.'),
    ('Deposit how many\\n{STR_VAR_1}?', '¿Cuántos\\n{STR_VAR_1}\\nquieres dejar?'),
    ('Deposited {STR_VAR_2}\\n{STR_VAR_1}.', 'Has guardado\\n{STR_VAR_1}\\n(x{STR_VAR_2}).'),
    ('There\'s no room to\\nstore items.', 'No queda sitio para\\nguardar objetos.'),
    ('Important items\\ncan\'t be stored in\\nthe PC!', '¡Los objetos clave\\nno se pueden guardar\\nen el PC!'),
    ('There\'s nothing to sort!', '¡No hay nada que ordenar!'),
    ('Name', 'Nombre'), ('Type', 'Tipo'), ('Amount', 'Cantidad'), ('Index', 'Número'),
    ('Sort items how?', '¿Cómo quieres ordenar?'),
    ('Items sorted by {STR_VAR_1}!', '¡Objetos ordenados por {STR_VAR_1}!'),
    ('name', 'nombre'), ('type', 'tipo'), ('amount', 'cantidad'), ('index', 'número'),
],
'src/party_menu.c': [
    ('Would you like to change {STR_VAR_1}\'s\\nability to {STR_VAR_2}?', '¿Quieres cambiar la habilidad\\nde {STR_VAR_1} por {STR_VAR_2}?'),
    ('{STR_VAR_1}\'s ability became\\n{STR_VAR_2}!{PAUSE_UNTIL_PRESS}', '¡La habilidad de {STR_VAR_1}\\nahora es {STR_VAR_2}!{PAUSE_UNTIL_PRESS}'),
    ('Cannot send a mon that doesn\'t\\nbelong to you to the box.{PAUSE_UNTIL_PRESS}', 'No puedes enviar a la caja un\\nPokémon que no es tuyo.{PAUSE_UNTIL_PRESS}'),
    ('It might affect {STR_VAR_1}\'s stats.\\nAre you sure you want to use it?', 'Puede afectar a las características\\nde {STR_VAR_1}. ¿Seguro que quieres usarlo?'),
    ('{STR_VAR_1}\'s stats may have changed due\\nto the effects of the {STR_VAR_2}!{PAUSE_UNTIL_PRESS}', '¡Las características de {STR_VAR_1}\\npueden haber cambiado por: {STR_VAR_2}!{PAUSE_UNTIL_PRESS}'),
    ('{STR_VAR_1}\'s Dynamax Level\\nincreased by 1!{PAUSE_UNTIL_PRESS}', '¡El nivel Dinamax de {STR_VAR_1}\\nha subido 1 punto!{PAUSE_UNTIL_PRESS}'),
    ('{STR_VAR_1}\'s {STR_VAR_2}\\lwere swapped!{PAUSE_UNTIL_PRESS}', '¡Se han intercambiado {STR_VAR_2}\\lde {STR_VAR_1}!{PAUSE_UNTIL_PRESS}'),
],
'src/pokeblock_feed.c': [
    ('{STR_VAR_1} ate the\\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}', '{STR_VAR_1} se ha comido\\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}'),
    ('{STR_VAR_1} happily ate the\\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}', '{STR_VAR_1} se ha comido\\n{STR_VAR_2} encantado.{PAUSE_UNTIL_PRESS}'),
    ('{STR_VAR_1} disdainfully ate the\\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}', '{STR_VAR_1} se ha comido\\n{STR_VAR_2} con desgana.{PAUSE_UNTIL_PRESS}'),
],
'src/pokeblock.c': [
    ('The {STR_VAR_1}\\nwas thrown away.', 'Has tirado\\n{STR_VAR_1}.'),
],
'src/pokemon_storage_system.c': [
    ('Your party is full!', '¡Tu equipo está completo!'),
],
'src/pokenav_match_call_list.c': [
    ('A call can\'t be made from here.', 'No se puede llamar desde aquí.'),
],
'src/pokedex_area_screen.c': [
    ('AREA UNKNOWN', 'ZONA DESCONOCIDA'),
],
'src/battle_z_move.c': [
    ('Reset Lowered Stats', 'Restaura caract. bajadas'),
    ('+ All Stats', '+ Todas las caract.'),
    ('++ All Stats', '++ Todas las caract.'),
    ('+ Critical Hit Chance', '+ Prob. de crítico'),
    ('Recover HP', 'Recupera PS'),
    ('Heal Replacement HP', 'Cura PS del relevo'),
    ('Power: ', 'Potencia: '),
    ('No Additional Effect', 'Sin efecto adicional'),
],
'src/map_name_popup.c': [
    ('PYRAMID FLOOR %d' % i, 'PIRÁMIDE NIVEL %d' % i) for i in range(1, 8)
] + [('PYRAMID', 'PIRÁMIDE'), ('CELADON DEPT.', 'CENTRO COMERCIAL AZULONA')],
'src/mystery_event_msg.c': [
    ('A new adversary has arrived in the\\nBATTLE TOWER.', 'Ha llegado un nuevo rival\\na la TORRE BATALLA.'),
],
}
# moves_info.h: gNotDoneYetDescription (literal partido en dos líneas) se tradujo a mano.

# --- Ramas #if alternativas (descripciones) ---
TRAD['src/data/abilities.h'] = [
    ("Accuracy can't be lowered.", 'Evita que baje precisión.'),
    ('Ups Sp. Atk with Minus.', 'Mejora con habilidad Menos.'),
    ('Ups Sp. Atk with Plus.', 'Mejora con habilidad Más.'),
    ('Plus or Minus ups Sp. Atk.', 'Sube At. Esp. con Más/Menos.'),
]
TRAD['src/data/moves_info.h'] = [
    ('Prevents the foe from using\\n', 'Impide al rival usar su\\n'),
    ('its last move for 1-7 turns.', 'último mov. de 1 a 7 turnos.'),
    ('its last move for 2-5 turns.', 'último mov. de 2 a 5 turnos.'),
    ('its last move for 4-7 turns.', 'último mov. de 4 a 7 turnos.'),
    ('its last move for 4 turns.', 'último mov. durante 4 turnos.'),
    ('Charges the foe with speed\\n', 'Carga rápida para subir\\n'),
    ('to climb waterfalls.', 'cascadas.'),
    ('Searches out weak spots,\\n', 'Busca puntos débiles y\\n'),
    ('then strikes the next turn.', 'ataca en el turno siguiente.'),
    ('The foe is hit with a\\n', 'Golpea al rival con un\\n'),
    ('rhythmic punch.', 'puñetazo rítmico.'),
    ('Hits the foes with an\\n', 'Lanza una avalancha de\\n'),
    ('avalanche of boulders.', 'pedruscos a los rivales.'),
    ('A triangular field of energy\\n', 'Crea y dispara un campo\\n'),
    ('is created and launched.', 'de energía triangular.'),
    ('Spins the body at high\\n', 'Gira a gran velocidad\\n'),
    ('speed to remove traps.', 'para quitar trampas.'),
    ("Ups the user's next move if\\n", 'Potencia el próximo ataque\\n'),
    ('Electric. Also raises Sp. Def.', 'eléctrico y sube la Def. Esp.'),
    ('Charges power to boost the\\n', 'Recarga energía y sube el\\n'),
    ('Electric move used next turn.', 'ataque eléctrico posterior.'),
    ('Super effective on Water-\\n', 'Supereficaz contra el\\n'),
    ('types.', 'tipo Agua.'),
]
TRAD['src/data/items.h'] = [
    ('It appears to be\\n', 'Parece que no\\n'),
    ('unsuitable for\\n', 'sirve para esta\\n'),
    ('the soil.', 'tierra.'),
    ('A held item that\\n', 'Objeto que, si se\\n'),
    ('slightly boosts\\n', 'lleva, potencia algo\\n'),
    ('Water-type moves.', 'ataques tipo AGUA.'),
    ('gets Exp. Points\\n', 'lleva, gana Exp.\\n'),
    ('from battles.', 'en los combates.'),
    ('restores 30 HP in\\n', 'lleva, cura 30 PS\\n'),
    ('battle.', 'en combate.'),
    ('A hold item that\\n', 'Objeto que, si se\\n'),
    ('slightly cuts the\\n', 'lleva, baja algo la\\n'),
    ("foe's accuracy.", 'precisión del rival.'),
    ('Extends a\\n', 'Alarga la duración\\n'),
    ('snowstorm when the\\n', 'de la nevada que\\n'),
    ('Extends hail or\\n', 'Alarga el granizo\\n'),
    ('snow when the\\n', 'o la nevada que\\n'),
    ('holder summons it.', 'invoque el portador.'),
]
TRAD['src/data/contest_moves.h'] = [
    ('Quite the appealing move.', 'Resulta muy llamativo.'),
    ('Makes audience expect\\nlittle of other contestants.', 'El público espera poco\\nde los demás participantes.'),
    ('Effectiveness varies\\ndepending on when it is used.', 'Su efecto varía según\\nel momento en que se use.'),
    ('Causes the user to move\\nearlier on the next turn.', 'El usuario actuará antes\\nen el siguiente turno.'),
    ('Causes the user to move\\nlater on the next turn.', 'El usuario actuará después\\nen el siguiente turno.'),
]
TRAD['src/pokenav_list.c'] = [
    ("TRAINER'S POKéMON", 'POKéMON DEL ENTRENADOR'),
    ('SELF-INTRODUCTION', 'PRESENTACIÓN'),
]
TRAD['src/pokenav_match_call_data.c'] = [('RAD NEIGHBOR', 'VECINO GENIAL')]
TRAD['src/battle_message.c'] = [
    ('{PALETTE 5}{COLOR_HIGHLIGHT_SHADOW 13 14 15}BALL{CLEAR_TO 56}BAIT\\nROCK{CLEAR_TO 56}RUN',
     '{PALETTE 5}{COLOR_HIGHLIGHT_SHADOW 13 14 15}BALL{CLEAR_TO 56}CEBO\\nROCA{CLEAR_TO 56}HUIR'),
    ('The old man', 'El anciano'),
]

# Cadenas de una sola palabra que la expansión movió a otras variables
# (GVX las tiene traducidas con otro nombre; se emparejan por el texto).
TRAD.setdefault('src/tv.c', []).extend([
    ('Good', 'bueno'), ('Bad', 'malo'), ('SLOTS', 'Tragaperras'), ('jackpot', 'bote'),
])
TRAD.setdefault('src/pokemon_storage_system.c', []).extend([('BOX', 'CAJA'), ('GIVE', 'DAR')])
TRAD.setdefault('src/mail.c', []).extend([('From ', 'De ')])
TRAD.setdefault('src/player_pc.c', []).extend([('MAILBOX', 'Buzón')])
TRAD.setdefault('src/data/party_menu.h', []).extend([('TRADE', 'Intercamb.')])
TRAD.setdefault('src/data/script_menu.h', []).extend([
    ('EGGS', 'Huevos'), ('VICTORIES', 'Victorias'), ('OPPONENT', 'Ver al rival'),
    ('RETIRE', 'Retirada'), ('BLACK', 'Negro'), ('PINK', 'Rosa'), ('SEPIA', 'Sepia'),
])
TRAD.setdefault('src/script_menu.c', []).extend([('OTHER', 'Otro')])
TRAD.setdefault('src/option_menu.c', []).extend([('OPTION', 'OPCIONES')])
TRAD.setdefault('src/use_pokeblock.c', []).extend([('NATURE/', 'NATUR./')])
TRAD.setdefault('src/pokenav_ribbons_summary.c', []).extend([('RIBBONS {DYNAMIC 0}', 'CINTAS {DYNAMIC 0}')])
TRAD.setdefault('src/field_region_map.c', []).extend([('{R_BUTTON} FLY', '{R_BUTTON} VOLAR')])
TRAD.setdefault('src/battle_message.c', []).extend([
    ('Left: $', 'Tienes: $'),
    ('{BACKGROUND TRANSPARENT}{ACCENT TRANSPARENT}Win', '{BACKGROUND TRANSPARENT}{ACCENT TRANSPARENT}Victoria'),
    ('{BACKGROUND TRANSPARENT}{ACCENT TRANSPARENT}Loss', '{BACKGROUND TRANSPARENT}{ACCENT TRANSPARENT}Derrota'),
    ('{BACKGROUND TRANSPARENT}{ACCENT TRANSPARENT}Draw', '{BACKGROUND TRANSPARENT}{ACCENT TRANSPARENT}Empate'),
])
TRAD.setdefault('src/pokedex_area_screen.c', []).extend([
    ('{DPAD_UPDOWN} MORNING', '{DPAD_UPDOWN} MAÑANA'), ('{DPAD_UPDOWN} DAY', '{DPAD_UPDOWN} DÍA'),
    ('{DPAD_UPDOWN} EVENING', '{DPAD_UPDOWN} TARDE'), ('{DPAD_UPDOWN} NIGHT', '{DPAD_UPDOWN} NOCHE'),
])
TRAD.setdefault('src/pokedex.c', []).extend([
    ('RED', 'Rojo'), ('BLUE', 'Azul'), ('YELLOW', 'Amarillo'), ('GREEN', 'Verde'),
    ('BLACK', 'Negro'), ('BROWN', 'Marrón'), ('PURPLE', 'Morado'), ('GRAY', 'Gris'),
    ('WHITE', 'Blanco'), ('PINK', 'Rosa'), ('NONE', 'Ninguno'),
])
TRAD.setdefault('src/contest.c', []).extend([
    ('COOL', 'CARISMA'), ('BEAUTY', 'BELLEZA'), ('CUTE', 'DULZURA'), ('SMART', 'INGENIO'),
    ('TOUGH', 'DUREZA'), ('beauty', 'belleza'), ('smartness', 'ingenio'),
    ('Mov INTELIGENCIA', 'Mov INGENIO'),
    ('shyness', 'timidez'), ('anxiety', 'ansiedad'), ('fear', 'miedo'),
])
TRAD.setdefault('src/pokemon_summary_screen.c', []).extend([
    ('NONE', 'No tiene'), ('IVs', 'IV'), ('EVs', 'EV'), ('STATS', 'CARACT.'), ('RENAME', 'MOTE'),
])
TRAD.setdefault('src/bxpy.c', []).extend([('NONE', 'No tiene'), ('Unknown', 'Desconocido')])
TRAD.setdefault('src/bxpy_interface.c', []).extend([
    ('Select {STR_VAR_1} Pokemon.', 'Elige {STR_VAR_1} Pokémon.'),
    (' {A_BUTTON} Select', ' {A_BUTTON} Elegir'), (' {A_BUTTON} Summary', ' {A_BUTTON} Datos'),
    (' {SELECT_BUTTON} See Partners', ' {SELECT_BUTTON} Ver compañero'),
    (' {SELECT_BUTTON} See {PLAYER}', ' {SELECT_BUTTON} Ver a {PLAYER}'),
])
TRAD.setdefault('src/data/speaker_names.h', []).extend([('MOM', 'MAMÁ')])
