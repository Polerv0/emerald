@ KantoRoute11: generado por tools/kanto/convert.py a partir de Route11_Frlg. No editar a mano.
KantoRoute11_MapScripts::
	.byte 0

KantoRoute11_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_EDDIE, KantoRoute11_Text_Obj0_Intro, KantoRoute11_Text_Obj0_Defeat
	msgbox KantoRoute11_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute11_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_HUGO, KantoRoute11_Text_Obj1_Intro, KantoRoute11_Text_Obj1_Defeat
	msgbox KantoRoute11_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRoute11_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_DILLON, KantoRoute11_Text_Obj2_Intro, KantoRoute11_Text_Obj2_Defeat
	msgbox KantoRoute11_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute11_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_DAVE, KantoRoute11_Text_Obj3_Intro, KantoRoute11_Text_Obj3_Defeat
	msgbox KantoRoute11_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoRoute11_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_JASPER, KantoRoute11_Text_Obj4_Intro, KantoRoute11_Text_Obj4_Defeat
	msgbox KantoRoute11_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRoute11_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_DARIAN, KantoRoute11_Text_Obj5_Intro, KantoRoute11_Text_Obj5_Defeat
	msgbox KantoRoute11_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoRoute11_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_BRAXTON, KantoRoute11_Text_Obj6_Intro, KantoRoute11_Text_Obj6_Defeat
	msgbox KantoRoute11_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRoute11_EventScript_Obj7::
	trainerbattle_single TRAINER_KANTO_YASU, KantoRoute11_Text_Obj7_Intro, KantoRoute11_Text_Obj7_Defeat
	msgbox KantoRoute11_Text_Obj7_After, MSGBOX_AUTOCLOSE
	end

KantoRoute11_EventScript_Obj8::
	trainerbattle_single TRAINER_KANTO_DIRK, KantoRoute11_Text_Obj8_Intro, KantoRoute11_Text_Obj8_Defeat
	msgbox KantoRoute11_Text_Obj8_After, MSGBOX_AUTOCLOSE
	end

KantoRoute11_EventScript_Obj9::
	trainerbattle_single TRAINER_KANTO_BERNIE, KantoRoute11_Text_Obj9_Intro, KantoRoute11_Text_Obj9_Defeat
	msgbox KantoRoute11_Text_Obj9_After, MSGBOX_AUTOCLOSE
	end

KantoRoute11_EventScript_Obj10::
	finditem ITEM_HP_UP
	end

KantoRoute11_EventScript_Obj11::
	finditem ITEM_ULTRA_BALL
	end

KantoRoute11_EventScript_Obj12::
	finditem ITEM_MAX_REPEL
	end

KantoRoute11_EventScript_Sign0::
	msgbox KantoRoute11_Text_Sign0, MSGBOX_SIGN
	end



KantoRoute11_Text_Obj0_Intro:
	.string "¡Vamos allá, pero no hagas trampas!$"

KantoRoute11_Text_Obj0_Defeat:
	.string "¿Qué? ¡No puede ser!$"

KantoRoute11_Text_Obj0_After:
	.string "¡He hecho lo que he podido! ¡Y no me\n"
	.string "arrepiento!$"

KantoRoute11_Text_Obj1_Intro:
	.string "¡Gana, pierde o empata!$"

KantoRoute11_Text_Obj1_Defeat:
	.string "¡Vale! ¡Has ganado!$"

KantoRoute11_Text_Obj1_After:
	.string "¡Los POKéMON son vida! ¡Y vivir es jugar!$"

KantoRoute11_Text_Obj2_Intro:
	.string "¡Me acabo de hacer ENTRENADOR! ¡Pero\n"
	.string "creo que puedo ganar!$"

KantoRoute11_Text_Obj2_Defeat:
	.string "¡Mis POKéMON han perdido!$"

KantoRoute11_Text_Obj2_After:
	.string "¿Qué quieres? ¡Déjame en paz!$"

KantoRoute11_Text_Obj3_Intro:
	.string "¡Mis POKéMON ya deberían estar listos!$"

KantoRoute11_Text_Obj3_Defeat:
	.string "¡Soy demasiado joven!$"

KantoRoute11_Text_Obj3_After:
	.string "¡Voy a buscarme unos más fuertes!$"

KantoRoute11_Text_Obj4_Intro:
	.string "¡Competición! ¡No me canso de competir!$"

KantoRoute11_Text_Obj4_Defeat:
	.string "¡He perdido la oportunidad!$"

KantoRoute11_Text_Obj4_After:
	.string "¡No se puede ser cobarde en el mundo de\n"
	.string "los POKéMON!$"

KantoRoute11_Text_Obj5_Intro:
	.string "Nunca he ganado…$"

KantoRoute11_Text_Obj5_Defeat:
	.string "Lo veía venir…$"

KantoRoute11_Text_Obj5_After:
	.string "Has tenido mucha suerte.$"

KantoRoute11_Text_Obj6_Intro:
	.string "¡Cuidado! ¡Estoy colocando unos cables!$"

KantoRoute11_Text_Obj6_Defeat:
	.string "¡Electrizante!$"

KantoRoute11_Text_Obj6_After:
	.string "¡Di a todos que ahorren energía!$"

KantoRoute11_Text_Obj7_Intro:
	.string "¡Soy el mejor de mi clase!$"

KantoRoute11_Text_Obj7_Defeat:
	.string "¡Vaya! ¡Mis POKéMON deberían ser más\n"
	.string "fuertes!$"

KantoRoute11_Text_Obj7_After:
	.string "Hay un POKéMON muy gordo que duerme en\n"
	.string "la RUTA 16.\p"
	.string "Seguro que es muy fuerte.$"

KantoRoute11_Text_Obj8_Intro:
	.string "¡Ja, ja, ja! ¡No he perdido nunca!$"

KantoRoute11_Text_Obj8_Defeat:
	.string "¡La primera vez que pierdo!$"

KantoRoute11_Text_Obj8_After:
	.string "¡Has tenido mucha suerte!$"

KantoRoute11_Text_Obj9_Intro:
	.string "¡Cuidado con esos cables!$"

KantoRoute11_Text_Obj9_Defeat:
	.string "¡Uaauu! ¡Vaya chispazo!$"

KantoRoute11_Text_Obj9_After:
	.string "¡Más vale que vuelva al trabajo!$"

KantoRoute11_Text_Sign0:
	.string "CUEVA DE DIGLETT$"

