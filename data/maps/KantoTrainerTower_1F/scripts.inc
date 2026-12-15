@ KantoTrainerTower_1F: generado por tools/kanto/convert.py a partir de TrainerTower_1F_Frlg. No editar a mano.
KantoTrainerTower_1F_MapScripts::
	.byte 0

KantoTrainerTower_1F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TT_1A, KantoTrainerTower_1F_Text_Obj1_Intro, KantoTrainerTower_1F_Text_Obj1_Defeat
	msgbox KantoTrainerTower_1F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_1F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_TT_1B, KantoTrainerTower_1F_Text_Obj2_Intro, KantoTrainerTower_1F_Text_Obj2_Defeat
	msgbox KantoTrainerTower_1F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_1F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_TT_1C, KantoTrainerTower_1F_Text_Obj3_Intro, KantoTrainerTower_1F_Text_Obj3_Defeat
	msgbox KantoTrainerTower_1F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end



KantoTrainerTower_1F_Text_Obj1_Intro:
	.string "¡Bienvenido a la TORRE DESAFÍO! Yo soy\n"
	.string "la primera prueba.$"

KantoTrainerTower_1F_Text_Obj1_Defeat:
	.string "¡Has pasado la primera prueba!$"

KantoTrainerTower_1F_Text_Obj1_After:
	.string "Arriba los ENTRENADORES son cada vez\n"
	.string "más duros.$"

KantoTrainerTower_1F_Text_Obj2_Intro:
	.string "¡Mis POKéMON son monísimos y\n"
	.string "fortísimos!$"

KantoTrainerTower_1F_Text_Obj2_Defeat:
	.string "¡Ay, mis niños!$"

KantoTrainerTower_1F_Text_Obj2_After:
	.string "Subir hasta la azotea no es nada fácil,\n"
	.string "¿eh?$"

KantoTrainerTower_1F_Text_Obj3_Intro:
	.string "¡Subo las escaleras de la TORRE para\n"
	.string "entrenar las piernas!$"

KantoTrainerTower_1F_Text_Obj3_Defeat:
	.string "¡Me fallan las rodillas!$"

KantoTrainerTower_1F_Text_Obj3_After:
	.string "¡Las escaleras son peores que los\n"
	.string "combates!$"

