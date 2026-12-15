#!/usr/bin/env python3
"""Genera data/scripts/rival_poler.inc (escenas, marcador y diálogos de POLER).

Los combates contra POLER se pueden perder (trainerbattle_earlyrival con
curación): la historia sigue igual y se lleva un marcador en
VAR_POLER_PLAYER_WINS / VAR_POLER_RIVAL_WINS. Los diálogos dependen de ese
marcador: antes de cada combate (vas ganando / empate / va ganando él),
después (has ganado / has perdido) y en el combate final (quién ganó más).

Uso: python3 tools/poler/generar_rival.py   (desde la raíz del repo)
"""
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
MOV = os.path.join(AQUI, 'movimientos.inc')
SALIDA = 'data/scripts/rival_poler.inc'

# (nombre, LOCALID, dirección hacia la que mira el jugador, estado al terminar)
ESCENAS = [
    ('Rustboro', 'RUSTBORO', 'Down', 2),
    ('Dewford', 'DEWFORD', 'Right', 4),
    ('Mauville', 'MAUVILLE', 'Down', 6),
    ('Lavaridge', 'LAVARIDGE', 'Down', 8),
    ('Petalburg', 'PETALBURG', 'Down', 10),
    ('Fortree', 'FORTREE', 'Right', 12),
    ('Mossdeep', 'MOSSDEEP', 'Left', 14),
    ('Sootopolis', 'SOOTOPOLIS', 'Down', 16),
    ('VictoryRoad', 'VICTORY_ROAD', 'Right', 18),
]

# ---------------------------------------------------------------------------
# Textos. Cada entrada es una lista de párrafos; cada párrafo, una lista de
# líneas (la 1.ª va tras \n, las demás tras \l).
# ---------------------------------------------------------------------------
T = {}

# --- Marcador (a partir del 3.er combate) -----------------------------------
T['Record_PlayerSweep'] = [
    ['Llevamos {STR_VAR_3} combates y aún', 'no te he ganado ninguno.'],
    ['...Eso se acaba hoy.'],
]
T['Record_PlayerAhead'] = [
    ['Marcador: tú {STR_VAR_1}, yo {STR_VAR_2}.', 'Vas por delante... de momento.'],
]
T['Record_Tie'] = [
    ['Marcador: tú {STR_VAR_1}, yo {STR_VAR_2}.', '¡Empate! Este combate desempata.'],
]
T['Record_RivalAhead'] = [
    ['Marcador: tú {STR_VAR_1}, yo {STR_VAR_2}.', '¡Voy ganando yo!'],
]
T['Record_RivalSweep'] = [
    ['{STR_VAR_3} combates, {STR_VAR_3} victorias', 'mías. ¿Vas a dejar que siga así?'],
]

# --- Férrica (1.er combate) -------------------------------------------------
T['Rustboro_Intro'] = [
    ['???: ¡Eh, tú! Sí, tú. Acabas de salir', 'del gimnasio, ¿no?'],
    ['¡Así que también has vencido a', 'PETRA! Yo lo hice ayer.'],
    ['¿Mi nombre? Eso da igual...', 'Por ahora.'],
    ['¿Ves a mi BELDUM? Es variocolor.', 'Me lo regaló alguien muy fuerte.'],
    ['¡Veamos si estás a mi altura!'],
]
T['Rustboro_Defeat'] = [['¡Vaya! No esperaba perder', 'tan pronto.']]
T['Rustboro_Win'] = [['¡Ja! Aún te queda camino.']]
T['Rustboro_AfterWon'] = [
    ['???: Tienes talento, lo admito.'],
    ['...Oye, ¿has visto a esos tipos', 'con pañuelos azules cerca de', 'DEVON? Me dan mala espina.'],
    ['¡La próxima vez no perderé!'],
]
T['Rustboro_AfterLost'] = [
    ['???: No te desanimes. BELDUM y yo', 'llevamos mucho entrenando.'],
    ['...Oye, ¿has visto a esos tipos', 'con pañuelos azules cerca de', 'DEVON? Me dan mala espina.'],
    ['Entrena un poco más y búscame.', '¡Te estaré esperando!'],
]

