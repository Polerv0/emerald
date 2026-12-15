@ KantoTrainerTower_5F: generado por tools/kanto/convert.py a partir de TrainerTower_5F_Frlg. No editar a mano.
KantoTrainerTower_5F_MapScripts::
	.byte 0

KantoTrainerTower_5F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TT_5A, KantoTrainerTower_5F_Text_Obj1_Intro, KantoTrainerTower_5F_Text_Obj1_Defeat
	msgbox KantoTrainerTower_5F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_5F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_TT_5B, KantoTrainerTower_5F_Text_Obj2_Intro, KantoTrainerTower_5F_Text_Obj2_Defeat
	msgbox KantoTrainerTower_5F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_5F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_TT_5C, KantoTrainerTower_5F_Text_Obj3_Intro, KantoTrainerTower_5F_Text_Obj3_Defeat
	msgbox KantoTrainerTower_5F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end



KantoTrainerTower_5F_Text_Obj1_Intro:
	.string "Llevo cincuenta años combatiendo. ¡A\n"
	.string "ver qué traes!$"

KantoTrainerTower_5F_Text_Obj1_Defeat:
	.string "¡Qué juventud!$"

KantoTrainerTower_5F_Text_Obj1_After:
	.string "Me recuerdas a mí cuando empecé.$"

KantoTrainerTower_5F_Text_Obj2_Intro:
	.string "La mitad de la TORRE. Aquí se acaba el\n"
	.string "paseo.$"

KantoTrainerTower_5F_Text_Obj2_Defeat:
	.string "Vaya, el paseo sigue...$"

KantoTrainerTower_5F_Text_Obj2_After:
	.string "Arriba están los mejores.$"

KantoTrainerTower_5F_Text_Obj3_Intro:
	.string "¡Colecciono POKéMON prehistóricos y\n"
	.string "gigantes!$"

KantoTrainerTower_5F_Text_Obj3_Defeat:
	.string "¡Mis gigantes!$"

KantoTrainerTower_5F_Text_Obj3_After:
	.string "Algún día tendré un POKéMON de cada\n"
	.string "tipo.$"

