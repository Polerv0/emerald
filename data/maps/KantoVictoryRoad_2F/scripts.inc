@ KantoVictoryRoad_2F: generado por tools/kanto/convert.py a partir de VictoryRoad_2F_Frlg. No editar a mano.
KantoVictoryRoad_2F_MapScripts::
	.byte 0

KantoVictoryRoad_2F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_DAWSON, KantoVictoryRoad_2F_Text_Obj0_Intro, KantoVictoryRoad_2F_Text_Obj0_Defeat
	msgbox KantoVictoryRoad_2F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoVictoryRoad_2F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_DAISUKE, KantoVictoryRoad_2F_Text_Obj1_Intro, KantoVictoryRoad_2F_Text_Obj1_Defeat
	msgbox KantoVictoryRoad_2F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoVictoryRoad_2F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_VINCENT, KantoVictoryRoad_2F_Text_Obj3_Intro, KantoVictoryRoad_2F_Text_Obj3_Defeat
	msgbox KantoVictoryRoad_2F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoVictoryRoad_2F_EventScript_Obj6::
	finditem ITEM_PP_MAX
	end

KantoVictoryRoad_2F_EventScript_Obj7::
	finditem ITEM_FULL_RESTORE
	end



KantoVictoryRoad_2F_Text_Obj0_Intro:
	.string "¡Mis POKéMON son los más raros de la\n"
	.string "CALLE VICTORIA!$"

KantoVictoryRoad_2F_Text_Obj0_Defeat:
	.string "¡Mis rarezas!$"

KantoVictoryRoad_2F_Text_Obj0_After:
	.string "Debería capturar POKéMON más fuertes.$"

KantoVictoryRoad_2F_Text_Obj1_Intro:
	.string "¡Entreno en la oscuridad para endurecer\n"
	.string "el espíritu!$"

KantoVictoryRoad_2F_Text_Obj1_Defeat:
	.string "¡Mi espíritu!$"

KantoVictoryRoad_2F_Text_Obj1_After:
	.string "El ALTO MANDO es todavía más duro.$"

KantoVictoryRoad_2F_Text_Obj3_Intro:
	.string "¡Mis POKéMON están domados para ganar!$"

KantoVictoryRoad_2F_Text_Obj3_Defeat:
	.string "¡Se han rebelado!$"

KantoVictoryRoad_2F_Text_Obj3_After:
	.string "Ya casi estás en la MESETA AÑIL.$"