# --- Azuliza (2.º) ----------------------------------------------------------
T['Dewford_Intro'] = [
    ['???: ¡Te encontré! Sabía que vendrías', 'a por la medalla de MARCIAL.'],
    ['Por cierto, te llamas {PLAYER},', '¿verdad? Me lo dijo el guía.'],
    ['¡Mira! Mi BELDUM evolucionó en', 'METANG antes de lo normal.'],
    ['Dicen que nunca se había visto', 'nada igual.'],
]
T['Dewford_Ahead'] = [
    ['En FÉRRICA me ganaste, pero con', 'METANG será distinto. ¡Revancha!'],
]
T['Dewford_Behind'] = [
    ['En FÉRRICA te gané yo. ¿Has', 'entrenado algo desde entonces?'],
    ['¡Demuéstramelo!'],
]
T['Dewford_Defeat'] = [['Ni siquiera con METANG...', '¡Grr!']]
T['Dewford_Win'] = [['¡METANG es imparable!']]
T['Dewford_AfterWon'] = [
    ['???: Busco a un entrenador que viaja', 'por HOENN buscando piedras raras.'],
    ['Pelo plateado, traje elegante...', 'Si lo ves, dile que voy a por él.'],
    ['¡Hasta la próxima, {PLAYER}!'],
]
T['Dewford_AfterLost'] = [
    ['???: Busco a un entrenador que viaja', 'por HOENN buscando piedras raras.'],
    ['Pelo plateado, traje elegante...', 'Él sí que sería un rival a mi', 'altura.'],
    ['No te lo tomes a mal, {PLAYER}.', '¡Hasta la próxima!'],
]

# --- Malvalona (3.º) --------------------------------------------------------
T['Mauville_Intro'] = [
    ['???: ¡{PLAYER}! Te he visto ganarle', 'a ERICO. ¡Impresionante!'],
    ['¿Te has enterado? El EQUIPO AQUA', 'y el EQUIPO MAGMA se pelearon', 'en el MUSEO OCEÁNICO.'],
    ['Si me los cruzo, les daré una', 'lección. Pero antes...'],
]
T['Mauville_Ahead'] = [['¡Hoy me toca ganar a mí!', '¡Calentemos con un combate!']]
T['Mauville_Tie'] = [['¡Calentemos con un combate!']]
T['Mauville_Behind'] = [
    ['¿Quieres recortar distancias?', '¡Inténtalo!'],
]
T['Mauville_Defeat'] = [['¿Cómo lo haces?']]
T['Mauville_Win'] = [['¡Buen calentamiento!']]
T['Mauville_AfterWon'] = [
    ['???: Me voy al desierto de la', 'RUTA 111. Dicen que allí', 'entrenan los mejores.'],
    ['¡La próxima vez no te será', 'tan fácil!'],
]
T['Mauville_AfterLost'] = [
    ['???: Me voy al desierto de la', 'RUTA 111. Dicen que allí', 'entrenan los mejores.'],
    ['Tú deberías hacer lo mismo.', '¡No te quedes atrás!'],
]

# --- Lavacalda (4.º) --------------------------------------------------------
T['Lavaridge_Intro'] = [
    ['???: ¡{PLAYER}! Me han contado que', 'frenaste al EQUIPO MAGMA en el', 'MONTE CENIZO.'],
    ['...Yo también subí. Pero llegué', 'tarde.'],
    ['No volverá a pasar. He entrenado', 'sin descanso.'],
]
T['Lavaridge_Ahead'] = [
    ['¡Demuéstrame que sigues siendo', 'más fuerte que yo!'],
]
T['Lavaridge_Tie'] = [['¡Veamos quién de los dos ha', 'entrenado más!']]
T['Lavaridge_Behind'] = [
    ['Aunque, por lo que veo, el que', 'tiene que entrenar eres tú.'],
    ['¡En guardia!'],
]
T['Lavaridge_Defeat'] = [['Ugh... ¡Un paso por detrás!']]
T['Lavaridge_Win'] = [['¡El entrenamiento da sus frutos!']]
T['Lavaridge_AfterWon'] = [
    ['???: Siguiente parada: CIUDAD', 'PETALIA. El líder es tu padre,', '¿verdad?'],
    ['¡Suerte! La vas a necesitar.'],
]
T['Lavaridge_AfterLost'] = [
    ['???: Siguiente parada: CIUDAD', 'PETALIA. El líder es tu padre,', '¿verdad?'],
    ['Si no puedes conmigo, con él lo', 'vas a tener difícil. ¡Ánimo!'],
]

