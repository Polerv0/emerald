@ KantoPokemonMansion_B1F: generado por tools/kanto/convert.py a partir de PokemonMansion_B1F_Frlg. No editar a mano.
KantoPokemonMansion_B1F_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoPokemonMansion_B1F_OnLoad
	.byte 0

KantoPokemonMansion_B1F_EventScript_Obj0::
	finditem ITEM_TM_SOLAR_BEAM
	end

KantoPokemonMansion_B1F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_LEWIS, KantoPokemonMansion_B1F_Text_Obj1_Intro, KantoPokemonMansion_B1F_Text_Obj1_Defeat
	msgbox KantoPokemonMansion_B1F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonMansion_B1F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_IVAN, KantoPokemonMansion_B1F_Text_Obj2_Intro, KantoPokemonMansion_B1F_Text_Obj2_Defeat
	msgbox KantoPokemonMansion_B1F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonMansion_B1F_EventScript_Obj3::
	finditem ITEM_TM_BLIZZARD
	end

KantoPokemonMansion_B1F_EventScript_Obj4::
	finditem ITEM_FULL_RESTORE
	end

KantoPokemonMansion_B1F_EventScript_Obj5::
	finditem ITEM_RARE_CANDY
	end

KantoPokemonMansion_B1F_EventScript_Sign0::
	msgbox KantoPokemonMansion_B1F_Text_Sign0, MSGBOX_SIGN
	end

KantoPokemonMansion_B1F_OnLoad::
	call_if_set FLAG_KANTO_MANSION_SWITCH, KantoMansion_EventScript_PressSwitch_B1F
	end

KantoPokemonMansion_B1F_EventScript_Statue::
	lockall
	setvar VAR_0x8004, 3
	call KantoMansion_EventScript_SecretSwitch
	playse SE_UNLOCK
	special DrawWholeMapView
	waitse
	releaseall
	end


KantoPokemonMansion_B1F_Text_Obj1_Intro:
	.string "¡Oh, oh! ¿Dónde estoy ahora?$"

KantoPokemonMansion_B1F_Text_Obj1_Defeat:
	.string "¡Vaya!$"

KantoPokemonMansion_B1F_Text_Obj1_After:
	.string "Puedes recoger cosas del suelo.$"

KantoPokemonMansion_B1F_Text_Obj2_Intro:
	.string "Este lugar es ideal para un laboratorio.$"

KantoPokemonMansion_B1F_Text_Obj2_Defeat:
	.string "¿Era esto lo que querías?$"

KantoPokemonMansion_B1F_Text_Obj2_After:
	.string "¡Me encanta este sitio! ¡Es muy\n"
	.string "apropiado para mis estudios!$"

KantoPokemonMansion_B1F_Text_Sign0:
	.string "Diario: 1 de septiembre. MEWTWO es\n"
	.string "demasiado poderoso.\p"
	.string "No hemos sabido contener sus malos\n"
	.string "instintos.$"

