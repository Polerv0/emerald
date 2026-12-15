@ KantoSSAnne_B1F_Room4: generado por tools/kanto/convert.py a partir de SSAnne_B1F_Room4_Frlg. No editar a mano.
KantoSSAnne_B1F_Room4_MapScripts::
	.byte 0

KantoSSAnne_B1F_Room4_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_DUNCAN, KantoSSAnne_B1F_Room4_Text_Obj0_Intro, KantoSSAnne_B1F_Room4_Text_Obj0_Defeat
	msgbox KantoSSAnne_B1F_Room4_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSSAnne_B1F_Room4_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_LEONARD, KantoSSAnne_B1F_Room4_Text_Obj1_Intro, KantoSSAnne_B1F_Room4_Text_Obj1_Defeat
	msgbox KantoSSAnne_B1F_Room4_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end



KantoSSAnne_B1F_Room4_Text_Obj0_Intro:
	.string "¡Está en juego mi fama de marinero!$"

KantoSSAnne_B1F_Room4_Text_Obj0_Defeat:
	.string "¡Menuda paliza!$"

KantoSSAnne_B1F_Room4_Text_Obj0_After:
	.string "¿Viste al GURÚ de los PESCADORES en\n"
	.string "CIUDAD CARMÍN?$"

KantoSSAnne_B1F_Room4_Text_Obj1_Intro:
	.string "¡Ya sabes lo que dicen sobre los\n"
	.string "marineros y las peleas!$"

KantoSSAnne_B1F_Room4_Text_Obj1_Defeat:
	.string "¡Has peleado muy bien, sí, sí!$"

KantoSSAnne_B1F_Room4_Text_Obj1_After:
	.string "¡Ajá! ¿Quieres unirte a los marineros?$"