# --- Petalia (5.º) ----------------------------------------------------------
T['Petalburg_Intro'] = [
    ['???: ¡Has vencido a tu propio padre!', 'Eso sí que es fuerza.'],
    ['¿Y sabes qué? ¡Mi METANG acaba', 'de evolucionar!'],
    ['¡Un METAGROSS variocolor a estos', 'niveles! Ni quien me lo regaló', 'se lo creería.'],
]
T['Petalburg_Ahead'] = [['¡Ahora sí que voy a ganarte!']]
T['Petalburg_Tie'] = [['¡Con él voy a ponerme por', 'delante en el marcador!']]
T['Petalburg_Behind'] = [['Si ya te costaba antes...', '¡prepárate!']]
T['Petalburg_Defeat'] = [['Ni con METAGROSS...']]
T['Petalburg_Win'] = [['¡METAGROSS, eres el mejor!']]
T['Petalburg_AfterWon'] = [
    ['???: Tengo que entender por qué', 'pierdo contra ti.'],
    ['¡Nos vemos en el camino,', '{PLAYER}!'],
]
T['Petalburg_AfterLost'] = [
    ['???: Tu padre estaría orgulloso de', 'ti... pero hoy gano yo.'],
    ['¡Nos vemos en el camino,', '{PLAYER}!'],
]

# --- Arborada (6.º) ---------------------------------------------------------
T['Fortree_Intro'] = [
    ['???: ¡Por fin te alcanzo!'],
    ['¿Supiste lo del INSTITUTO', 'METEOROLÓGICO? El EQUIPO AQUA', 'lo asaltó.'],
    ['¿Qué buscarán esos dos equipos?', 'No me gusta nada...'],
]
T['Fortree_Ahead'] = [['¡Pero lo primero es lo primero!', 'Hoy recorto distancias. ¡Combate!']]
T['Fortree_Tie'] = [['¡Pero lo primero es lo primero!', '¡Combate!']]
T['Fortree_Behind'] = [['¡Pero lo primero es lo primero!', 'A ver si hoy me plantas cara.']]
T['Fortree_Defeat'] = [['¡Increíble!']]
T['Fortree_Win'] = [['¡Así se hace, METAGROSS!']]
T['Fortree_AfterWon'] = [
    ['???: Dicen que el EQUIPO AQUA va', 'hacia el MONTE PÍRICO.'],
    ['Ten cuidado, {PLAYER}.'],
]
T['Fortree_AfterLost'] = [
    ['???: Dicen que el EQUIPO AQUA va', 'hacia el MONTE PÍRICO.'],
    ['Si te los encuentras, no pierdas', 'como hoy. Ten cuidado, {PLAYER}.'],
]

# --- Algaria (7.º) ----------------------------------------------------------
T['Mossdeep_Intro'] = [
    ['???: ¡Te doy la bienvenida a CIUDAD', 'ALGARIA, mi ciudad natal!'],
    ['Aquí creció mi mejor amigo,', 'ADRIAN. Él me animó a hacerme', 'entrenador.'],
    ['Y antes de irse lejos me regaló', 'a BELDUM. ¡Se lo debo todo!'],
]
T['Mossdeep_Ahead'] = [
    ['¡Quiero que ADRIAN se entere de', 'cuánto hemos crecido! Y de que', 'por fin te gano.'],
    ['¡En guardia!'],
]
T['Mossdeep_Tie'] = [
    ['¡Quiero que ADRIAN se entere de', 'cuánto hemos crecido!'],
    ['¡En guardia!'],
]
T['Mossdeep_Behind'] = [
    ['¡Quiero que ADRIAN se entere de', 'cómo vuelvo a ganarte en mi', 'ciudad!'],
    ['¡En guardia!'],
]
T['Mossdeep_Defeat'] = [['ADRIAN... algún día te', 'alcanzaré. Y a ti también.']]
T['Mossdeep_Win'] = [['¡En casa no pierdo!']]
T['Mossdeep_AfterWon'] = [
    ['???: Oye, el EQUIPO MAGMA anda por', 'la isla. Creo que van a por el', 'CENTRO ESPACIAL.'],
    ['¡Si pasa algo, ahí estaré!'],
]
T['Mossdeep_AfterLost'] = [
    ['???: ¡Ojalá ADRIAN lo hubiera', 'visto!'],
    ['Oye, el EQUIPO MAGMA anda por', 'la isla. Creo que van a por el', 'CENTRO ESPACIAL.'],
    ['¡Si pasa algo, ahí estaré!'],
]

