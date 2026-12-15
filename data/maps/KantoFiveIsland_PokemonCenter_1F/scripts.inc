@ KantoFiveIsland_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de FiveIsland_PokemonCenter_1F_Frlg. No editar a mano.
KantoFiveIsland_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoFiveIsland_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoFiveIsland_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_FIVE_ISLAND_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoFiveIsland_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoFiveIsland_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoFiveIsland_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoFiveIsland_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoFiveIsland_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_FIVE_ISLAND
	end


KantoFiveIsland_PokemonCenter_1F_Text_Obj1:
	.string "¿Quieres atrapar a todos los POKéMON\n"
	.string "que te encuentres?\p"
	.string "¡Qué increíble!... ¡Oye, pues avísame si\n"
	.string "atrapas alguno fuerte!$"

KantoFiveIsland_PokemonCenter_1F_Text_Obj2:
	.string "Voy a preparar una comida para una\n"
	.string "persona muy importante.$"

