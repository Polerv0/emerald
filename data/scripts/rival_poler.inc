@ ============================================================
@ Rival recurrente POLER
@ VAR_POLER_STATE: 2k-1 = escena pendiente tras la medalla k, 2k = hecha.
@ 16 -> Calle Victoria pendiente (trigger en CIUDAD COLOSALIA) -> 18
@ 18 + juego terminado -> aparece en CIUDAD ALGARIA -> 20
@ ============================================================

Poler_EventScript_Rustboro::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_RUSTBORO
	playbgm MUS_ENCOUNTER_COOL, TRUE
	applymovement LOCALID_POLER_RUSTBORO, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_RUSTBORO, Poler_Movement_RUSTBORO_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Poler_Text_Rustboro_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_POLER_RUSTBORO, Poler_Text_Rustboro_Defeat
	msgbox Poler_Text_Rustboro_After, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_POLER_RUSTBORO, Poler_Movement_RUSTBORO_Leave
	waitmovement 0
	removeobject LOCALID_POLER_RUSTBORO
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 2
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Dewford::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_DEWFORD
	playbgm MUS_ENCOUNTER_COOL, TRUE
	applymovement LOCALID_POLER_DEWFORD, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_DEWFORD, Poler_Movement_DEWFORD_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox Poler_Text_Dewford_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_POLER_DEWFORD, Poler_Text_Dewford_Defeat
	msgbox Poler_Text_Dewford_After, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_POLER_DEWFORD, Poler_Movement_DEWFORD_Leave
	waitmovement 0
	removeobject LOCALID_POLER_DEWFORD
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 4
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Mauville::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_MAUVILLE
	playbgm MUS_ENCOUNTER_COOL, TRUE
	applymovement LOCALID_POLER_MAUVILLE, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_MAUVILLE, Poler_Movement_MAUVILLE_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Poler_Text_Mauville_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_POLER_MAUVILLE, Poler_Text_Mauville_Defeat
	msgbox Poler_Text_Mauville_After, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_POLER_MAUVILLE, Poler_Movement_MAUVILLE_Leave
	waitmovement 0
	removeobject LOCALID_POLER_MAUVILLE
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 6
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Lavaridge::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_LAVARIDGE
	playbgm MUS_ENCOUNTER_COOL, TRUE
	applymovement LOCALID_POLER_LAVARIDGE, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_LAVARIDGE, Poler_Movement_LAVARIDGE_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Poler_Text_Lavaridge_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_POLER_LAVARIDGE, Poler_Text_Lavaridge_Defeat
	msgbox Poler_Text_Lavaridge_After, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_POLER_LAVARIDGE, Poler_Movement_LAVARIDGE_Leave
	waitmovement 0
	removeobject LOCALID_POLER_LAVARIDGE
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 8
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Petalburg::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_PETALBURG
	playbgm MUS_ENCOUNTER_COOL, TRUE
	applymovement LOCALID_POLER_PETALBURG, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_PETALBURG, Poler_Movement_PETALBURG_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Poler_Text_Petalburg_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_POLER_PETALBURG, Poler_Text_Petalburg_Defeat
	msgbox Poler_Text_Petalburg_After, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_POLER_PETALBURG, Poler_Movement_PETALBURG_Leave
	waitmovement 0
	removeobject LOCALID_POLER_PETALBURG
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 10
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Fortree::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_FORTREE
	playbgm MUS_ENCOUNTER_COOL, TRUE
	applymovement LOCALID_POLER_FORTREE, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_FORTREE, Poler_Movement_FORTREE_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox Poler_Text_Fortree_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_POLER_FORTREE, Poler_Text_Fortree_Defeat
	msgbox Poler_Text_Fortree_After, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_POLER_FORTREE, Poler_Movement_FORTREE_Leave
	waitmovement 0
	removeobject LOCALID_POLER_FORTREE
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 12
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Mossdeep::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_MOSSDEEP
	playbgm MUS_ENCOUNTER_COOL, TRUE
	applymovement LOCALID_POLER_MOSSDEEP, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_MOSSDEEP, Poler_Movement_MOSSDEEP_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox Poler_Text_Mossdeep_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_POLER_MOSSDEEP, Poler_Text_Mossdeep_Defeat
	msgbox Poler_Text_Mossdeep_After, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_POLER_MOSSDEEP, Poler_Movement_MOSSDEEP_Leave
	waitmovement 0
	removeobject LOCALID_POLER_MOSSDEEP
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 14
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_Sootopolis::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_SOOTOPOLIS
	playbgm MUS_ENCOUNTER_COOL, TRUE
	applymovement LOCALID_POLER_SOOTOPOLIS, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_SOOTOPOLIS, Poler_Movement_SOOTOPOLIS_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox Poler_Text_Sootopolis_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_POLER_SOOTOPOLIS, Poler_Text_Sootopolis_Defeat
	msgbox Poler_Text_Sootopolis_After, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_POLER_SOOTOPOLIS, Poler_Movement_SOOTOPOLIS_Leave
	waitmovement 0
	removeobject LOCALID_POLER_SOOTOPOLIS
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 16
	fadedefaultbgm
	releaseall
	end

