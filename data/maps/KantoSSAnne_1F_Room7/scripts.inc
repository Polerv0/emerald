@ KantoSSAnne_1F_Room7: generado por tools/kanto/convert.py a partir de SSAnne_1F_Room7_Frlg. No editar a mano.
KantoSSAnne_1F_Room7_MapScripts::
	.byte 0

KantoSSAnne_1F_Room7_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_THOMAS, KantoSSAnne_1F_Room7_Text_Obj0_Intro, KantoSSAnne_1F_Room7_Text_Obj0_Defeat
	msgbox KantoSSAnne_1F_Room7_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end



KantoSSAnne_1F_Room7_Text_Obj0_Intro:
	.string "¡Viajo solo!\p"
	.string "¡Mis POKéMON son mis únicos amigos!$"

KantoSSAnne_1F_Room7_Text_Obj0_Defeat:
	.string "¡Oh! ¡Mis amigos!$"

KantoSSAnne_1F_Room7_Text_Obj0_After:
	.string "¡Deberías portarte bien con los amigos!$"

