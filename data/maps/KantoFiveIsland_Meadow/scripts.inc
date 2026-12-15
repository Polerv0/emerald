@ KantoFiveIsland_Meadow: generado por tools/kanto/convert.py a partir de FiveIsland_Meadow_Frlg. No editar a mano.
KantoFiveIsland_Meadow_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoFiveIsland_Meadow_OnLoad
	.byte 0

KantoFiveIsland_Meadow_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_GRUNT_51, KantoFiveIsland_Meadow_Text_Obj0_Intro, KantoFiveIsland_Meadow_Text_Obj0_Defeat
	msgbox KantoFiveIsland_Meadow_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoFiveIsland_Meadow_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_GRUNT_49, KantoFiveIsland_Meadow_Text_Obj1_Intro, KantoFiveIsland_Meadow_Text_Obj1_Defeat
	msgbox KantoFiveIsland_Meadow_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoFiveIsland_Meadow_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_GRUNT_50, KantoFiveIsland_Meadow_Text_Obj2_Intro, KantoFiveIsland_Meadow_Text_Obj2_Defeat
	msgbox KantoFiveIsland_Meadow_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoFiveIsland_Meadow_EventScript_Obj5::
	finditem ITEM_MAX_POTION
	end

KantoFiveIsland_Meadow_EventScript_Obj6::
	finditem ITEM_PP_UP
	end

KantoFiveIsland_Meadow_EventScript_Sign0::
	msgbox KantoFiveIsland_Meadow_Text_Sign0, MSGBOX_SIGN
	end

KantoFiveIsland_Meadow_OnLoad::
	setmetatile 12, 21, METATILE_SeviiIslands45_RocketWarehouseDoor_Unlocked, 1
	end


KantoFiveIsland_Meadow_Text_Obj0_Intro:
	.string "Aunque me ganaras, estarías perdiendo\n"
	.string "el tiempo.$"

KantoFiveIsland_Meadow_Text_Obj0_Defeat:
	.string "¡Agggrrr! ¡Qué fastidio!$"

KantoFiveIsland_Meadow_Text_Obj0_After:
	.string "Bueno, de todas formas no te servirá de\n"
	.string "nada entrar en el ALMACÉN.$"

KantoFiveIsland_Meadow_Text_Obj1_Intro:
	.string "¡Ésta es una zona privada! ¡Fuera de\n"
	.string "aquí!$"

KantoFiveIsland_Meadow_Text_Obj1_Defeat:
	.string "¿Por qué me pasa esto a mí?$"

KantoFiveIsland_Meadow_Text_Obj1_After:
	.string "Aquí no tienes nada que hacer. ¡Vete a\n"
	.string "casa!$"

KantoFiveIsland_Meadow_Text_Obj2_Intro:
	.string "Esto no es más que nuestro ALMACÉN.\p"
	.string "No entiendo qué te trae por aquí.$"

KantoFiveIsland_Meadow_Text_Obj2_Defeat:
	.string "No entiendo cómo he podido perder...$"

KantoFiveIsland_Meadow_Text_Obj2_After:
	.string "¿Tienes curiosidad por ver qué hay en el\n"
	.string "ALMACÉN?\p"
	.string "Yo creo que es mejor que no lo sepas.\n"
	.string "Por tu propio bien...$"

KantoFiveIsland_Meadow_Text_Sign0:
	.string "La puerta del ALMACÉN está abierta.\n"
	.string "Alguien se ha dejado las contraseñas\l"
	.string "puestas.$"

