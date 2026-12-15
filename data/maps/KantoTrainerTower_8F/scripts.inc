@ KantoTrainerTower_8F: generado por tools/kanto/convert.py a partir de TrainerTower_8F_Frlg. No editar a mano.
KantoTrainerTower_8F_MapScripts::
	.byte 0

KantoTrainerTower_8F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TT_8A, KantoTrainerTower_8F_Text_Obj1_Intro, KantoTrainerTower_8F_Text_Obj1_Defeat
	msgbox KantoTrainerTower_8F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_8F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_TT_8B, KantoTrainerTower_8F_Text_Obj2_Intro, KantoTrainerTower_8F_Text_Obj2_Defeat
	msgbox KantoTrainerTower_8F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoTrainerTower_8F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_TT_8C, KantoTrainerTower_8F_Text_Obj3_Intro, KantoTrainerTower_8F_Text_Obj3_Defeat
	msgbox KantoTrainerTower_8F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end



KantoTrainerTower_8F_Text_Obj1_Intro:
	.string "El último piso. Más allá solo está el\n"
	.string "cielo.$"

KantoTrainerTower_8F_Text_Obj1_Defeat:
	.string "¡Qué fuerza tienes!$"

KantoTrainerTower_8F_Text_Obj1_After:
	.string "Sube. El dueño te espera en la azotea.$"

KantoTrainerTower_8F_Text_Obj2_Intro:
	.string "Nadie ha pasado de aquí esta semana.$"

KantoTrainerTower_8F_Text_Obj2_Defeat:
	.string "Bueno, ahora ya sí.$"

KantoTrainerTower_8F_Text_Obj2_After:
	.string "Enhorabuena, has superado la TORRE\n"
	.string "DESAFÍO.$"

KantoTrainerTower_8F_Text_Obj3_Intro:
	.string "Soy el último guardián de la TORRE. ¡En\n"
	.string "guardia!$"

KantoTrainerTower_8F_Text_Obj3_Defeat:
	.string "¡Increíble! ¡Eres la leyenda de la\n"
	.string "TORRE!$"

KantoTrainerTower_8F_Text_Obj3_After:
	.string "Vuelve cuando quieras. Siempre estaré\n"
	.string "aquí.$"

