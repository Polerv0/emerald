@ KantoRoute6: generado por tools/kanto/convert.py a partir de Route6_Frlg. No editar a mano.
KantoRoute6_MapScripts::
	.byte 0

KantoRoute6_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_KEIGO, KantoRoute6_Text_Obj0_Intro, KantoRoute6_Text_Obj0_Defeat
	msgbox KantoRoute6_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute6_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_RICKY, KantoRoute6_Text_Obj1_Intro, KantoRoute6_Text_Obj1_Defeat
	msgbox KantoRoute6_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRoute6_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_NANCY, KantoRoute6_Text_Obj2_Intro, KantoRoute6_Text_Obj2_Defeat
	msgbox KantoRoute6_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute6_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_ISABELLE, KantoRoute6_Text_Obj4_Intro, KantoRoute6_Text_Obj4_Defeat
	msgbox KantoRoute6_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end



KantoRoute6_Text_Obj0_Intro:
	.string "¡He cazado un bicho buenísimo en esta\n"
	.string "ruta!$"

KantoRoute6_Text_Obj0_Defeat:
	.string "¡Mi bicho buenísimo!$"

KantoRoute6_Text_Obj0_After:
	.string "Tendré que seguir buscando.$"

KantoRoute6_Text_Obj1_Intro:
	.string "¡Mi novia y yo entrenamos juntos! ¡Te\n"
	.string "toca conmigo!$"

KantoRoute6_Text_Obj1_Defeat:
	.string "¡Qué vergüenza delante de ella!$"

KantoRoute6_Text_Obj1_After:
	.string "La próxima vez combatiremos en pareja.$"

KantoRoute6_Text_Obj2_Intro:
	.string "¿Has vencido a RICKY? ¡Ahora yo!$"

KantoRoute6_Text_Obj2_Defeat:
	.string "¡Los dos derrotados!$"

KantoRoute6_Text_Obj2_After:
	.string "Somos mejor equipo que combatientes…$"

KantoRoute6_Text_Obj4_Intro:
	.string "¡Hace un día precioso para combatir!$"

KantoRoute6_Text_Obj4_Defeat:
	.string "¡Se me ha nublado el día!$"

KantoRoute6_Text_Obj4_After:
	.string "CIUDAD CARMÍN está justo al sur.$"

