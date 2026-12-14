@ KantoRoute10_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de Route10_PokemonCenter_1F_Frlg. No editar a mano.
KantoRoute10_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoRoute10_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoRoute10_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_ROUTE10_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoRoute10_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoRoute10_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoRoute10_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoRoute10_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoRoute10_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoRoute10_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoRoute10_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_ROUTE10
	end


KantoRoute10_PokemonCenter_1F_Text_Obj1:
	.string "El TÚNEL ROCA es muy oscuro… pero\n"
	.string "desde hace poco han puesto luces.$"

KantoRoute10_PokemonCenter_1F_Text_Obj2:
	.string "La CENTRAL DE ENERGÍA lleva años\n"
	.string "abandonada.\p"
	.string "Dicen que dentro vive un POKéMON\n"
	.string "legendario de tipo eléctrico…$"

KantoRoute10_PokemonCenter_1F_Text_Obj3:
	.string "¡Descansa bien antes de entrar al\n"
	.string "túnel!$"

