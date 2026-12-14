@ KantoRoute4: generado por tools/kanto/convert.py a partir de Route4_Frlg. No editar a mano.
KantoRoute4_MapScripts::
	.byte 0

KantoRoute4_EventScript_Obj0::
	msgbox KantoRoute4_Text_Obj0, MSGBOX_NPC
	end

KantoRoute4_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_CRISSY, KantoRoute4_Text_Obj1_Intro, KantoRoute4_Text_Obj1_Defeat
	msgbox KantoRoute4_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRoute4_EventScript_Obj2::
	finditem ITEM_PP_UP
	end

KantoRoute4_EventScript_Obj3::
	msgbox KantoRoute4_Text_Obj3, MSGBOX_NPC
	end

KantoRoute4_EventScript_Obj4::
	msgbox KantoRoute4_Text_Obj4, MSGBOX_NPC
	end

KantoRoute4_EventScript_Obj5::
	msgbox KantoRoute4_Text_Obj5, MSGBOX_NPC
	end

KantoRoute4_EventScript_Sign0::
	msgbox KantoRoute4_Text_Sign0, MSGBOX_SIGN
	end

KantoRoute4_EventScript_Sign1::
	msgbox KantoRoute4_Text_Sign1, MSGBOX_SIGN
	end



KantoRoute4_Text_Obj0:
	.string "Uf… Cruzar el MONTE MOON me ha dejado\n"
	.string "agotada.\p"
	.string "¡Menos mal que hay un CENTRO POKéMON a\n"
	.string "la salida!$"

KantoRoute4_Text_Obj1_Intro:
	.string "¡Vengo de CIUDAD CELESTE a entrenar!\n"
	.string "¿Combatimos?$"

KantoRoute4_Text_Obj1_Defeat:
	.string "¡Qué fuerte eres!$"

KantoRoute4_Text_Obj1_After:
	.string "MISTY es todavía más fuerte que tú…\n"
	.string "creo.$"

KantoRoute4_Text_Obj3:
	.string "¡Mi padre dice que en CIUDAD CELESTE\n"
	.string "hay una cueva llena de POKéMON\l"
	.string "fortísimos!$"

KantoRoute4_Text_Obj4:
	.string "¡Hah! ¡Mi puño es tan fuerte como una\n"
	.string "roca!\p"
	.string "… Pero no tanto como los POKéMON de\n"
	.string "BROCK.$"

KantoRoute4_Text_Obj5:
	.string "¡Hah! ¡Mi patada lo destroza todo!\p"
	.string "… Bueno, casi todo.$"

KantoRoute4_Text_Sign0:
	.string "MONTE MOON\p"
	.string "Entrada al túnel$"

KantoRoute4_Text_Sign1:
	.string "RUTA 4\p"
	.string "MONTE MOON - CIUDAD CELESTE$"

