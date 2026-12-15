@ KantoOneIsland_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de OneIsland_PokemonCenter_1F_Frlg. No editar a mano.
KantoOneIsland_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoOneIsland_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoOneIsland_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_ONE_ISLAND_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoOneIsland_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoOneIsland_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoOneIsland_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoOneIsland_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoOneIsland_PokemonCenter_1F_EventScript_Obj4::
	msgbox KantoOneIsland_PokemonCenter_1F_Text_Obj4, MSGBOX_NPC
	end

KantoOneIsland_PokemonCenter_1F_EventScript_Obj5::
	msgbox KantoOneIsland_PokemonCenter_1F_Text_Obj5, MSGBOX_NPC
	end

KantoOneIsland_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_ONE_ISLAND
	end


KantoOneIsland_PokemonCenter_1F_Text_Obj2:
	.string "CELIO: ¡Hola! Soy CELIO, amigo de BILL.\p"
	.string "Gracias a la MÁQUINA de REDES, los PC de\n"
	.string "las ISLAS SETE están en red con los de\l"
	.string "KANTO… ¡y ahora también con los de\l"
	.string "HOENN!$"

KantoOneIsland_PokemonCenter_1F_Text_Obj3:
	.string "¡Eh, tú no eres de aquí! ¿De dónde\n"
	.string "vienes?\p"
	.string "¿HOENN?... ¡No me suena de nada!$"

KantoOneIsland_PokemonCenter_1F_Text_Obj4:
	.string "En esta isla hay un volcán enorme.\p"
	.string "Hace poco entró en erupción. Ahora\n"
	.string "sería buen momento para hacer\l"
	.string "escalada.$"

KantoOneIsland_PokemonCenter_1F_Text_Obj5:
	.string "Ojalá pudiera intercambiar POKéMON con\n"
	.string "mi chico, que vive muy lejos de aquí...$"

