@ KantoFiveIsland_LostCave_Room1: generado por tools/kanto/convert.py a partir de FiveIsland_LostCave_Room1_Frlg. No editar a mano.
KantoFiveIsland_LostCave_Room1_MapScripts::
	.byte 0

KantoFiveIsland_LostCave_Room1_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_LAWSON, KantoFiveIsland_LostCave_Room1_Text_Obj0_Intro, KantoFiveIsland_LostCave_Room1_Text_Obj0_Defeat
	msgbox KantoFiveIsland_LostCave_Room1_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end



KantoFiveIsland_LostCave_Room1_Text_Obj0_Intro:
	.string "¡Ay, mamaíta, qué miedo!\p"
	.string "Yo pensaba que en estas ruinas tan\n"
	.string "antiguas no había nada de nada, ¡pero\l"
	.string "creo que hay fantasmas!$"

KantoFiveIsland_LostCave_Room1_Text_Obj0_Defeat:
	.string "¡Aaaaaah! ¡Estoy temblando de miedo!$"

KantoFiveIsland_LostCave_Room1_Text_Obj0_After:
	.string "Estoy intentando salir de aquí, pero\n"
	.string "siempre llego al mismo sitio.\p"
	.string "Yo creo que el número de piedras que\n"
	.string "hay, quiere decir algo...$"

