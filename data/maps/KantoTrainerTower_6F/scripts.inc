@ KantoTrainerTower_6F: generado por tools/kanto/convert.py a partir de TrainerTower_6F_Frlg. No editar a mano.
KantoTrainerTower_6F_MapScripts::
	.byte 0

KantoTrainerTower_6F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TT_6A, KantoTrainerTower_6F_Text_Obj1_Intro, KantoTrainerTower_6F_Text_Obj1_Defeat
	msgbox KantoTrainerTower_6F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_6F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_TT_6B, KantoTrainerTower_6F_Text_Obj2_Intro, KantoTrainerTower_6F_Text_Obj2_Defeat
	msgbox KantoTrainerTower_6F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_6F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_TT_6C, KantoTrainerTower_6F_Text_Obj3_Intro, KantoTrainerTower_6F_Text_Obj3_Defeat
	msgbox KantoTrainerTower_6F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end



KantoTrainerTower_6F_Text_Obj1_Intro:
	.string "¡El sexto piso es mi dojo!$"

KantoTrainerTower_6F_Text_Obj1_Defeat:
	.string "¡Me inclino ante ti!$"

KantoTrainerTower_6F_Text_Obj1_After:
	.string "Seguiré entrenando en el dojo de\n"
	.string "CIUDAD AZAFRÁN.$"

KantoTrainerTower_6F_Text_Obj2_Intro:
	.string "¿Tienes prisa? Pues tendrás que\n"
	.string "esperar.$"

KantoTrainerTower_6F_Text_Obj2_Defeat:
	.string "¡Cuánta prisa!$"

KantoTrainerTower_6F_Text_Obj2_After:
	.string "Corre, corre, que el dueño te espera.$"

KantoTrainerTower_6F_Text_Obj3_Intro:
	.string "Los años me han enseñado a no perder.$"

KantoTrainerTower_6F_Text_Obj3_Defeat:
	.string "Pues parece que no aprendí bien...$"

KantoTrainerTower_6F_Text_Obj3_After:
	.string "Quedan dos pisos. No te confíes.$"

