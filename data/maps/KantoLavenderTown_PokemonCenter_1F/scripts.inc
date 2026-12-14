@ KantoLavenderTown_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de LavenderTown_PokemonCenter_1F_Frlg. No editar a mano.
KantoLavenderTown_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoLavenderTown_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoLavenderTown_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_LAVENDER_TOWN_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoLavenderTown_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoLavenderTown_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoLavenderTown_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoLavenderTown_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoLavenderTown_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoLavenderTown_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoLavenderTown_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_LAVENDER_TOWN
	end


KantoLavenderTown_PokemonCenter_1F_Text_Obj1:
	.string "El SEÑOR FUJI cuida de los POKéMON\n"
	.string "abandonados en la casa del\l"
	.string "voluntariado.$"

KantoLavenderTown_PokemonCenter_1F_Text_Obj2:
	.string "PUEBLO LAVANDA es pequeño, pero muy\n"
	.string "tranquilo.$"

KantoLavenderTown_PokemonCenter_1F_Text_Obj3:
	.string "¡He cruzado el TÚNEL ROCA sin linterna!\n"
	.string "… Me he chocado con todas las paredes.$"

