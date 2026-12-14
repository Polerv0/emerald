@ KantoSaffronCity_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de SaffronCity_PokemonCenter_1F_Frlg. No editar a mano.
KantoSaffronCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSaffronCity_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoSaffronCity_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_SAFFRON_CITY_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoSaffronCity_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoSaffronCity_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoSaffronCity_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoSaffronCity_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoSaffronCity_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoSaffronCity_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoSaffronCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_SAFFRON_CITY
	end


KantoSaffronCity_PokemonCenter_1F_Text_Obj1:
	.string "En SILPH S.A. inventaron la MASTER BALL.\n"
	.string "¡Atrapa cualquier POKéMON sin fallar!$"

KantoSaffronCity_PokemonCenter_1F_Text_Obj2:
	.string "SABRINA tiene poderes psíquicos desde\n"
	.string "niña.\p"
	.string "Dicen que puede doblar cucharas con la\n"
	.string "mente.$"

KantoSaffronCity_PokemonCenter_1F_Text_Obj3:
	.string "¡He venido desde CIUDAD CARMÍN por la\n"
	.string "RUTA 6!$"

