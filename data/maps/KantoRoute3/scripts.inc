@ KantoRoute3: generado por tools/kanto/convert.py a partir de Route3_Frlg. No editar a mano.
KantoRoute3_MapScripts::
	.byte 0

KantoRoute3_EventScript_Obj0::
	msgbox KantoRoute3_Text_Obj0, MSGBOX_NPC
	end

KantoRoute3_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_ROBIN, KantoRoute3_Text_Obj1_Intro, KantoRoute3_Text_Obj1_Defeat
	msgbox KantoRoute3_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRoute3_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_JAMES, KantoRoute3_Text_Obj2_Intro, KantoRoute3_Text_Obj2_Defeat
	msgbox KantoRoute3_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute3_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_CALVIN, KantoRoute3_Text_Obj5_Intro, KantoRoute3_Text_Obj5_Defeat
	msgbox KantoRoute3_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoRoute3_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_JANICE, KantoRoute3_Text_Obj6_Intro, KantoRoute3_Text_Obj6_Defeat
	msgbox KantoRoute3_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRoute3_EventScript_Obj8::
	trainerbattle_single TRAINER_KANTO_BEN, KantoRoute3_Text_Obj8_Intro, KantoRoute3_Text_Obj8_Defeat
	msgbox KantoRoute3_Text_Obj8_After, MSGBOX_AUTOCLOSE
	end

KantoRoute3_EventScript_Sign0::
	msgbox KantoRoute3_Text_Sign0, MSGBOX_SIGN
	end



KantoRoute3_Text_Obj0:
	.string "El MONTE MOON está al final de esta\n"
	.string "ruta.\p"
	.string "Los entrenadores de aquí entrenan muy\n"
	.string "duro para cruzarlo.$"

KantoRoute3_Text_Obj1_Intro:
	.string "¡Oye! ¡Mis POKéMON son más monos que\n"
	.string "los tuyos!$"

KantoRoute3_Text_Obj1_Defeat:
	.string "¡Monos, pero no tan fuertes!$"

KantoRoute3_Text_Obj1_After:
	.string "Ser mono también es una virtud, ¿vale?$"

KantoRoute3_Text_Obj2_Intro:
	.string "¡He cazado bichos rarísimos en la RUTA\n"
	.string "3!$"

KantoRoute3_Text_Obj2_Defeat:
	.string "¡Mis bichos rarísimos!$"

KantoRoute3_Text_Obj2_After:
	.string "Volveré al BOSQUE VERDE a por más.$"

KantoRoute3_Text_Obj5_Intro:
	.string "¡Llevo pantalones cortos para entrenar\n"
	.string "mejor!$"

KantoRoute3_Text_Obj5_Defeat:
	.string "¡No era cosa de los pantalones!$"

KantoRoute3_Text_Obj5_After:
	.string "Tengo que entrenar más… ¡y con\n"
	.string "pantalones largos!$"

KantoRoute3_Text_Obj6_Intro:
	.string "¿Te gustan los POKéMON de hada? ¡A mí\n"
	.string "me encantan!$"

KantoRoute3_Text_Obj6_Defeat:
	.string "Ay… Son fuertes, pero tú más.$"

KantoRoute3_Text_Obj6_After:
	.string "Las hadas siempre vuelven a levantarse.$"

KantoRoute3_Text_Obj8_Intro:
	.string "¡Mi sueño es ganar la LIGA POKéMON de\n"
	.string "KANTO!$"

KantoRoute3_Text_Obj8_Defeat:
	.string "¡Aún me queda mucho!$"

KantoRoute3_Text_Obj8_After:
	.string "Primero tengo que vencer a BROCK…$"

KantoRoute3_Text_Sign0:
	.string "RUTA 3\p"
	.string "CIUDAD PLATEADA - MONTE MOON$"

