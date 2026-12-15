@ KantoSixIsland_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de SixIsland_PokemonCenter_1F_Frlg. No editar a mano.
KantoSixIsland_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSixIsland_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoSixIsland_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_SIX_ISLAND_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoSixIsland_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoSixIsland_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoSixIsland_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoSixIsland_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoSixIsland_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_SIX_ISLAND
	end


KantoSixIsland_PokemonCenter_1F_Text_Obj2:
	.string "Llevo diez años buscando las RUINAS.\p"
	.string "No, mucho más, ¡llevo veinte!\p"
	.string "Creo que en esta isla hay algo raro.$"

KantoSixIsland_PokemonCenter_1F_Text_Obj3:
	.string "Tú ya sabes que hay POKéMON que\n"
	.string "evolucionan durante el intercambio,\l"
	.string "¿no?\p"
	.string "¿Y sabes que algunos necesitan un\n"
	.string "objeto concreto para evolucionar\l"
	.string "durante el intercambio?$"

