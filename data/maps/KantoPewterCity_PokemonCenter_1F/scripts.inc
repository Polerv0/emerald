@ KantoPewterCity_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de PewterCity_PokemonCenter_1F_Frlg. No editar a mano.
KantoPewterCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoPewterCity_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoPewterCity_PokemonCenter_1F_EventScript_Obj0::
	msgbox KantoPewterCity_PokemonCenter_1F_Text_Obj0, MSGBOX_NPC
	end

KantoPewterCity_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoPewterCity_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoPewterCity_PokemonCenter_1F_EventScript_Obj2::
	setvar VAR_0x800B, LOCALID_KANTO_PEWTER_CITY_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoPewterCity_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoPewterCity_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoPewterCity_PokemonCenter_1F_EventScript_Obj4::
	msgbox KantoPewterCity_PokemonCenter_1F_Text_Obj4, MSGBOX_NPC
	end

KantoPewterCity_PokemonCenter_1F_EventScript_Obj5::
	msgbox KantoPewterCity_PokemonCenter_1F_Text_Obj5, MSGBOX_NPC
	end

KantoPewterCity_PokemonCenter_1F_EventScript_Obj6::
	msgbox KantoPewterCity_PokemonCenter_1F_Text_Obj6, MSGBOX_NPC
	end

KantoPewterCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_PEWTER_CITY
	end


KantoPewterCity_PokemonCenter_1F_Text_Obj0:
	.string "JIGGLYPUFF: ¡Jiggly… puuuf!$"

KantoPewterCity_PokemonCenter_1F_Text_Obj1:
	.string "¿Sabías que el PC conecta con el de\n"
	.string "LANETTE, en HOENN?\p"
	.string "La tecnología no tiene fronteras.$"

KantoPewterCity_PokemonCenter_1F_Text_Obj3:
	.string "He perdido contra BROCK tres veces.\p"
	.string "Su MEGA-AERODACTYL es rapidísimo.$"

KantoPewterCity_PokemonCenter_1F_Text_Obj4:
	.string "Este CENTRO POKéMON siempre está lleno\n"
	.string "de entrenadores que vienen a por BROCK.$"

KantoPewterCity_PokemonCenter_1F_Text_Obj5:
	.string "¡Estoy intercambiando POKéMON con mi\n"
	.string "primo de HOENN!$"

KantoPewterCity_PokemonCenter_1F_Text_Obj6:
	.string "¡Mi primo me ha mandado un POKéMON de\n"
	.string "HOENN! ¡Qué guay!$"

