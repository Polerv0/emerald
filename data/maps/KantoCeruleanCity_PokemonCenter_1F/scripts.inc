@ KantoCeruleanCity_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de CeruleanCity_PokemonCenter_1F_Frlg. No editar a mano.
KantoCeruleanCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoCeruleanCity_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoCeruleanCity_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_CERULEAN_CITY_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoCeruleanCity_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoCeruleanCity_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoCeruleanCity_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoCeruleanCity_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoCeruleanCity_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoCeruleanCity_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoCeruleanCity_PokemonCenter_1F_EventScript_Obj4::
	msgbox KantoCeruleanCity_PokemonCenter_1F_Text_Obj4, MSGBOX_NPC
	end

KantoCeruleanCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_CERULEAN_CITY
	end


KantoCeruleanCity_PokemonCenter_1F_Text_Obj1:
	.string "He oído que el investigador BILL vive al\n"
	.string "norte, en la RUTA 25.\p"
	.string "Ahora mismo está de viaje.$"

KantoCeruleanCity_PokemonCenter_1F_Text_Obj2:
	.string "¡El GIMNASIO de MISTY es un desafío\n"
	.string "precioso!\p"
	.string "¡Hasta el agua brilla!$"

KantoCeruleanCity_PokemonCenter_1F_Text_Obj3:
	.string "Mi hermano cruzó el PUENTE PEPITA al\n"
	.string "norte y volvió agotado.$"

KantoCeruleanCity_PokemonCenter_1F_Text_Obj4:
	.string "Me encanta CIUDAD CELESTE. ¡El agua es\n"
	.string "tan clara que se ven los GOLDEEN!$"

