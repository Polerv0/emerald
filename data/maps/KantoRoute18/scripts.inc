@ KantoRoute18: generado por tools/kanto/convert.py a partir de Route18_Frlg. No editar a mano.
KantoRoute18_MapScripts::
	.byte 0

KantoRoute18_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_JACOB, KantoRoute18_Text_Obj0_Intro, KantoRoute18_Text_Obj0_Defeat
	msgbox KantoRoute18_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute18_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_RAMIRO, KantoRoute18_Text_Obj1_Intro, KantoRoute18_Text_Obj1_Defeat
	msgbox KantoRoute18_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRoute18_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_WILTON, KantoRoute18_Text_Obj2_Intro, KantoRoute18_Text_Obj2_Defeat
	msgbox KantoRoute18_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute18_EventScript_Sign0::
	msgbox KantoRoute18_Text_Sign0, MSGBOX_SIGN
	end

KantoRoute18_EventScript_Sign1::
	msgbox KantoRoute18_Text_Sign1, MSGBOX_SIGN
	end



KantoRoute18_Text_Obj0_Intro:
	.string "¡Es mi césped! ¡Fuera de aquí!$"

KantoRoute18_Text_Obj0_Defeat:
	.string "¡Qué rabia!$"

KantoRoute18_Text_Obj0_After:
	.string "¡Es mi zona preferida para atrapar\n"
	.string "POKéMON!$"

KantoRoute18_Text_Obj1_Intro:
	.string "¡Cucu, cucu! ¿Te gusta el reclamo de mi\n"
	.string "pájaro?$"

KantoRoute18_Text_Obj1_Defeat:
	.string "¡No he podido contigo!$"

KantoRoute18_Text_Obj1_After:
	.string "¡También recojo POKéMON del mar los\n"
	.string "fines de semana!$"

KantoRoute18_Text_Obj2_Intro:
	.string "Compruebo siempre las zonas de hierba\n"
	.string "en busca de nuevos POKéMON.$"

KantoRoute18_Text_Obj2_Defeat:
	.string "¡Tch!$"

KantoRoute18_Text_Obj2_After:
	.string "¡Ojalá tuviera una BICICLETA!$"

KantoRoute18_Text_Sign0:
	.string "CAMINO DE BICIS\p"
	.string "¡Prohibido el paso a los peatones!$"

KantoRoute18_Text_Sign1:
	.string "RUTA 18\p"
	.string "CIUDAD AZULONA - CIUDAD FUCSIA$"