Poler_EventScript_VictoryRoad::
	lockall
	clearflag FLAG_HIDE_POLER
	addobject LOCALID_POLER_VICTORY_ROAD
	playbgm MUS_ENCOUNTER_COOL, TRUE
	applymovement LOCALID_POLER_VICTORY_ROAD, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	applymovement LOCALID_POLER_VICTORY_ROAD, Poler_Movement_VICTORY_ROAD_Approach
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox Poler_Text_VictoryRoad_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_POLER_VICTORY_ROAD, Poler_Text_VictoryRoad_Defeat
	msgbox Poler_Text_VictoryRoad_After, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_POLER_VICTORY_ROAD, Poler_Movement_VICTORY_ROAD_Leave
	waitmovement 0
	removeobject LOCALID_POLER_VICTORY_ROAD
	setflag FLAG_HIDE_POLER
	setvar VAR_POLER_STATE, 18
	fadedefaultbgm
	releaseall
	end

@ Llamado desde MossdeepCity_OnTransition
Poler_EventScript_MossdeepCheckPostgame::
	goto_if_unset FLAG_SYS_GAME_CLEAR, Poler_EventScript_Return
	goto_if_ne VAR_POLER_STATE, 18, Poler_EventScript_Return
	clearflag FLAG_HIDE_POLER_POSTGAME
Poler_EventScript_Return:
	return

Poler_EventScript_Postgame::
	lock
	faceplayer
	playbgm MUS_ENCOUNTER_COOL, TRUE
	msgbox Poler_Text_Postgame_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_POLER_POSTGAME, Poler_Text_Postgame_Defeat
	call Gimmick_EventScript_PolerGiveDynamaxBand
	msgbox Poler_Text_Postgame_After, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_POLER_POSTGAME, Poler_Movement_Postgame_Leave
	waitmovement 0
	removeobject LOCALID_POLER_POSTGAME
	setvar VAR_POLER_STATE, 20
	fadedefaultbgm
	release
	end

@ Entra en su casa (puerta en 28,9)
Poler_Movement_Postgame_Leave:
	walk_left
	walk_up
	set_invisible
	step_end

Poler_Movement_RUSTBORO_Approach:
	walk_up
	walk_up
	step_end

Poler_Movement_RUSTBORO_Leave:
	walk_down
	walk_down
	walk_down
	step_end

Poler_Movement_DEWFORD_Approach:
	walk_left
	walk_left
	step_end

Poler_Movement_DEWFORD_Leave:
	walk_right
	walk_right
	walk_down
	step_end

Poler_Movement_MAUVILLE_Approach:
	walk_up
	walk_up
	step_end

Poler_Movement_MAUVILLE_Leave:
	walk_down
	walk_down
	walk_down
	step_end

Poler_Movement_LAVARIDGE_Approach:
	walk_up
	step_end

Poler_Movement_LAVARIDGE_Leave:
	walk_right
	walk_right
	walk_right
	walk_right
	step_end

Poler_Movement_PETALBURG_Approach:
	walk_up
	walk_up
	step_end

Poler_Movement_PETALBURG_Leave:
	walk_down
	walk_down
	walk_down
	step_end

Poler_Movement_FORTREE_Approach:
	walk_left
	walk_left
	step_end

Poler_Movement_FORTREE_Leave:
	walk_right
	walk_right
	step_end

Poler_Movement_MOSSDEEP_Approach:
	walk_right
	walk_right
	walk_right
	step_end

Poler_Movement_MOSSDEEP_Leave:
	walk_left
	walk_left
	walk_left
	step_end

Poler_Movement_SOOTOPOLIS_Approach:
	walk_up
	walk_up
	step_end

Poler_Movement_SOOTOPOLIS_Leave:
	walk_down
	walk_down
	walk_down
	step_end

