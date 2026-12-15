@ KantoTrainerTower_3F: generado por tools/kanto/convert.py a partir de TrainerTower_3F_Frlg. No editar a mano.
KantoTrainerTower_3F_MapScripts::
	.byte 0

KantoTrainerTower_3F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TT_3A, KantoTrainerTower_3F_Text_Obj1_Intro, KantoTrainerTower_3F_Text_Obj1_Defeat
	msgbox KantoTrainerTower_3F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_3F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_TT_3B, KantoTrainerTower_3F_Text_Obj2_Intro, KantoTrainerTower_3F_Text_Obj2_Defeat
	msgbox KantoTrainerTower_3F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_3F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_TT_3C, KantoTrainerTower_3F_Text_Obj3_Intro, KantoTrainerTower_3F_Text_Obj3_Defeat
	msgbox KantoTrainerTower_3F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end



KantoTrainerTower_3F_Text_Obj1_Intro:
	.string "Los espíritus me dijeron que vendrías...$"

KantoTrainerTower_3F_Text_Obj1_Defeat:
	.string "Los espíritus... se han callado...$"

KantoTrainerTower_3F_Text_Obj1_After:
	.string "Hay algo en la azotea que brilla...$"

KantoTrainerTower_3F_Text_Obj2_Intro:
	.string "Un caballero siempre acepta un desafío.$"

KantoTrainerTower_3F_Text_Obj2_Defeat:
	.string "Mis respetos.$"

KantoTrainerTower_3F_Text_Obj2_After:
	.string "Subir a pie es de buena educación. El\n"
	.string "ascensor está averiado.$"

KantoTrainerTower_3F_Text_Obj3_Intro:
	.string "La belleza también sabe pelear.$"

KantoTrainerTower_3F_Text_Obj3_Defeat:
	.string "¡Me has despeinado!$"

KantoTrainerTower_3F_Text_Obj3_After:
	.string "Me arreglaré antes de que suba el\n"
	.string "siguiente.$"

