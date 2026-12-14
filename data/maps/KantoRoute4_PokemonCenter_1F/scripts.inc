@ KantoRoute4_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de Route4_PokemonCenter_1F_Frlg. No editar a mano.
KantoRoute4_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoRoute4_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoRoute4_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_ROUTE4_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoRoute4_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoRoute4_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoRoute4_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoRoute4_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoRoute4_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoRoute4_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoRoute4_PokemonCenter_1F_EventScript_Obj4::
	msgbox KantoRoute4_PokemonCenter_1F_Text_Obj4, MSGBOX_NPC
	end

KantoRoute4_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_ROUTE4
	end


KantoRoute4_PokemonCenter_1F_Text_Obj1:
	.string "Antes vendía MAGIKARP por 500 ¥… pero\n"
	.string "nadie me los compraba.\p"
	.string "Ahora me dedico a criarlos. ¡Algún día\n"
	.string "serán GYARADOS!$"

KantoRoute4_PokemonCenter_1F_Text_Obj2:
	.string "Los entrenadores que cruzan el MONTE\n"
	.string "MOON siempre paran aquí a descansar.$"

KantoRoute4_PokemonCenter_1F_Text_Obj3:
	.string "¡He visto un CLEFAIRY en el MONTE MOON!\n"
	.string "¡De verdad!$"

KantoRoute4_PokemonCenter_1F_Text_Obj4:
	.string "Dicen que el CAMPEÓN de HOENN está\n"
	.string "recorriendo KANTO. ¡Ojalá lo vea!$"

