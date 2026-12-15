@ KantoSSAnne_1F_Room5: generado por tools/kanto/convert.py a partir de SSAnne_1F_Room5_Frlg. No editar a mano.
KantoSSAnne_1F_Room5_MapScripts::
	.byte 0

KantoSSAnne_1F_Room5_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_ARTHUR, KantoSSAnne_1F_Room5_Text_Obj0_Intro, KantoSSAnne_1F_Room5_Text_Obj0_Defeat
	msgbox KantoSSAnne_1F_Room5_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end



KantoSSAnne_1F_Room5_Text_Obj0_Intro:
	.string "¡Oye, tú, impertinente! ¿Cómo te\n"
	.string "atreves a entrar aquí?$"

KantoSSAnne_1F_Room5_Text_Obj0_Defeat:
	.string "¡Oye! ¡¡No tienes educación!!$"

KantoSSAnne_1F_Room5_Text_Obj0_After:
	.string "¡Me gustaría que me dejaras solo!\n"
	.string "¡¡Fuera de aquí!!$"