Poler_Movement_VICTORY_ROAD_Approach:
	walk_left
	walk_left
	step_end

Poler_Movement_VICTORY_ROAD_Leave:
	walk_right
	walk_right
	walk_right
	step_end

Poler_Text_Rustboro_Intro:
	.string "???: ¡Eh, tú! Sí, tú. Acabas de salir\n"
	.string "del gimnasio, ¿no?\p"
	.string "¡Así que también has vencido a\n"
	.string "PETRA! Yo lo hice ayer.\p"
	.string "¿Mi nombre? Eso da igual...\n"
	.string "Por ahora.\p"
	.string "¿Ves a mi BELDUM? Es variocolor.\n"
	.string "Me lo regaló alguien muy fuerte.\p"
	.string "¡Veamos si estás a mi altura!$"


Poler_Text_Rustboro_Defeat:
	.string "¡Vaya! No esperaba perder\n"
	.string "tan pronto.$"


Poler_Text_Rustboro_After:
	.string "???: Tienes talento, lo admito.\p"
	.string "...Oye, ¿has visto a esos tipos\n"
	.string "con pañuelos azules cerca de\l"
	.string "DEVON? Me dan mala espina.\p"
	.string "¡La próxima vez no perderé!$"


Poler_Text_Dewford_Intro:
	.string "???: ¡Te encontré! Sabía que vendrías\n"
	.string "a por la medalla de MARCIAL.\p"
	.string "Por cierto, te llamas {PLAYER},\n"
	.string "¿verdad? Me lo dijo el guía.\p"
	.string "¡Mira! Mi BELDUM evolucionó en\n"
	.string "METANG antes de lo normal.\p"
	.string "Dicen que nunca se había visto\n"
	.string "nada igual. ¡Revancha!$"


Poler_Text_Dewford_Defeat:
	.string "Ni siquiera con METANG...\n"
	.string "¡Grr!$"


Poler_Text_Dewford_After:
	.string "???: Busco a un entrenador que viaja\n"
	.string "por HOENN buscando piedras raras.\p"
	.string "Pelo plateado, traje elegante...\n"
	.string "Si lo ves, dile que voy a por él.\p"
	.string "¡Hasta la próxima, {PLAYER}!$"


Poler_Text_Mauville_Intro:
	.string "???: ¡{PLAYER}! Te he visto ganarle\n"
	.string "a ERICO. ¡Impresionante!\p"
	.string "¿Te has enterado? El EQUIPO AQUA\n"
	.string "y el EQUIPO MAGMA se pelearon\l"
	.string "en el MUSEO OCEÁNICO.\p"
	.string "Si me los cruzo, les daré una\n"
	.string "lección. Pero antes...\p"
	.string "¡Calentemos con un combate!$"


Poler_Text_Mauville_Defeat:
	.string "Otra vez... ¿Cómo lo haces?$"


Poler_Text_Mauville_After:
	.string "???: Me voy al desierto de la\n"
	.string "RUTA 111. Dicen que allí\l"
	.string "entrenan los mejores.\p"
	.string "¡No te quedes atrás!$"


Poler_Text_Lavaridge_Intro:
	.string "???: ¡{PLAYER}! Me han contado que\n"
	.string "frenaste al EQUIPO MAGMA en el\l"
	.string "MONTE CENIZO.\p"
	.string "...Yo también subí. Pero llegué\n"
	.string "tarde.\p"
	.string "No volverá a pasar. He entrenado\n"
	.string "sin descanso.\p"
	.string "¡Demuéstrame que sigues siendo\n"
	.string "más fuerte que yo!$"


Poler_Text_Lavaridge_Defeat:
	.string "Ugh... ¡Siempre un paso\n"
	.string "por detrás!$"


Poler_Text_Lavaridge_After:
	.string "???: Siguiente parada: CIUDAD\n"
	.string "PETALIA. El líder es tu padre,\l"
	.string "¿verdad?\p"
	.string "¡Suerte! La vas a necesitar.$"


Poler_Text_Petalburg_Intro:
	.string "???: ¡Has vencido a tu propio padre!\n"
	.string "Eso sí que es fuerza.\p"
	.string "¿Y sabes qué? ¡Mi METANG acaba\n"
	.string "de evolucionar!\p"
	.string "¡Un METAGROSS variocolor a estos\n"
	.string "niveles! Ni quien me lo regaló\l"
	.string "se lo creería.\p"
	.string "¡Ahora sí que voy a ganarte!$"


