@ KantoThreeIsland_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de ThreeIsland_PokemonCenter_1F_Frlg. No editar a mano.
KantoThreeIsland_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoThreeIsland_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoThreeIsland_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_THREE_ISLAND_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoThreeIsland_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoThreeIsland_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoThreeIsland_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoThreeIsland_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoThreeIsland_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoThreeIsland_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoThreeIsland_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_THREE_ISLAND
	end


KantoThreeIsland_PokemonCenter_1F_Text_Obj1:
	.string "Eh, ¿te has enterado?\p"
	.string "Ahora podemos estar en red con los PCs\n"
	.string "de KANTO.\p"
	.string "¡No sé quién lo habrá organizado, pero\n"
	.string "me parece una idea estupenda!$"

KantoThreeIsland_PokemonCenter_1F_Text_Obj2:
	.string "¡Vamos a MACHACAR BAYAS! ¿Que sería un\n"
	.string "desperdicio de BAYAS dices?...\p"
	.string "¡Pero si el BOSQUE BAYA está hasta\n"
	.string "arriba!$"

KantoThreeIsland_PokemonCenter_1F_Text_Obj3:
	.string "Es imposible hacer SURF entre las islas\n"
	.string "de esta zona.\p"
	.string "Hay corrientes y remolinos.\p"
	.string "Para ir de una a otra, coge el SURCAMAR.$"

