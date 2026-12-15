@ KantoTrainerTower_4F: generado por tools/kanto/convert.py a partir de TrainerTower_4F_Frlg. No editar a mano.
KantoTrainerTower_4F_MapScripts::
	.byte 0

KantoTrainerTower_4F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TT_4A, KantoTrainerTower_4F_Text_Obj1_Intro, KantoTrainerTower_4F_Text_Obj1_Defeat
	msgbox KantoTrainerTower_4F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_4F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_TT_4B, KantoTrainerTower_4F_Text_Obj2_Intro, KantoTrainerTower_4F_Text_Obj2_Defeat
	msgbox KantoTrainerTower_4F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_4F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_TT_4C, KantoTrainerTower_4F_Text_Obj3_Intro, KantoTrainerTower_4F_Text_Obj3_Defeat
	msgbox KantoTrainerTower_4F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end



KantoTrainerTower_4F_Text_Obj1_Intro:
	.string "¡Te esperaba escondido en la esquina!$"

KantoTrainerTower_4F_Text_Obj1_Defeat:
	.string "¡Me has descubierto!$"

KantoTrainerTower_4F_Text_Obj1_After:
	.string "Un ninja nunca se rinde... pero hoy, sí.$"

KantoTrainerTower_4F_Text_Obj2_Intro:
	.string "¡Voy a por el récord de la TORRE!$"

KantoTrainerTower_4F_Text_Obj2_Defeat:
	.string "¡Mi récord!$"

KantoTrainerTower_4F_Text_Obj2_After:
	.string "A este paso nunca llegaré al dueño.$"

KantoTrainerTower_4F_Text_Obj3_Intro:
	.string "Veo el futuro... y en él pierdes.$"

KantoTrainerTower_4F_Text_Obj3_Defeat:
	.string "El futuro ha cambiado...$"

KantoTrainerTower_4F_Text_Obj3_After:
	.string "Mis visiones no siempre aciertan.$"