# --- Arrecípolis (8.º) ------------------------------------------------------
T['Sootopolis_Intro'] = [
    ['???: ¡{PLAYER}! Lo de GROUDON y', 'KYOGRE... ¡Lo vi todo desde', 'lo alto del cráter!'],
    ['Y ahora, ¡ocho medallas los dos!'],
]
T['Sootopolis_Ahead'] = [
    ['Me has ganado más veces, pero', 'este es el combate que cuenta.'],
    ['¡Nuestro combate más importante', 'hasta ahora!'],
]
T['Sootopolis_Tie'] = [
    ['Empatados y con ocho medallas...', '¡Nuestro combate más importante', 'hasta ahora!'],
]
T['Sootopolis_Behind'] = [
    ['Voy por delante, y no pienso', 'soltar la ventaja.'],
    ['¡Nuestro combate más importante', 'hasta ahora!'],
]
T['Sootopolis_Defeat'] = [['...Has ganado.']]
T['Sootopolis_Win'] = [['¡Sí! ¡Este era el importante!']]
T['Sootopolis_AfterWon'] = [
    ['???: ¡Nos vemos en la CALLE VICTORIA!'],
    ['Allí te contaré algo que te he', 'estado ocultando...'],
]
T['Sootopolis_AfterLost'] = [
    ['???: ¡Nos vemos en la CALLE VICTORIA!'],
    ['Allí te contaré algo que te he', 'estado ocultando... si llegas.'],
]

# --- Calle Victoria (9.º) ---------------------------------------------------
T['VictoryRoad_Intro'] = [
    ['POLER: ¡{PLAYER}! Te estaba esperando.'],
    ['¿Recuerdas que nunca te dije', 'mi nombre?'],
    ['Quería ganármelo antes de', 'decírtelo... pero ya no puedo', 'esperar más.'],
    ['Me llamo POLER. Y este es nuestro', 'último combate antes de la LIGA.'],
]
T['VictoryRoad_Ahead'] = [
    ['Me has ganado más veces que yo', 'a ti. Lo sé.'],
    ['¡Pero hoy no! ¡Con todo, {PLAYER}!'],
]
T['VictoryRoad_Tie'] = [
    ['Vamos empatados. Quien gane', 'hoy llega a la LIGA por delante.'],
    ['¡Con todo, {PLAYER}!'],
]
T['VictoryRoad_Behind'] = [
    ['Te he ganado más veces que tú', 'a mí. Pero no me fío.'],
    ['¡Con todo, {PLAYER}!'],
]
T['VictoryRoad_Defeat'] = [['Ja... ja. Eres increíble,', '{PLAYER}.']]
T['VictoryRoad_Win'] = [['¡POLER no se rinde nunca!']]
T['VictoryRoad_AfterWon'] = [
    ['POLER: Ve. La LIGA te espera.'],
    ['Yo volveré a ALGARIA a entrenar.', 'Cuando ganes la LIGA...', 'búscame allí.'],
]
T['VictoryRoad_AfterLost'] = [
    ['POLER: La LIGA te espera igual.', 'Que yo te gane no te quita', 'el sitio.'],
    ['Yo volveré a ALGARIA a entrenar.', 'Cuando ganes la LIGA...', 'búscame allí.'],
]

# --- Postgame: el último combate -------------------------------------------
T['Postgame_Intro'] = [
    ['POLER: ¡{PLAYER}! ¡Has ganado la LIGA!'],
    ['Te dije que me buscaras aquí.', 'Y has venido.'],
]
T['Postgame_PlayerSweep'] = [
    ['Nueve combates. Nueve derrotas.', 'Ni una sola vez te he ganado.'],
    ['Pero cada derrota me ha hecho', 'más fuerte. Este es el último...', '¡y es mío!'],
]
T['Postgame_PlayerAhead'] = [
    ['Marcador: tú {STR_VAR_1}, yo {STR_VAR_2}.', 'Me has ganado más veces, sí.'],
    ['Pero este es nuestro último', 'combate. ¡Quiero ganarlo!'],
]
T['Postgame_RivalAhead'] = [
    ['Marcador: tú {STR_VAR_1}, yo {STR_VAR_2}.', 'Te he ganado más veces que tú', 'a mí.'],
    ['Y aun así has llegado a', 'CAMPEÓN... Eso no me lo esperaba.'],
    ['¡Demuéstrame que lo mereces!'],
]
T['Postgame_RivalSweep'] = [
    ['Nueve combates y nunca me has', 'ganado... y aun así eres CAMPEÓN.'],
    ['No lo entiendo. ¡Demuéstrame', 'por qué!'],
]
T['Postgame_Defeat'] = [['Gracias, {PLAYER}. Ha sido el', 'mejor combate de mi vida.']]
T['Postgame_Win'] = [['¡Gané al CAMPEÓN! ¡Gané!']]

