@ KantoMtEmber_Exterior: generado por tools/kanto/convert.py a partir de MtEmber_Exterior_Frlg. No editar a mano.
KantoMtEmber_Exterior_MapScripts::
	.byte 0

KantoMtEmber_Exterior_EventScript_Obj0::
	msgbox KantoMtEmber_Exterior_Text_Obj0, MSGBOX_NPC
	end

KantoMtEmber_Exterior_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_JOCELYN, KantoMtEmber_Exterior_Text_Obj3_Intro, KantoMtEmber_Exterior_Text_Obj3_Defeat
	msgbox KantoMtEmber_Exterior_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoMtEmber_Exterior_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_LOGAN, KantoMtEmber_Exterior_Text_Obj4_Intro, KantoMtEmber_Exterior_Text_Obj4_Defeat
	msgbox KantoMtEmber_Exterior_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoMtEmber_Exterior_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_BETH, KantoMtEmber_Exterior_Text_Obj5_Intro, KantoMtEmber_Exterior_Text_Obj5_Defeat
	msgbox KantoMtEmber_Exterior_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoMtEmber_Exterior_EventScript_Obj17::
	finditem ITEM_ULTRA_BALL
	end

KantoMtEmber_Exterior_EventScript_Obj18::
	finditem ITEM_FIRE_STONE
	end

KantoMtEmber_Exterior_EventScript_Obj19::
	finditem ITEM_DIRE_HIT
	end



KantoMtEmber_Exterior_Text_Obj0:
	.string "¡Hola, ENTRENADOR! Subo al MT. ASCUAS a\n"
	.string "enseñar EXPLOSIÓN a los POKéMON.\p"
	.string "Pero en este volcán todo explota solo…\n"
	.string "¡Mejor me lo pienso!$"

KantoMtEmber_Exterior_Text_Obj3_Intro:
	.string "He estado entrenándome para recuperar\n"
	.string "mi fuerza interior...\p"
	.string "¡Y lo que sin duda he conseguido ha sido\n"
	.string "ponerme en forma!$"

KantoMtEmber_Exterior_Text_Obj3_Defeat:
	.string "Creo que he exagerado...$"

KantoMtEmber_Exterior_Text_Obj3_After:
	.string "Luchando me recuerdas a mi antiguo\n"
	.string "noviete...$"

KantoMtEmber_Exterior_Text_Obj4_Intro:
	.string "Se dice que un volcán está activo,\n"
	.string "cuando entra en erupción o está a\l"
	.string "punto.$"

KantoMtEmber_Exterior_Text_Obj4_Defeat:
	.string "Guau... ¡qué pasada! ¡Me ha entrado un\n"
	.string "calor!$"

KantoMtEmber_Exterior_Text_Obj4_After:
	.string "Dicen que hay unos 1.500 volcanes\n"
	.string "activos en todo el mundo.\p"
	.string "Cada vez que lo pienso, ¡me entra una\n"
	.string "cosa!$"

KantoMtEmber_Exterior_Text_Obj5_Intro:
	.string "¿Sabes cómo se forman las cuevas en el\n"
	.string "interior de los volcanes?$"

KantoMtEmber_Exterior_Text_Obj5_Defeat:
	.string "¡Aaaah! ¡Eres increíble!$"

KantoMtEmber_Exterior_Text_Obj5_After:
	.string "Cuando la lava de la superficie se\n"
	.string "solidifica, aún puede quedar magma por\l"
	.string "salir.\p"
	.string "Y son los conductos que abre en su\n"
	.string "camino al exterior, los que pasan a ser\l"
	.string "las cuevas.$"