Poler_Text_Petalburg_Defeat:
	.string "Ni con METAGROSS...$"


Poler_Text_Petalburg_After:
	.string "???: Tengo que entender por qué sigo\n"
	.string "perdiendo contra ti.\p"
	.string "¡Nos vemos en el camino,\n"
	.string "{PLAYER}!$"


Poler_Text_Fortree_Intro:
	.string "???: ¡Por fin te alcanzo!\p"
	.string "¿Supiste lo del INSTITUTO\n"
	.string "METEOROLÓGICO? El EQUIPO AQUA\l"
	.string "lo asaltó.\p"
	.string "¿Qué buscarán esos dos equipos?\n"
	.string "No me gusta nada...\p"
	.string "¡Pero lo primero es lo primero!\n"
	.string "¡Combate!$"


Poler_Text_Fortree_Defeat:
	.string "¡Increíble! Otra vez...$"


Poler_Text_Fortree_After:
	.string "???: Dicen que el EQUIPO AQUA va\n"
	.string "hacia el MONTE PÍRICO.\p"
	.string "Ten cuidado, {PLAYER}.$"


Poler_Text_Mossdeep_Intro:
	.string "???: ¡Te doy la bienvenida a CIUDAD\n"
	.string "ALGARIA, mi ciudad natal!\p"
	.string "¿Sabías que quien me regaló a\n"
	.string "BELDUM vive aquí? MÁXIMO, el del\l"
	.string "pelo plateado.\p"
	.string "...Sí, ESE MÁXIMO.\p"
	.string "¡Quiero que vea cuánto hemos\n"
	.string "crecido! ¡En guardia!$"


Poler_Text_Mossdeep_Defeat:
	.string "MÁXIMO... algún día te\n"
	.string "alcanzaré. Y a ti también.$"


Poler_Text_Mossdeep_After:
	.string "???: Oye, el EQUIPO MAGMA anda por\n"
	.string "la isla. Creo que van a por el\l"
	.string "CENTRO ESPACIAL.\p"
	.string "¡Si pasa algo, ahí estaré!$"


Poler_Text_Sootopolis_Intro:
	.string "???: ¡{PLAYER}! Lo de GROUDON y\n"
	.string "KYOGRE... ¡Lo vi todo desde\l"
	.string "lo alto del cráter!\p"
	.string "Y ahora, ¡ocho medallas los dos!\p"
	.string "¡Este es nuestro combate más\n"
	.string "importante hasta ahora!$"


Poler_Text_Sootopolis_Defeat:
	.string "...Has ganado. Otra vez.$"


Poler_Text_Sootopolis_After:
	.string "???: ¡Nos vemos en la CALLE VICTORIA!\p"
	.string "Allí te contaré algo que te he\n"
	.string "estado ocultando...$"


Poler_Text_VictoryRoad_Intro:
	.string "POLER: ¡{PLAYER}! Te estaba esperando.\p"
	.string "¿Recuerdas que nunca te dije\n"
	.string "mi nombre?\p"
	.string "Quería ganármelo antes de\n"
	.string "decírtelo... pero ya no puedo\l"
	.string "esperar más.\p"
	.string "Me llamo POLER. Y este es nuestro\n"
	.string "último combate antes de la LIGA.\p"
	.string "¡Con todo, {PLAYER}!$"


Poler_Text_VictoryRoad_Defeat:
	.string "Ja... ja. Eres increíble,\n"
	.string "{PLAYER}.$"


Poler_Text_VictoryRoad_After:
	.string "POLER: Ve. La LIGA te espera.\p"
	.string "Yo volveré a ALGARIA a entrenar.\n"
	.string "Cuando ganes la LIGA...\l"
	.string "búscame allí.$"


Poler_Text_Postgame_Intro:
	.string "POLER: ¡{PLAYER}! ¡Has ganado la LIGA!\p"
	.string "Te dije que me buscaras aquí.\n"
	.string "Y has venido.\p"
	.string "¡Este es el combate que llevo\n"
	.string "esperando desde CIUDAD FÉRRICA!$"


Poler_Text_Postgame_Defeat:
	.string "Gracias, {PLAYER}. Ha sido el\n"
	.string "mejor combate de mi vida.$"


Poler_Text_Postgame_After:
	.string "POLER: Seguiré entrenando con\n"
	.string "METAGROSS. Algún día ganaré la\l"
	.string "LIGA.\p"
	.string "¡Hasta entonces, {PLAYER}!$"