# Final según el marcador definitivo (10 combates)
T['Final_PlayerMore'] = [
    ['POLER: Marcador final: tú {STR_VAR_1},', 'yo {STR_VAR_2}.'],
    ['Me has ganado más veces. Eres', 'mejor entrenador que yo, y lo', 'acepto.'],
    ['Pero no pienso rendirme. Seguiré', 'entrenando con METAGROSS.'],
    ['Por cierto: si vas a KANTO,', 'busca a ADRIAN. Es el CAMPEÓN', 'de allí... y mi mejor amigo.'],
    ['El día que te supere, serás el', 'primero en saberlo. ¡Hasta', 'entonces, {PLAYER}!'],
]
T['Final_Tie'] = [
    ['POLER: Marcador final: tú {STR_VAR_1},', 'yo {STR_VAR_2}. ¡Empate!'],
    ['Ja, ja... Después de tantos', 'combates, ni tú ni yo.'],
    ['Supongo que eso nos convierte', 'en rivales de verdad.'],
    ['Por cierto: si vas a KANTO,', 'busca a ADRIAN. Es el CAMPEÓN', 'de allí... y mi mejor amigo.'],
    ['¡El desempate lo jugaremos algún', 'día! ¡Hasta entonces, {PLAYER}!'],
]
T['Final_RivalMore'] = [
    ['POLER: Marcador final: tú {STR_VAR_1},', 'yo {STR_VAR_2}.'],
    ['Te he ganado más veces que tú a', 'mí... pero el CAMPEÓN eres tú.'],
    ['Y eso me dice que el título no', 'lo es todo. Ni ganar tampoco.'],
    ['Iré a la LIGA y ganaré el título', 'yo también. Entonces sabremos', 'quién es el mejor.'],
    ['Por cierto: si vas a KANTO,', 'busca a ADRIAN. Es el CAMPEÓN', 'de allí... y mi mejor amigo.'],
    ['¡Hasta entonces, {PLAYER}!'],
]


def texto(nombre):
    out = [f'Poler_Text_{nombre}:']
    pars = T[nombre]
    for pi, par in enumerate(pars):
        for li, linea in enumerate(par):
            ultima_linea = li == len(par) - 1
            if ultima_linea:
                fin = '$' if pi == len(pars) - 1 else '\\p'
            else:
                fin = '\\n' if li == 0 else '\\l'
            out.append(f'\t.string "{linea}{fin}"')
    return '\n'.join(out) + '\n'


def escena(nombre, lid, cara, estado, n):
    s = f'''Poler_EventScript_{nombre}::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_{lid}
	playbgm MUS_ENCOUNTER_POLER, TRUE
	applymovement LOCALID_POLER_{lid}, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_{lid}, Poler_Movement_{lid}_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFaster{cara}
	waitmovement 0
	msgbox Poler_Text_{nombre}_Intro, MSGBOX_DEFAULT
'''
    if n == 2:
        s += f'''	call Poler_EventScript_GetRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_{nombre}_Ahead
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_{nombre}_Behind
'''
    elif n > 2:
        s += f'''	call Poler_EventScript_SayRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_{nombre}_Ahead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_{nombre}_Tie
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_{nombre}_Behind
'''
    s += f'''	trainerbattle_earlyrival TRAINER_POLER_{lid}, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_{nombre}_Defeat, Poler_Text_{nombre}_Win
	call Poler_EventScript_CountResult
	call_if_eq VAR_RESULT, FALSE, Poler_EventScript_{nombre}_AfterWon
	call_if_eq VAR_RESULT, TRUE, Poler_EventScript_{nombre}_AfterLost
	closemessage
	applymovement LOCALID_POLER_{lid}, Poler_Movement_{lid}_Leave
	waitmovement 0
	removeobject LOCALID_POLER_{lid}
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, {estado}
	fadedefaultbgm
	releaseall
	end

'''
    subs = ['AfterWon', 'AfterLost']
    if n >= 2:
        subs = ['Ahead', 'Behind'] + subs
    if n > 2:
        subs.insert(1, 'Tie')
    for sub in subs:
        s += f'''Poler_EventScript_{nombre}_{sub}:
	msgbox Poler_Text_{nombre}_{sub}, MSGBOX_DEFAULT
	return

'''
    return s


