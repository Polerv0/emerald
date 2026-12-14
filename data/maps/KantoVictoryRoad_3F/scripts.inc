@ KantoVictoryRoad_3F: generado por tools/kanto/convert.py a partir de VictoryRoad_3F_Frlg. No editar a mano.
KantoVictoryRoad_3F_MapScripts::
	.byte 0

KantoVictoryRoad_3F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_GEORGE, KantoVictoryRoad_3F_Text_Obj0_Intro, KantoVictoryRoad_3F_Text_Obj0_Defeat
	msgbox KantoVictoryRoad_3F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoVictoryRoad_3F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_ALEXA, KantoVictoryRoad_3F_Text_Obj1_Intro, KantoVictoryRoad_3F_Text_Obj1_Defeat
	msgbox KantoVictoryRoad_3F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoVictoryRoad_3F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_COLBY, KantoVictoryRoad_3F_Text_Obj2_Intro, KantoVictoryRoad_3F_Text_Obj2_Defeat
	msgbox KantoVictoryRoad_3F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoVictoryRoad_3F_EventScript_Obj4::
	finditem ITEM_MAX_REVIVE
	end

KantoVictoryRoad_3F_EventScript_Obj5::
	finditem ITEM_TM50
	end



KantoVictoryRoad_3F_Text_Obj0_Intro:
	.string "¡Soy el último obstáculo antes de la\n"
	.string "LIGA!$"

KantoVictoryRoad_3F_Text_Obj0_Defeat:
	.string "¡Obstáculo superado!$"

KantoVictoryRoad_3F_Text_Obj0_After:
	.string "La salida está al norte.$"

KantoVictoryRoad_3F_Text_Obj1_Intro:
	.string "¿Vas a la LIGA? ¡Primero tendrás que\n"
	.string "ganarme!$"

KantoVictoryRoad_3F_Text_Obj1_Defeat:
	.string "¡Me has ganado!$"

KantoVictoryRoad_3F_Text_Obj1_After:
	.string "Saluda a LANCE de mi parte.$"

KantoVictoryRoad_3F_Text_Obj2_Intro:
	.string "¡He fallado tres veces en la LIGA! ¡Pero\n"
	.string "contigo no fallaré!$"

KantoVictoryRoad_3F_Text_Obj2_Defeat:
	.string "¡Cuarta derrota!$"

KantoVictoryRoad_3F_Text_Obj2_After:
	.string "Tú tienes madera de CAMPEÓN.$"

