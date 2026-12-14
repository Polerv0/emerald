@ KantoRoute15: generado por tools/kanto/convert.py a partir de Route15_Frlg. No editar a mano.
KantoRoute15_MapScripts::
	.byte 0

KantoRoute15_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_YAZMIN, KantoRoute15_Text_Obj0_Intro, KantoRoute15_Text_Obj0_Defeat
	msgbox KantoRoute15_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute15_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_CHESTER, KantoRoute15_Text_Obj2_Intro, KantoRoute15_Text_Obj2_Defeat
	msgbox KantoRoute15_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute15_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_OLIVIA, KantoRoute15_Text_Obj4_Intro, KantoRoute15_Text_Obj4_Defeat
	msgbox KantoRoute15_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRoute15_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_ERNEST, KantoRoute15_Text_Obj6_Intro, KantoRoute15_Text_Obj6_Defeat
	msgbox KantoRoute15_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRoute15_EventScript_Obj10::
	finditem ITEM_TM18
	end

KantoRoute15_EventScript_Obj11::
	trainerbattle_single TRAINER_KANTO_RON, KantoRoute15_Text_Obj11_Intro, KantoRoute15_Text_Obj11_Defeat
	msgbox KantoRoute15_Text_Obj11_After, MSGBOX_AUTOCLOSE
	end

KantoRoute15_EventScript_Sign0::
	msgbox KantoRoute15_Text_Sign0, MSGBOX_SIGN
	end



KantoRoute15_Text_Obj0_Intro:
	.string "¡Qué día tan bonito para un picnic y un\n"
	.string "combate!$"

KantoRoute15_Text_Obj0_Defeat:
	.string "¡Se me ha volcado la cesta!$"

KantoRoute15_Text_Obj0_After:
	.string "FUCSIA está muy cerca.$"

KantoRoute15_Text_Obj2_Intro:
	.string "¡Mi última canción se llama DERROTA!\n"
	.string "¡Para ti!$"

KantoRoute15_Text_Obj2_Defeat:
	.string "¡Era para mí!$"

KantoRoute15_Text_Obj2_After:
	.string "Me voy a dedicar al pop.$"

KantoRoute15_Text_Obj4_Intro:
	.string "¡Vengo de la ZONA SAFARI! ¡Mira qué\n"
	.string "POKéMON!$"

KantoRoute15_Text_Obj4_Defeat:
	.string "¡Mis POKéMON del SAFARI!$"

KantoRoute15_Text_Obj4_After:
	.string "La ZONA SAFARI está cerrada por\n"
	.string "reformas.$"

KantoRoute15_Text_Obj6_Intro:
	.string "¡El último MOTERO de la costa!\n"
	.string "¡Prepárate!$"

KantoRoute15_Text_Obj6_Defeat:
	.string "¡Fin del trayecto!$"

KantoRoute15_Text_Obj6_After:
	.string "Me voy a vender la moto.$"

KantoRoute15_Text_Obj11_Intro:
	.string "¡Entreno el cuerpo y la mente junto al\n"
	.string "mar!$"

KantoRoute15_Text_Obj11_Defeat:
	.string "¡Me falta entrenamiento!$"

KantoRoute15_Text_Obj11_After:
	.string "Volveré a meditar en la playa.$"

KantoRoute15_Text_Sign0:
	.string "RUTA 15\p"
	.string "Al oeste, CIUDAD FUCSIA.$"

