@ KantoTwoIsland_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de TwoIsland_PokemonCenter_1F_Frlg. No editar a mano.
KantoTwoIsland_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoTwoIsland_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoTwoIsland_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_TWO_ISLAND_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoTwoIsland_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoTwoIsland_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoTwoIsland_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoTwoIsland_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoTwoIsland_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_TWO_ISLAND
	end


KantoTwoIsland_PokemonCenter_1F_Text_Obj1:
	.string "¿Conoces ya los RECREATIVOS?\p"
	.string "Lo suyo es ir al menos con un amigo. Si\n"
	.string "no, es un rollo.$"

KantoTwoIsland_PokemonCenter_1F_Text_Obj2:
	.string "ISLA SECUNDA tiene muy pocos\n"
	.string "habitantes.\p"
	.string "En el mismo cabo vive una señora mayor.\p"
	.string "Lleva allí ni se sabe...$"

