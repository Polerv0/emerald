@ RUTA 1 (Kanto, postgame). Une PUEBLO PALETA con CIUDAD VERDE.
KantoRoute1_MapScripts::
	.byte 0

KantoRoute1_EventScript_Boy::
	msgbox KantoRoute1_Text_Boy, MSGBOX_NPC
	end

KantoRoute1_EventScript_RouteSign::
	msgbox KantoRoute1_Text_RouteSign, MSGBOX_SIGN
	end

KantoRoute1_Text_Boy:
	.string "Los POKéMON de por aquí son mucho\n"
	.string "más fuertes que antes.\p"
	.string "¡Dicen que llegan entrenadores\n"
	.string "de todas partes!$"

KantoRoute1_Text_RouteSign:
	.string "RUTA 1\n"
	.string "PUEBLO PALETA - CIUDAD VERDE$"
