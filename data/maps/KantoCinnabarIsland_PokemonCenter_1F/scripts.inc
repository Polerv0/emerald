@ KantoCinnabarIsland_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de CinnabarIsland_PokemonCenter_1F_Frlg. No editar a mano.
KantoCinnabarIsland_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoCinnabarIsland_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoCinnabarIsland_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_CINNABAR_ISLAND_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoCinnabarIsland_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoCinnabarIsland_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoCinnabarIsland_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoCinnabarIsland_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoCinnabarIsland_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoCinnabarIsland_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoCinnabarIsland_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_CINNABAR_ISLAND
	end


KantoCinnabarIsland_PokemonCenter_1F_Text_Obj1:
	.string "Contra BLAINE, los POKéMON de agua,\n"
	.string "tierra y roca son la mejor opción.$"

KantoCinnabarIsland_PokemonCenter_1F_Text_Obj2:
	.string "En el LABORATORIO de aquí revivían\n"
	.string "fósiles.\p"
	.string "Ahora lo están reformando.$"

KantoCinnabarIsland_PokemonCenter_1F_Text_Obj3:
	.string "¡He llegado nadando desde PUEBLO\n"
	.string "PALETA!$"