CABECERA = '''@ ============================================================
@ Rival recurrente POLER  (GENERADO por tools/poler/generar_rival.py)
@ VAR_POLER_STATE: 2k-1 = escena pendiente tras la medalla k, 2k = hecha.
@ 16 -> Calle Victoria pendiente (trigger en CIUDAD COLOSALIA) -> 18
@ 18 + juego terminado -> aparece en CIUDAD ALGARIA -> 20
@ Los combates se pueden perder: el equipo se cura y la historia sigue.
@ Marcador: VAR_POLER_PLAYER_WINS / VAR_POLER_RIVAL_WINS.
@ ============================================================

	.set POLER_RECORD_PLAYER_SWEEP, 0  @ el jugador ha ganado todos
	.set POLER_RECORD_PLAYER_AHEAD, 1  @ el jugador va ganando
	.set POLER_RECORD_TIE,          2
	.set POLER_RECORD_RIVAL_AHEAD,  3  @ POLER va ganando
	.set POLER_RECORD_RIVAL_SWEEP,  4  @ POLER ha ganado todos

@ VAR_RESULT = POLER_RECORD_*; STR_VAR_1 = victorias del jugador,
@ STR_VAR_2 = victorias de POLER, STR_VAR_3 = combates jugados.
Poler_EventScript_GetRecord::
	buffernumberstring STR_VAR_1, VAR_POLER_PLAYER_WINS
	buffernumberstring STR_VAR_2, VAR_POLER_RIVAL_WINS
	copyvar VAR_0x8004, VAR_POLER_PLAYER_WINS
	addvar VAR_0x8004, VAR_POLER_RIVAL_WINS
	buffernumberstring STR_VAR_3, VAR_0x8004
	setvar VAR_RESULT, POLER_RECORD_TIE
	goto_if_eq VAR_POLER_PLAYER_WINS, VAR_POLER_RIVAL_WINS, Poler_EventScript_Return
	goto_if_lt VAR_POLER_PLAYER_WINS, VAR_POLER_RIVAL_WINS, Poler_EventScript_GetRecordRival
	setvar VAR_RESULT, POLER_RECORD_PLAYER_AHEAD
	goto_if_ne VAR_POLER_RIVAL_WINS, 0, Poler_EventScript_Return
	setvar VAR_RESULT, POLER_RECORD_PLAYER_SWEEP
	return
Poler_EventScript_GetRecordRival:
	setvar VAR_RESULT, POLER_RECORD_RIVAL_AHEAD
	goto_if_ne VAR_POLER_PLAYER_WINS, 0, Poler_EventScript_Return
	setvar VAR_RESULT, POLER_RECORD_RIVAL_SWEEP
	return

@ Calcula el marcador y lo comenta (VAR_RESULT queda con POLER_RECORD_*)
Poler_EventScript_SayRecord::
	call Poler_EventScript_GetRecord
	call_if_eq VAR_RESULT, POLER_RECORD_PLAYER_SWEEP, Poler_EventScript_SayPlayerSweep
	call_if_eq VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_SayPlayerAhead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_SayTie
	call_if_eq VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_SayRivalAhead
	call_if_eq VAR_RESULT, POLER_RECORD_RIVAL_SWEEP, Poler_EventScript_SayRivalSweep
	return
Poler_EventScript_SayPlayerSweep:
	msgbox Poler_Text_Record_PlayerSweep, MSGBOX_DEFAULT
	return
Poler_EventScript_SayPlayerAhead:
	msgbox Poler_Text_Record_PlayerAhead, MSGBOX_DEFAULT
	return
Poler_EventScript_SayTie:
	msgbox Poler_Text_Record_Tie, MSGBOX_DEFAULT
	return
Poler_EventScript_SayRivalAhead:
	msgbox Poler_Text_Record_RivalAhead, MSGBOX_DEFAULT
	return
Poler_EventScript_SayRivalSweep:
	msgbox Poler_Text_Record_RivalSweep, MSGBOX_DEFAULT
	return

@ Tras trainerbattle_earlyrival: VAR_RESULT = TRUE si ha perdido el jugador
Poler_EventScript_CountResult::
	goto_if_eq VAR_RESULT, TRUE, Poler_EventScript_CountRivalWin
	addvar VAR_POLER_PLAYER_WINS, 1
	return
Poler_EventScript_CountRivalWin:
	addvar VAR_POLER_RIVAL_WINS, 1
	return

'''

