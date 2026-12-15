@ KantoSevenIsland_TrainerTower: generado por tools/kanto/convert.py a partir de SevenIsland_TrainerTower_Frlg. No editar a mano.
KantoSevenIsland_TrainerTower_MapScripts::
	.byte 0

KantoSevenIsland_TrainerTower_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_DARIO, KantoSevenIsland_TrainerTower_Text_Obj0_Intro, KantoSevenIsland_TrainerTower_Text_Obj0_Defeat
	msgbox KantoSevenIsland_TrainerTower_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_TrainerTower_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_RODETTE, KantoSevenIsland_TrainerTower_Text_Obj1_Intro, KantoSevenIsland_TrainerTower_Text_Obj1_Defeat
	msgbox KantoSevenIsland_TrainerTower_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_TrainerTower_EventScript_Sign3::
	msgbox KantoSevenIsland_TrainerTower_Text_Sign3, MSGBOX_SIGN
	end

KantoSevenIsland_TrainerTower_EventScript_Sign4::
	msgbox KantoSevenIsland_TrainerTower_Text_Sign4, MSGBOX_SIGN
	end



KantoSevenIsland_TrainerTower_Text_Obj0_Intro:
	.string "He notado que te acercabas.$"

KantoSevenIsland_TrainerTower_Text_Obj0_Defeat:
	.string "Me rindo...$"

KantoSevenIsland_TrainerTower_Text_Obj0_After:
	.string "Siento que te vas a encontrar con\n"
	.string "mucha gente.\p"
	.string "Establecerás cierta conexión mediante\n"
	.string "una extraña fuerza.$"

KantoSevenIsland_TrainerTower_Text_Obj1_Intro:
	.string "En alguna parte de esta isla, hay\n"
	.string "extraños POKéMON durmiendo.$"

KantoSevenIsland_TrainerTower_Text_Obj1_Defeat:
	.string "¡Tú sí que sabes entrenar POKéMON!$"

KantoSevenIsland_TrainerTower_Text_Obj1_After:
	.string "En alguna parte de esta isla, hay\n"
	.string "extraños POKéMON durmiendo.\p"
	.string "¿Te estarán esperando?$"

KantoSevenIsland_TrainerTower_Text_Sign3:
	.string "TORRE DESAFÍO\p"
	.string "Cerrada por obras. ¡Disculpen las\n"
	.string "molestias!$"

KantoSevenIsland_TrainerTower_Text_Sign4:
	.string "HACIA LA TORRE DESAFÍO$"

