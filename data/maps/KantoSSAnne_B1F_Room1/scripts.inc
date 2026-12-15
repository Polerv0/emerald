@ KantoSSAnne_B1F_Room1: generado por tools/kanto/convert.py a partir de SSAnne_B1F_Room1_Frlg. No editar a mano.
KantoSSAnne_B1F_Room1_MapScripts::
	.byte 0

KantoSSAnne_B1F_Room1_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_BARNY, KantoSSAnne_B1F_Room1_Text_Obj0_Intro, KantoSSAnne_B1F_Room1_Text_Obj0_Defeat
	msgbox KantoSSAnne_B1F_Room1_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_B1F_Room1_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_PHILLIP, KantoSSAnne_B1F_Room1_Text_Obj1_Intro, KantoSSAnne_B1F_Room1_Text_Obj1_Defeat
	msgbox KantoSSAnne_B1F_Room1_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end



KantoSSAnne_B1F_Room1_Text_Obj0_Intro:
	.string "¡Eh, tú!\p"
	.string "¡No sé si eres de tierra o mar, pero para\n"
	.string "y habla conmigo!\p"
	.string "¡Todos mis POKéMON vienen del mar!$"

KantoSSAnne_B1F_Room1_Text_Obj0_Defeat:
	.string "¡Vaya! ¡He dejado que te escaparas!$"

KantoSSAnne_B1F_Room1_Text_Obj0_After:
	.string "¡Yo también te iba a hacer mi ayudante!$"

KantoSSAnne_B1F_Room1_Text_Obj1_Intro:
	.string "¡Como pierdas, caminarás por el tablón!$"

KantoSSAnne_B1F_Room1_Text_Obj1_Defeat:
	.string "¡Argh! ¡Derrotado por alguien más joven\n"
	.string "que yo!$"

KantoSSAnne_B1F_Room1_Text_Obj1_After:
	.string "A veces, algunas medusas caen dentro\n"
	.string "del barco.$"

