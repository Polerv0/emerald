@ KantoRoute24: generado por tools/kanto/convert.py a partir de Route24_Frlg. No editar a mano.
KantoRoute24_MapScripts::
	.byte 0

KantoRoute24_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_ETHAN, KantoRoute24_Text_Obj1_Intro, KantoRoute24_Text_Obj1_Defeat
	msgbox KantoRoute24_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRoute24_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_RELI, KantoRoute24_Text_Obj2_Intro, KantoRoute24_Text_Obj2_Defeat
	msgbox KantoRoute24_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute24_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_TIMMY, KantoRoute24_Text_Obj3_Intro, KantoRoute24_Text_Obj3_Defeat
	msgbox KantoRoute24_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoRoute24_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_ALI, KantoRoute24_Text_Obj4_Intro, KantoRoute24_Text_Obj4_Defeat
	msgbox KantoRoute24_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRoute24_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_CALE, KantoRoute24_Text_Obj5_Intro, KantoRoute24_Text_Obj5_Defeat
	msgbox KantoRoute24_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoRoute24_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_SHANE, KantoRoute24_Text_Obj6_Intro, KantoRoute24_Text_Obj6_Defeat
	msgbox KantoRoute24_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRoute24_EventScript_Obj7::
	finditem ITEM_NUGGET
	end



KantoRoute24_Text_Obj1_Intro:
	.string "¡Esto es el PUENTE PEPITA! ¡Vence a los\n"
	.string "cinco y tendrás premio!$"

KantoRoute24_Text_Obj1_Defeat:
	.string "¡Primero de cinco!$"

KantoRoute24_Text_Obj1_After:
	.string "Aún te quedan cuatro.$"

KantoRoute24_Text_Obj2_Intro:
	.string "¡Soy la segunda del PUENTE PEPITA!$"

KantoRoute24_Text_Obj2_Defeat:
	.string "¡Uy! ¡Qué rapidez!$"

KantoRoute24_Text_Obj2_After:
	.string "Quedan tres. ¡Ánimo!$"

KantoRoute24_Text_Obj3_Intro:
	.string "¡Tercero del PUENTE! ¡No pasarás!$"

KantoRoute24_Text_Obj3_Defeat:
	.string "¡Has pasado!$"

KantoRoute24_Text_Obj3_After:
	.string "Solo dos más.$"

KantoRoute24_Text_Obj4_Intro:
	.string "¡Cuarta del PUENTE! ¡Prepárate!$"

KantoRoute24_Text_Obj4_Defeat:
	.string "¡No me lo puedo creer!$"

KantoRoute24_Text_Obj4_After:
	.string "El último es el más fuerte.$"

KantoRoute24_Text_Obj5_Intro:
	.string "¡Soy el último del PUENTE PEPITA!$"

KantoRoute24_Text_Obj5_Defeat:
	.string "¡Has superado el PUENTE!$"

KantoRoute24_Text_Obj5_After:
	.string "Al final del camino hay una PEPITA\n"
	.string "esperándote.$"

KantoRoute24_Text_Obj6_Intro:
	.string "¡Eh! ¿Te has saltado el PUENTE?\n"
	.string "¡Combate conmigo!$"

KantoRoute24_Text_Obj6_Defeat:
	.string "¡Vale, vale, no te has saltado nada!$"

KantoRoute24_Text_Obj6_After:
	.string "La RUTA 25 lleva a la casa de BILL.$"

