@ KantoTrainerTower_2F: generado por tools/kanto/convert.py a partir de TrainerTower_2F_Frlg. No editar a mano.
KantoTrainerTower_2F_MapScripts::
	.byte 0

KantoTrainerTower_2F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TT_2A, KantoTrainerTower_2F_Text_Obj1_Intro, KantoTrainerTower_2F_Text_Obj1_Defeat
	msgbox KantoTrainerTower_2F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_2F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_TT_2B, KantoTrainerTower_2F_Text_Obj2_Intro, KantoTrainerTower_2F_Text_Obj2_Defeat
	msgbox KantoTrainerTower_2F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_2F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_TT_2C, KantoTrainerTower_2F_Text_Obj3_Intro, KantoTrainerTower_2F_Text_Obj3_Defeat
	msgbox KantoTrainerTower_2F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end



KantoTrainerTower_2F_Text_Obj1_Intro:
	.string "¡Hoy toca combate de altura!$"

KantoTrainerTower_2F_Text_Obj1_Defeat:
	.string "¡Me he quedado sin aliento!$"

KantoTrainerTower_2F_Text_Obj1_After:
	.string "Desde las ventanas se ve todo el\n"
	.string "ARCHI7.$"

KantoTrainerTower_2F_Text_Obj2_Intro:
	.string "He montado la tienda en el segundo piso.\n"
	.string "¡Aquí no me echa nadie!$"

KantoTrainerTower_2F_Text_Obj2_Defeat:
	.string "Vale, vale, ya recojo...$"

KantoTrainerTower_2F_Text_Obj2_After:
	.string "Mañana subiré un piso más.$"

KantoTrainerTower_2F_Text_Obj3_Intro:
	.string "¡Huah! ¡Mis puños no conocen el miedo!$"

KantoTrainerTower_2F_Text_Obj3_Defeat:
	.string "¡Uf! ¡Buen golpe!$"

KantoTrainerTower_2F_Text_Obj3_After:
	.string "La fuerza sin técnica no sirve de nada.$"

