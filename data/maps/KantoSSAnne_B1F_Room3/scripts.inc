@ KantoSSAnne_B1F_Room3: generado por tools/kanto/convert.py a partir de SSAnne_B1F_Room3_Frlg. No editar a mano.
KantoSSAnne_B1F_Room3_MapScripts::
	.byte 0

KantoSSAnne_B1F_Room3_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_DYLAN, KantoSSAnne_B1F_Room3_Text_Obj0_Intro, KantoSSAnne_B1F_Room3_Text_Obj0_Defeat
	msgbox KantoSSAnne_B1F_Room3_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_B1F_Room3_EventScript_Obj1::
	finditem ITEM_MAX_ETHER
	end



KantoSSAnne_B1F_Room3_Text_Obj0_Intro:
	.string "¡Me gusta la gente activa como tú!$"

KantoSSAnne_B1F_Room3_Text_Obj0_Defeat:
	.string "¡Argh! ¡He perdido!$"

KantoSSAnne_B1F_Room3_Text_Obj0_After:
	.string "Los POKéMON del mar viven en las\n"
	.string "profundidades. ¡Necesitarás una CAÑA!$"

