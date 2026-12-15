@ KantoSSAnne_1F_Room2: generado por tools/kanto/convert.py a partir de SSAnne_1F_Room2_Frlg. No editar a mano.
KantoSSAnne_1F_Room2_MapScripts::
	.byte 0

KantoSSAnne_1F_Room2_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_ANN, KantoSSAnne_1F_Room2_Text_Obj0_Intro, KantoSSAnne_1F_Room2_Text_Obj0_Defeat
	msgbox KantoSSAnne_1F_Room2_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_1F_Room2_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TYLER, KantoSSAnne_1F_Room2_Text_Obj1_Intro, KantoSSAnne_1F_Room2_Text_Obj1_Defeat
	msgbox KantoSSAnne_1F_Room2_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_1F_Room2_EventScript_Obj2::
	msgbox KantoSSAnne_1F_Room2_Text_Obj2, MSGBOX_NPC
	end

KantoSSAnne_1F_Room2_EventScript_Obj3::
	finditem ITEM_TM_SHADOW_BALL
	end



KantoSSAnne_1F_Room2_Text_Obj0_Intro:
	.string "¡He atrapado POKéMON por todo el mundo!$"

KantoSSAnne_1F_Room2_Text_Obj0_Defeat:
	.string "¡Vaya! ¡Con lo que he viajado por ellos!$"

KantoSSAnne_1F_Room2_Text_Obj0_After:
	.string "¡Les has hecho daño a mis pobres\n"
	.string "POKéMON!\p"
	.string "¡¡¡Y exijo que los cures en un CENTRO\n"
	.string "POKéMON!!!$"

KantoSSAnne_1F_Room2_Text_Obj1_Intro:
	.string "¡Me gustan los POKéMON! ¿Y a ti?$"

KantoSSAnne_1F_Room2_Text_Obj1_Defeat:
	.string "¡Guauu! ¡Eres genial!$"

KantoSSAnne_1F_Room2_Text_Obj1_After:
	.string "Seamos amigos, ¿vale?\p"
	.string "¡Y así podremos intercambiar POKéMON!$"

KantoSSAnne_1F_Room2_Text_Obj2:
	.string "¡Viajamos en crucero por todo el mundo!$"

