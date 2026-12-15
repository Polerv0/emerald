@ KantoSSAnne_2F_Room4: generado por tools/kanto/convert.py a partir de SSAnne_2F_Room4_Frlg. No editar a mano.
KantoSSAnne_2F_Room4_MapScripts::
	.byte 0

KantoSSAnne_2F_Room4_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_LAMAR, KantoSSAnne_2F_Room4_Text_Obj0_Intro, KantoSSAnne_2F_Room4_Text_Obj0_Defeat
	msgbox KantoSSAnne_2F_Room4_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_2F_Room4_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_DAWN, KantoSSAnne_2F_Room4_Text_Obj1_Intro, KantoSSAnne_2F_Room4_Text_Obj1_Defeat
	msgbox KantoSSAnne_2F_Room4_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_2F_Room4_EventScript_Obj2::
	finditem ITEM_PP_UP
	end



KantoSSAnne_2F_Room4_Text_Obj0_Intro:
	.string "¿Qué prefieres, un POKéMON fuerte o uno\n"
	.string "raro?$"

KantoSSAnne_2F_Room4_Text_Obj0_Defeat:
	.string "¡Debo felicitarte!$"

KantoSSAnne_2F_Room4_Text_Obj0_After:
	.string "¡Prefiero los POKéMON fuertes y raros!$"

KantoSSAnne_2F_Room4_Text_Obj1_Intro:
	.string "No te he visto en la fiesta.$"

KantoSSAnne_2F_Room4_Text_Obj1_Defeat:
	.string "¡Oye! ¡¡¡No había que ponerse así!!!$"

KantoSSAnne_2F_Room4_Text_Obj1_After:
	.string "¡Oh! ¡Adoro a tus fuertes POKéMON!$"

