@ KantoRoute9: generado por tools/kanto/convert.py a partir de Route9_Frlg. No editar a mano.
KantoRoute9_MapScripts::
	.byte 0

KantoRoute9_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_ALICIA, KantoRoute9_Text_Obj0_Intro, KantoRoute9_Text_Obj0_Defeat
	msgbox KantoRoute9_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute9_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_JEREMY, KantoRoute9_Text_Obj1_Intro, KantoRoute9_Text_Obj1_Defeat
	msgbox KantoRoute9_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRoute9_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_CHRIS, KantoRoute9_Text_Obj3_Intro, KantoRoute9_Text_Obj3_Defeat
	msgbox KantoRoute9_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoRoute9_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_CONNER, KantoRoute9_Text_Obj5_Intro, KantoRoute9_Text_Obj5_Defeat
	msgbox KantoRoute9_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoRoute9_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_BRICE, KantoRoute9_Text_Obj6_Intro, KantoRoute9_Text_Obj6_Defeat
	msgbox KantoRoute9_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRoute9_EventScript_Obj7::
	trainerbattle_single TRAINER_KANTO_CAITLIN, KantoRoute9_Text_Obj7_Intro, KantoRoute9_Text_Obj7_Defeat
	msgbox KantoRoute9_Text_Obj7_After, MSGBOX_AUTOCLOSE
	end

KantoRoute9_EventScript_Obj10::
	finditem ITEM_TM40
	end

KantoRoute9_EventScript_Obj11::
	finditem ITEM_FULL_HEAL
	end

KantoRoute9_EventScript_Sign0::
	msgbox KantoRoute9_Text_Sign0, MSGBOX_SIGN
	end



KantoRoute9_Text_Obj0_Intro:
	.string "¡Vengo de excursión al TÚNEL ROCA!$"

KantoRoute9_Text_Obj0_Defeat:
	.string "¡Se acabó la excursión!$"

KantoRoute9_Text_Obj0_After:
	.string "Lleva repelentes al túnel, hay muchos\n"
	.string "POKéMON.$"

KantoRoute9_Text_Obj1_Intro:
	.string "¡Las montañas me han hecho fuerte como\n"
	.string "una roca!$"

KantoRoute9_Text_Obj1_Defeat:
	.string "¡Me he desmoronado!$"

KantoRoute9_Text_Obj1_After:
	.string "El TÚNEL ROCA está al este.$"

KantoRoute9_Text_Obj3_Intro:
	.string "¡Acampo aquí todas las semanas!\n"
	.string "¡Combate!$"

KantoRoute9_Text_Obj3_Defeat:
	.string "¡Se me ha apagado la hoguera!$"

KantoRoute9_Text_Obj3_After:
	.string "Desde aquí se ve el TÚNEL ROCA.$"

KantoRoute9_Text_Obj5_Intro:
	.string "¡Mis bichos han crecido muchísimo!$"

KantoRoute9_Text_Obj5_Defeat:
	.string "¡Mis bichos!$"

KantoRoute9_Text_Obj5_After:
	.string "Tendré que buscar bichos todavía más\n"
	.string "grandes.$"

KantoRoute9_Text_Obj6_Intro:
	.string "¡Eh, CAMPEÓN! ¿Te atreves con un\n"
	.string "montañero?$"

KantoRoute9_Text_Obj6_Defeat:
	.string "¡Qué avalancha!$"

KantoRoute9_Text_Obj6_After:
	.string "Sigue hacia el este y llegarás a la RUTA\n"
	.string "10.$"

KantoRoute9_Text_Obj7_Intro:
	.string "¡Mis POKéMON y yo hemos subido todas\n"
	.string "las montañas de KANTO!$"

KantoRoute9_Text_Obj7_Defeat:
	.string "¡Qué bajón!$"

KantoRoute9_Text_Obj7_After:
	.string "Aún me queda mucho por subir.$"

KantoRoute9_Text_Sign0:
	.string "RUTA 9\p"
	.string "CIUDAD CELESTE - TÚNEL ROCA$"

