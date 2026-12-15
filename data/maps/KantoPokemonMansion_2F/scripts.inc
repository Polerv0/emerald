@ KantoPokemonMansion_2F: generado por tools/kanto/convert.py a partir de PokemonMansion_2F_Frlg. No editar a mano.
KantoPokemonMansion_2F_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoPokemonMansion_2F_OnLoad
	.byte 0

KantoPokemonMansion_2F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_ARNIE, KantoPokemonMansion_2F_Text_Obj0_Intro, KantoPokemonMansion_2F_Text_Obj0_Defeat
	msgbox KantoPokemonMansion_2F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonMansion_2F_EventScript_Obj1::
	finditem ITEM_CALCIUM
	end

KantoPokemonMansion_2F_EventScript_Obj2::
	finditem ITEM_ZINC
	end

KantoPokemonMansion_2F_EventScript_Obj3::
	finditem ITEM_HP_UP
	end

KantoPokemonMansion_2F_EventScript_Sign1::
	msgbox KantoPokemonMansion_2F_Text_Sign1, MSGBOX_SIGN
	end

KantoPokemonMansion_2F_EventScript_Sign2::
	msgbox KantoPokemonMansion_2F_Text_Sign2, MSGBOX_SIGN
	end

KantoPokemonMansion_2F_OnLoad::
	call_if_set FLAG_KANTO_MANSION_SWITCH, KantoMansion_EventScript_PressSwitch_2F
	end

KantoPokemonMansion_2F_EventScript_Statue::
	lockall
	setvar VAR_0x8004, 1
	call KantoMansion_EventScript_SecretSwitch
	playse SE_UNLOCK
	special DrawWholeMapView
	waitse
	releaseall
	end


KantoPokemonMansion_2F_Text_Obj0_Intro:
	.string "¡No sé salir! ¡Este viejo lugar es un\n"
	.string "enorme laberinto!$"

KantoPokemonMansion_2F_Text_Obj0_Defeat:
	.string "¡Oh, no! ¡Mi botín!$"

KantoPokemonMansion_2F_Text_Obj0_After:
	.string "¡Los botones abren y cierran\n"
	.string "alternativamente los grupos de\l"
	.string "puertas!$"

KantoPokemonMansion_2F_Text_Sign1:
	.string "Diario: 10 de julio. Hemos llamado a este\n"
	.string "nuevo POKéMON, MEW.$"

KantoPokemonMansion_2F_Text_Sign2:
	.string "Diario: 5 de julio. Guyana, Suramérica.\p"
	.string "Un nuevo tipo de POKéMON fue\n"
	.string "descubierto en el interior de la selva.$"

