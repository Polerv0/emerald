@ KantoPokemonMansion_3F: generado por tools/kanto/convert.py a partir de PokemonMansion_3F_Frlg. No editar a mano.
KantoPokemonMansion_3F_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoPokemonMansion_3F_OnLoad
	.byte 0

KantoPokemonMansion_3F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_SIMON, KantoPokemonMansion_3F_Text_Obj0_Intro, KantoPokemonMansion_3F_Text_Obj0_Defeat
	msgbox KantoPokemonMansion_3F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonMansion_3F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_BRAYDON, KantoPokemonMansion_3F_Text_Obj1_Intro, KantoPokemonMansion_3F_Text_Obj1_Defeat
	msgbox KantoPokemonMansion_3F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonMansion_3F_EventScript_Obj2::
	finditem ITEM_MAX_POTION
	end

KantoPokemonMansion_3F_EventScript_Obj3::
	finditem ITEM_IRON
	end

KantoPokemonMansion_3F_EventScript_Sign0::
	msgbox KantoPokemonMansion_3F_Text_Sign0, MSGBOX_SIGN
	end

KantoPokemonMansion_3F_OnLoad::
	call_if_set FLAG_KANTO_MANSION_SWITCH, KantoMansion_EventScript_PressSwitch_3F
	end

KantoPokemonMansion_3F_EventScript_Statue::
	lockall
	setvar VAR_0x8004, 2
	call KantoMansion_EventScript_SecretSwitch
	playse SE_UNLOCK
	special DrawWholeMapView
	waitse
	releaseall
	end


KantoPokemonMansion_3F_Text_Obj0_Intro:
	.string "Este lugar es… ¡Gigantesco!$"

KantoPokemonMansion_3F_Text_Obj0_Defeat:
	.string "¡Ayah!$"

KantoPokemonMansion_3F_Text_Obj0_After:
	.string "Me pregunto adónde habrá ido mi\n"
	.string "compañero.$"

KantoPokemonMansion_3F_Text_Obj1_Intro:
	.string "Mi maestro vivió aquí hace tiempo.$"

KantoPokemonMansion_3F_Text_Obj1_Defeat:
	.string "¡Uau! ¡Impresionante!$"

KantoPokemonMansion_3F_Text_Obj1_After:
	.string "¿No sabes por dónde ir? ¡Tírate por\n"
	.string "ahí!$"

KantoPokemonMansion_3F_Text_Sign0:
	.string "Diario: 6 de febrero. MEW dio a luz.\p"
	.string "Llamamos al pequeño: MEWTWO.$"

