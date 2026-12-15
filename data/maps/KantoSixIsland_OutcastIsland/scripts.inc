@ KantoSixIsland_OutcastIsland: generado por tools/kanto/convert.py a partir de SixIsland_OutcastIsland_Frlg. No editar a mano.
KantoSixIsland_OutcastIsland_MapScripts::
	.byte 0

KantoSixIsland_OutcastIsland_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_GRUNT_52, KantoSixIsland_OutcastIsland_Text_Obj0_Intro, KantoSixIsland_OutcastIsland_Text_Obj0_Defeat
	msgbox KantoSixIsland_OutcastIsland_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_OutcastIsland_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_TYLOR, KantoSixIsland_OutcastIsland_Text_Obj1_Intro, KantoSixIsland_OutcastIsland_Text_Obj1_Defeat
	msgbox KantoSixIsland_OutcastIsland_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_OutcastIsland_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_MYMO, KantoSixIsland_OutcastIsland_Text_Obj2_Intro, KantoSixIsland_OutcastIsland_Text_Obj2_Defeat
	msgbox KantoSixIsland_OutcastIsland_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_OutcastIsland_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_NICOLE, KantoSixIsland_OutcastIsland_Text_Obj3_Intro, KantoSixIsland_OutcastIsland_Text_Obj3_Defeat
	msgbox KantoSixIsland_OutcastIsland_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_OutcastIsland_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_AVA, KantoSixIsland_OutcastIsland_Text_Obj4_Intro, KantoSixIsland_OutcastIsland_Text_Obj4_Defeat
	msgbox KantoSixIsland_OutcastIsland_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_OutcastIsland_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_GEB, KantoSixIsland_OutcastIsland_Text_Obj5_Intro, KantoSixIsland_OutcastIsland_Text_Obj5_Defeat
	msgbox KantoSixIsland_OutcastIsland_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoSixIsland_OutcastIsland_EventScript_Obj6::
	finditem ITEM_PP_UP
	end



KantoSixIsland_OutcastIsland_Text_Obj0_Intro:
	.string "Por aquí no hay ni un sólo POKéMON raro.\n"
	.string "¡Ni uno!\p"
	.string "¡Estoy hasta el gorro de buscar! ¡Te ha\n"
	.string "tocado pagar el mosqueo, lo siento!$"

KantoSixIsland_OutcastIsland_Text_Obj0_Defeat:
	.string "¡¿Qué?!$"

KantoSixIsland_OutcastIsland_Text_Obj0_After:
	.string "Tú no has visto ningún POKéMON raro,\n"
	.string "¿no?$"

KantoSixIsland_OutcastIsland_Text_Obj1_Intro:
	.string "¡Qué mala suerte tengo hoy! ¡Igual la\n"
	.string "cosa cambia si luchamos!$"

KantoSixIsland_OutcastIsland_Text_Obj1_Defeat:
	.string "Nada, hoy no es mi día.$"

KantoSixIsland_OutcastIsland_Text_Obj1_After:
	.string "¡Pero es que no puedo volver a casa con\n"
	.string "las manos vacías!$"

KantoSixIsland_OutcastIsland_Text_Obj2_Intro:
	.string "Ufff... Ufff...\p"
	.string "Vengo nadando desde el PUERTO de ISLA\n"
	.string "EXTA sin parar.$"

KantoSixIsland_OutcastIsland_Text_Obj2_Defeat:
	.string "Ufff... Ufff...$"

KantoSixIsland_OutcastIsland_Text_Obj2_After:
	.string "Voy por la mitad... Y ya no puedo más...$"

KantoSixIsland_OutcastIsland_Text_Obj3_Intro:
	.string "No es fácil sacar POKéMON mientras se\n"
	.string "nada, ¿lo sabías?$"

KantoSixIsland_OutcastIsland_Text_Obj3_Defeat:
	.string "He perdido, pero seguro que nadando no\n"
	.string "me ganas.$"

KantoSixIsland_OutcastIsland_Text_Obj3_After:
	.string "¿Vas a la isla que hay al norte? Yo no vi\n"
	.string "nada de interés.$"

KantoSixIsland_OutcastIsland_Text_Obj4_Intro:
	.string "ALI: ¡Vamos a echarnos un combate\n"
	.string "disfrutando de la brisa marina!$"

KantoSixIsland_OutcastIsland_Text_Obj4_Defeat:
	.string "ALI: ¡Eres increíble! ¡Además no te hace\n"
	.string "falta nadie de apoyo!$"

KantoSixIsland_OutcastIsland_Text_Obj4_After:
	.string "ALI: Prefiero mil veces el mar antes que\n"
	.string "la piscina.$"

KantoSixIsland_OutcastIsland_Text_Obj5_Intro:
	.string "ROS: Hermanita, ¡ayuda! ¡Lucha conmigo!$"

KantoSixIsland_OutcastIsland_Text_Obj5_Defeat:
	.string "ROS: Hermanita, ¡qué fuerte es!$"

KantoSixIsland_OutcastIsland_Text_Obj5_After:
	.string "ROS: Yo me agarro a mi hermanita, porque\n"
	.string "no hago pie.$"

