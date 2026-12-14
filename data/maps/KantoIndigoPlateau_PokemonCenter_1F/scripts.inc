@ KantoIndigoPlateau_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de IndigoPlateau_PokemonCenter_1F_Frlg. No editar a mano.
KantoIndigoPlateau_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoIndigoPlateau_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoIndigoPlateau_PokemonCenter_1F_EventScript_Obj0::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart KantoIndigoPlateau_PokemonCenter_1F_Pokemart0
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

KantoIndigoPlateau_PokemonCenter_1F_EventScript_Obj1::
	setvar VAR_0x800B, LOCALID_KANTO_INDIGO_PLATEAU_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoIndigoPlateau_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoIndigoPlateau_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoIndigoPlateau_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoIndigoPlateau_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoIndigoPlateau_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_INDIGO_PLATEAU
	clearflag FLAG_KANTO_DEFEATED_LORELEI
	clearflag FLAG_KANTO_DEFEATED_BRUNO
	clearflag FLAG_KANTO_DEFEATED_AGATHA
	clearflag FLAG_KANTO_DEFEATED_LANCE
	end

	.align 2
KantoIndigoPlateau_PokemonCenter_1F_Pokemart0:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_MAX_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_MAX_ETHER
	.2byte ITEM_MAX_REPEL
	pokemartlistend

KantoIndigoPlateau_PokemonCenter_1F_Text_Obj2:
	.string "¡Hola, futuro CAMPEÓN de KANTO!\p"
	.string "El ALTO MANDO son cuatro entrenadores\n"
	.string "de élite: LORELEI, BRUNO, AGATHA y\l"
	.string "LANCE.\p"
	.string "Si sales de la LIGA a mitad, tendrás que\n"
	.string "empezar de nuevo.\p"
	.string "¡Y al final te espera ADRIAN, el CAMPEÓN,\n"
	.string "con su MEGA-SCEPTILE!$"

KantoIndigoPlateau_PokemonCenter_1F_Text_Obj3:
	.string "Más allá de esta puerta está el ALTO\n"
	.string "MANDO.\p"
	.string "Una vez dentro, no hay vuelta atrás… ¡a\n"
	.string "menos que quieras empezar otra vez!$"

