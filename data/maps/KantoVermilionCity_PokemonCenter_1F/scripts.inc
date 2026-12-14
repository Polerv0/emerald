@ KantoVermilionCity_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de VermilionCity_PokemonCenter_1F_Frlg. No editar a mano.
KantoVermilionCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoVermilionCity_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoVermilionCity_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_VERMILION_CITY_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoVermilionCity_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoVermilionCity_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoVermilionCity_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoVermilionCity_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoVermilionCity_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoVermilionCity_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoVermilionCity_PokemonCenter_1F_EventScript_Obj4::
	msgbox KantoVermilionCity_PokemonCenter_1F_Text_Obj4, MSGBOX_NPC
	end

KantoVermilionCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_VERMILION_CITY
	end


KantoVermilionCity_PokemonCenter_1F_Text_Obj1:
	.string "He venido en barco desde HOENN. ¡Qué\n"
	.string "viaje más largo!$"

KantoVermilionCity_PokemonCenter_1F_Text_Obj2:
	.string "Los POKéMON de tipo tierra son inmunes\n"
	.string "a la electricidad.\p"
	.string "¡Contra SURGE son lo mejor!$"

KantoVermilionCity_PokemonCenter_1F_Text_Obj3:
	.string "¡Quiero ver el S.S. ANNE! … ¿Que ya se ha\n"
	.string "ido?$"

KantoVermilionCity_PokemonCenter_1F_Text_Obj4:
	.string "Me encanta volver a combatir contra\n"
	.string "entrenadores a los que ya he vencido.\p"
	.string "¡Así veo cuánto han mejorado!$"

