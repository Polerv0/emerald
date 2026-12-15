@ KantoTrainerTower_7F: generado por tools/kanto/convert.py a partir de TrainerTower_7F_Frlg. No editar a mano.
KantoTrainerTower_7F_MapScripts::
	.byte 0

KantoTrainerTower_7F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TT_7A, KantoTrainerTower_7F_Text_Obj1_Intro, KantoTrainerTower_7F_Text_Obj1_Defeat
	msgbox KantoTrainerTower_7F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_7F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_TT_7B, KantoTrainerTower_7F_Text_Obj2_Intro, KantoTrainerTower_7F_Text_Obj2_Defeat
	msgbox KantoTrainerTower_7F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_7F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_TT_7C, KantoTrainerTower_7F_Text_Obj3_Intro, KantoTrainerTower_7F_Text_Obj3_Defeat
	msgbox KantoTrainerTower_7F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end



KantoTrainerTower_7F_Text_Obj1_Intro:
	.string "Penúltimo piso. Te toca demostrar lo\n"
	.string "que vales.$"

KantoTrainerTower_7F_Text_Obj1_Defeat:
	.string "Lo has demostrado.$"

KantoTrainerTower_7F_Text_Obj1_After:
	.string "El último piso es otra historia.$"

KantoTrainerTower_7F_Text_Obj2_Intro:
	.string "Las sombras de la TORRE me susurran tu\n"
	.string "nombre...$"

KantoTrainerTower_7F_Text_Obj2_Defeat:
	.string "Las sombras callan...$"

KantoTrainerTower_7F_Text_Obj2_After:
	.string "En la azotea sopla un viento extraño.$"

KantoTrainerTower_7F_Text_Obj3_Intro:
	.string "He leído tu mente. Sé todas tus\n"
	.string "jugadas.$"

KantoTrainerTower_7F_Text_Obj3_Defeat:
	.string "¿Cómo? ¡No lo vi venir!$"

KantoTrainerTower_7F_Text_Obj3_After:
	.string "Tu mente es difícil de leer.$"