POSTGAME = '''@ Llamado desde MossdeepCity_OnTransition
Poler_EventScript_MossdeepCheckPostgame::
	goto_if_unset FLAG_SYS_GAME_CLEAR, Poler_EventScript_Return
	goto_if_ne VAR_POLER_STATE, 18, Poler_EventScript_Return
	clearflag FLAG_HIDE_POLER_POSTGAME
Poler_EventScript_Return:
	return

@ El último combate: lo que dice depende de quién ha ganado más
Poler_EventScript_Postgame::
	lock
	faceplayer
	playbgm MUS_ENCOUNTER_POLER, TRUE
	msgbox Poler_Text_Postgame_Intro, MSGBOX_DEFAULT
	call Poler_EventScript_GetRecord
	call_if_eq VAR_RESULT, POLER_RECORD_PLAYER_SWEEP, Poler_EventScript_Postgame_PlayerSweep
	call_if_eq VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_Postgame_PlayerAhead
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_Postgame_PlayerAhead
	call_if_eq VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_Postgame_RivalAhead
	call_if_eq VAR_RESULT, POLER_RECORD_RIVAL_SWEEP, Poler_EventScript_Postgame_RivalSweep
	trainerbattle_earlyrival TRAINER_POLER_POSTGAME, RIVAL_BATTLE_HEAL_AFTER, Poler_Text_Postgame_Defeat, Poler_Text_Postgame_Win
	call Poler_EventScript_CountResult
	call Gimmick_EventScript_PolerGiveDynamaxBand
	call Poler_EventScript_GetRecord
	call_if_le VAR_RESULT, POLER_RECORD_PLAYER_AHEAD, Poler_EventScript_Final_PlayerMore
	call_if_eq VAR_RESULT, POLER_RECORD_TIE, Poler_EventScript_Final_Tie
	call_if_ge VAR_RESULT, POLER_RECORD_RIVAL_AHEAD, Poler_EventScript_Final_RivalMore
	closemessage
	applymovement LOCALID_POLER_POSTGAME, Poler_Movement_Postgame_Leave
	waitmovement 0
	removeobject LOCALID_POLER_POSTGAME
	setvar VAR_POLER_STATE, 20
	fadedefaultbgm
	release
	end

'''
for sub in ['Postgame_PlayerSweep', 'Postgame_PlayerAhead', 'Postgame_RivalAhead',
            'Postgame_RivalSweep', 'Final_PlayerMore', 'Final_Tie', 'Final_RivalMore']:
    POSTGAME += f'''Poler_EventScript_{sub}:
	msgbox Poler_Text_{sub}, MSGBOX_DEFAULT
	return

'''

if __name__ == '__main__':
    partes = [CABECERA]
    for n, (nombre, lid, cara, estado) in enumerate(ESCENAS, 1):
        partes.append(escena(nombre, lid, cara, estado, n))
    partes.append(POSTGAME)
    partes.append(open(MOV, encoding='utf-8').read().rstrip('\n') + '\n\n')
    partes += [texto(k) + '\n' for k in T]
    open(SALIDA, 'w', encoding='utf-8').write(''.join(partes).rstrip('\n') + '\n')

    # comprobación de anchos (208 px por línea de diálogo)
    import sys
    sys.path.insert(0, os.path.join(AQUI, '..', 'traduccion'))
    from anchos import ancho
    malas = 0
    for k, pars in T.items():
        for par in pars:
            for linea in par:
                w = ancho(linea.replace('{STR_VAR_3}', '10').replace('{STR_VAR_1}', '10')
                          .replace('{STR_VAR_2}', '10').replace('{PLAYER}', 'AAAAAAA'))
                if w > 208:
                    print(f'  [ancho {w}] {k}: {linea}')
                    malas += 1
    print('escrito', SALIDA, '| líneas demasiado anchas:', malas)
