@ KantoSixIsland_RuinValley: generado por tools/kanto/convert.py a partir de SixIsland_RuinValley_Frlg. No editar a mano.
KantoSixIsland_RuinValley_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoSixIsland_RuinValley_OnLoad
	.byte 0

KantoSixIsland_RuinValley_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_STANLY, KantoSixIsland_RuinValley_Text_Obj1_Intro, KantoSixIsland_RuinValley_Text_Obj1_Defeat
	msgbox KantoSixIsland_RuinValley_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_RuinValley_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_FOSTER, KantoSixIsland_RuinValley_Text_Obj2_Intro, KantoSixIsland_RuinValley_Text_Obj2_Defeat
	msgbox KantoSixIsland_RuinValley_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_RuinValley_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_LARRY, KantoSixIsland_RuinValley_Text_Obj3_Intro, KantoSixIsland_RuinValley_Text_Obj3_Defeat
	msgbox KantoSixIsland_RuinValley_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_RuinValley_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_DARYL, KantoSixIsland_RuinValley_Text_Obj4_Intro, KantoSixIsland_RuinValley_Text_Obj4_Defeat
	msgbox KantoSixIsland_RuinValley_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_RuinValley_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_HECTOR, KantoSixIsland_RuinValley_Text_Obj5_Intro, KantoSixIsland_RuinValley_Text_Obj5_Defeat
	msgbox KantoSixIsland_RuinValley_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_RuinValley_EventScript_Obj14::
	finditem ITEM_HP_UP
	end

KantoSixIsland_RuinValley_EventScript_Obj15::
	finditem ITEM_FULL_RESTORE
	end

KantoSixIsland_RuinValley_EventScript_Obj16::
	finditem ITEM_SUN_STONE
	end

KantoSixIsland_RuinValley_OnLoad::
	setmetatile 24, 24, METATILE_SeviiIslands67_DottedHoleDoor_Open, 0
	end


KantoSixIsland_RuinValley_Text_Obj1_Intro:
	.string "Creo que en este mundo quedan\n"
	.string "misterios por resolver.$"

KantoSixIsland_RuinValley_Text_Obj1_Defeat:
	.string "Mmmm...$"

KantoSixIsland_RuinValley_Text_Obj1_After:
	.string "Creo que también deberías dedicar un\n"
	.string "tiempo a pensar en la cantidad de cosas\l"
	.string "que hay por averiguar.$"

KantoSixIsland_RuinValley_Text_Obj2_Intro:
	.string "Oye, ¿qué te trae hasta aquí?$"

KantoSixIsland_RuinValley_Text_Obj2_Defeat:
	.string "Llevo tanto sin luchar que no tengo\n"
	.string "reflejos...$"

KantoSixIsland_RuinValley_Text_Obj2_After:
	.string "Hay varias ruinas en ARCHI7.\p"
	.string "La mayoría datan de tiempos\n"
	.string "inmemoriales.$"

KantoSixIsland_RuinValley_Text_Obj3_Intro:
	.string "Dicen que hay misteriosas piedras en\n"
	.string "esta isla.\p"
	.string "Supongo que tendrán algo que ver con\n"
	.string "las ruinas de aquí.$"

KantoSixIsland_RuinValley_Text_Obj3_Defeat:
	.string "Eh... muy interesante.$"

KantoSixIsland_RuinValley_Text_Obj3_After:
	.string "Las ruinas de ahí...\p"
	.string "Dicen que en lo más hondo duerme un\n"
	.string "POKéMON que retuerce el espacio.$"

KantoSixIsland_RuinValley_Text_Obj4_Intro:
	.string "¿Luchar contigo? ¡Ahora mismo!$"

KantoSixIsland_RuinValley_Text_Obj4_Defeat:
	.string "No soporto el sabor de la derrota ante\n"
	.string "ti...$"

KantoSixIsland_RuinValley_Text_Obj4_After:
	.string "Deberías hacer escalada.$"

KantoSixIsland_RuinValley_Text_Obj5_Intro:
	.string "Yo me conozco bien toda esta zona.$"

KantoSixIsland_RuinValley_Text_Obj5_Defeat:
	.string "Tampoco es para ponerse así. Puedes\n"
	.string "preguntarme lo que quieras.$"

KantoSixIsland_RuinValley_Text_Obj5_After:
	.string "La entrada a las ruinas... Tiene unos\n"
	.string "dibujos extrañísimos grabados.\p"
	.string "Y no tengo ni idea de lo que significan.$"

