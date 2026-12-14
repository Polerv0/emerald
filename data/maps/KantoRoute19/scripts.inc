@ KantoRoute19: generado por tools/kanto/convert.py a partir de Route19_Frlg. No editar a mano.
KantoRoute19_MapScripts::
	.byte 0

KantoRoute19_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_TONY, KantoRoute19_Text_Obj2_Intro, KantoRoute19_Text_Obj2_Defeat
	msgbox KantoRoute19_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute19_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_DOUGLAS, KantoRoute19_Text_Obj4_Intro, KantoRoute19_Text_Obj4_Defeat
	msgbox KantoRoute19_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRoute19_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_AXLE, KantoRoute19_Text_Obj6_Intro, KantoRoute19_Text_Obj6_Defeat
	msgbox KantoRoute19_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRoute19_EventScript_Obj8::
	trainerbattle_single TRAINER_KANTO_CONNIE, KantoRoute19_Text_Obj8_Intro, KantoRoute19_Text_Obj8_Defeat
	msgbox KantoRoute19_Text_Obj8_After, MSGBOX_AUTOCLOSE
	end

KantoRoute19_EventScript_Sign0::
	msgbox KantoRoute19_Text_Sign0, MSGBOX_SIGN
	end



KantoRoute19_Text_Obj2_Intro:
	.string "¡Nado hasta ISLA CANELA todos los\n"
	.string "días!$"

KantoRoute19_Text_Obj2_Defeat:
	.string "¡Me he quedado sin aire!$"

KantoRoute19_Text_Obj2_After:
	.string "Sigue hacia el sur y luego al oeste.$"

KantoRoute19_Text_Obj4_Intro:
	.string "¡El mar es mi gimnasio!$"

KantoRoute19_Text_Obj4_Defeat:
	.string "¡Glub, glub!$"

KantoRoute19_Text_Obj4_After:
	.string "Mis POKéMON nadan mejor que yo.$"

KantoRoute19_Text_Obj6_Intro:
	.string "¡Cuidado con las corrientes!$"

KantoRoute19_Text_Obj6_Defeat:
	.string "¡Me arrastra la corriente!$"

KantoRoute19_Text_Obj6_After:
	.string "ISLA CANELA está al oeste.$"

KantoRoute19_Text_Obj8_Intro:
	.string "¡Las nadadoras somos las más rápidas!$"

KantoRoute19_Text_Obj8_Defeat:
	.string "¡Qué ola de derrota!$"

KantoRoute19_Text_Obj8_After:
	.string "Hay unas ISLAS ESPUMA en la RUTA 20,\n"
	.string "pero están cerradas.$"

KantoRoute19_Text_Sign0:
	.string "RUTA 19\p"
	.string "CIUDAD FUCSIA - ISLA CANELA$"

