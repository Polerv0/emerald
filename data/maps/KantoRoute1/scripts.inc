@ RUTA 1 (Kanto, postgame). De momento termina en las obras de la entrada a CIUDAD VERDE.
KantoRoute1_MapScripts::
	.byte 0

KantoRoute1_EventScript_ViridianClosed::
	lockall
	msgbox KantoRoute1_Text_ViridianClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, KantoRoute1_Movement_StepBack
	waitmovement 0
	releaseall
	end

KantoRoute1_Movement_StepBack:
	walk_down
	step_end

KantoRoute1_EventScript_Worker::
	msgbox KantoRoute1_Text_ViridianClosed, MSGBOX_NPC
	end

KantoRoute1_EventScript_Boy::
	msgbox KantoRoute1_Text_Boy, MSGBOX_NPC
	end

KantoRoute1_EventScript_RouteSign::
	msgbox KantoRoute1_Text_RouteSign, MSGBOX_SIGN
	end

KantoRoute1_Text_ViridianClosed:
	.string "OBRERO: ¡Alto ahí!\p"
	.string "Estamos de obras en la entrada de\n"
	.string "CIUDAD VERDE.\p"
	.string "Vuelve más adelante, ¿vale?$"

KantoRoute1_Text_Boy:
	.string "Los POKéMON de por aquí son mucho\n"
	.string "más fuertes que antes.\p"
	.string "¡Dicen que llegan entrenadores\n"
	.string "de todas partes!$"

KantoRoute1_Text_RouteSign:
	.string "RUTA 1\n"
	.string "PUEBLO PALETA - CIUDAD VERDE$"
