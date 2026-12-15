@ KantoSSAnne_2F_Room2: generado por tools/kanto/convert.py a partir de SSAnne_2F_Room2_Frlg. No editar a mano.
KantoSSAnne_2F_Room2_MapScripts::
	.byte 0

KantoSSAnne_2F_Room2_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_DALE, KantoSSAnne_2F_Room2_Text_Obj0_Intro, KantoSSAnne_2F_Room2_Text_Obj0_Defeat
	msgbox KantoSSAnne_2F_Room2_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_2F_Room2_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_BROOKS, KantoSSAnne_2F_Room2_Text_Obj1_Intro, KantoSSAnne_2F_Room2_Text_Obj1_Defeat
	msgbox KantoSSAnne_2F_Room2_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_2F_Room2_EventScript_Obj2::
	finditem ITEM_STAR_PIECE
	end



KantoSSAnne_2F_Room2_Text_Obj0_Intro:
	.string "¡Mira lo que he pescado!$"

KantoSSAnne_2F_Room2_Text_Obj0_Defeat:
	.string "¡Estoy acabado!$"

KantoSSAnne_2F_Room2_Text_Obj0_After:
	.string "¿Una fiesta?\p"
	.string "La fiesta del crucero debe de haber\n"
	.string "terminado.$"

KantoSSAnne_2F_Room2_Text_Obj1_Intro:
	.string "¡Competir contra los jóvenes me\n"
	.string "mantiene como un chaval!$"

KantoSSAnne_2F_Room2_Text_Obj1_Defeat:
	.string "¡Buena pelea! ¡Vuelvo a sentirme joven!$"

KantoSSAnne_2F_Room2_Text_Obj1_After:
	.string "¡Hace 15 años, yo habría ganado!$"

