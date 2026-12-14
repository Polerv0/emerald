@ KantoRoute25: generado por tools/kanto/convert.py a partir de Route25_Frlg. No editar a mano.
KantoRoute25_MapScripts::
	.byte 0

KantoRoute25_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_FRANKLIN, KantoRoute25_Text_Obj0_Intro, KantoRoute25_Text_Obj0_Defeat
	msgbox KantoRoute25_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute25_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_KELSEY, KantoRoute25_Text_Obj4_Intro, KantoRoute25_Text_Obj4_Defeat
	msgbox KantoRoute25_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRoute25_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_NOB, KantoRoute25_Text_Obj5_Intro, KantoRoute25_Text_Obj5_Defeat
	msgbox KantoRoute25_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoRoute25_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_FLINT, KantoRoute25_Text_Obj6_Intro, KantoRoute25_Text_Obj6_Defeat
	msgbox KantoRoute25_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRoute25_EventScript_Obj8::
	trainerbattle_single TRAINER_KANTO_HALEY, KantoRoute25_Text_Obj8_Intro, KantoRoute25_Text_Obj8_Defeat
	msgbox KantoRoute25_Text_Obj8_After, MSGBOX_AUTOCLOSE
	end

KantoRoute25_EventScript_Obj9::
	finditem ITEM_MAX_ELIXIR
	end

KantoRoute25_EventScript_Obj11::
	msgbox KantoRoute25_Text_Obj11, MSGBOX_NPC
	end

KantoRoute25_EventScript_Obj12::
	msgbox KantoRoute25_Text_Obj12, MSGBOX_NPC
	end

KantoRoute25_EventScript_Sign0::
	msgbox KantoRoute25_Text_Sign0, MSGBOX_SIGN
	end



KantoRoute25_Text_Obj0_Intro:
	.string "¡Desde aquí se ve todo el mar! ¡Y a un\n"
	.string "rival!$"

KantoRoute25_Text_Obj0_Defeat:
	.string "¡Me has dejado sin vistas!$"

KantoRoute25_Text_Obj0_After:
	.string "Sube a lo alto de una montaña alguna\n"
	.string "vez. Merece la pena.$"

KantoRoute25_Text_Obj4_Intro:
	.string "¡Estoy de picnic! ¿Un combate de\n"
	.string "postre?$"

KantoRoute25_Text_Obj4_Defeat:
	.string "¡Ay, mi picnic!$"

KantoRoute25_Text_Obj4_After:
	.string "Bueno, sigo comiendo.$"

KantoRoute25_Text_Obj5_Intro:
	.string "¡Mis POKéMON de roca son mi orgullo!$"

KantoRoute25_Text_Obj5_Defeat:
	.string "¡Hecho polvo!$"

KantoRoute25_Text_Obj5_After:
	.string "Volveré a la montaña a entrenar.$"

KantoRoute25_Text_Obj6_Intro:
	.string "¡Acampo aquí para ver el atardecer!\n"
	.string "Pero antes…$"

KantoRoute25_Text_Obj6_Defeat:
	.string "¡Qué atardecer más triste!$"

KantoRoute25_Text_Obj6_After:
	.string "Al menos las vistas son bonitas.$"

KantoRoute25_Text_Obj8_Intro:
	.string "¡Voy a visitar a BILL! … Ah, ¿que no\n"
	.string "está?$"

KantoRoute25_Text_Obj8_Defeat:
	.string "¡Encima pierdo!$"

KantoRoute25_Text_Obj8_After:
	.string "Bueno, volveré otro día.$"

KantoRoute25_Text_Obj11:
	.string "BILL se ha ido de viaje a las ISLAS\n"
	.string "SETE.\p"
	.string "¡Qué envidia!$"

KantoRoute25_Text_Obj12:
	.string "Soy amigo de BILL. Le estoy cuidando la\n"
	.string "casa.\p"
	.string "Lo siento, no puedes pasar.$"

KantoRoute25_Text_Sign0:
	.string "CASA DE BILL\p"
	.string "Investigador POKéMON. Ahora mismo de\n"
	.string "viaje.$"

