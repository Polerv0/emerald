@ KantoCeladonCity_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de CeladonCity_PokemonCenter_1F_Frlg. No editar a mano.
KantoCeladonCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoCeladonCity_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoCeladonCity_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_CELADON_CITY_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoCeladonCity_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoCeladonCity_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoCeladonCity_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoCeladonCity_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoCeladonCity_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoCeladonCity_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoCeladonCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_CELADON_CITY
	end


KantoCeladonCity_PokemonCenter_1F_Text_Obj1:
	.string "Con BICICLETA se llega volando por la\n"
	.string "RUTA 17… pero ahora está cerrada.$"

KantoCeladonCity_PokemonCenter_1F_Text_Obj2:
	.string "Contra ERIKA, mis POKéMON de fuego lo\n"
	.string "pasan en grande.$"

KantoCeladonCity_PokemonCenter_1F_Text_Obj3:
	.string "He comprado MT en los grandes\n"
	.string "almacenes. ¡Mis POKéMON aprenden de\l"
	.string "todo!$"

