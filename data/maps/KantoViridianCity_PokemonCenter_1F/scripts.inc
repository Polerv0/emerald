@ KantoViridianCity_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de ViridianCity_PokemonCenter_1F_Frlg. No editar a mano.
KantoViridianCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoViridianCity_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoViridianCity_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_VIRIDIAN_CITY_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoViridianCity_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoViridianCity_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoViridianCity_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoViridianCity_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoViridianCity_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoViridianCity_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoViridianCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_VIRIDIAN_CITY
	end


KantoViridianCity_PokemonCenter_1F_Text_Obj1:
	.string "Puedes usar el PC del CENTRO POKéMON\n"
	.string "para guardar tus POKéMON.\p"
	.string "Hasta tu PC de HOENN funciona desde\n"
	.string "aquí, ¡qué tiempos!$"

KantoViridianCity_PokemonCenter_1F_Text_Obj2:
	.string "Los CENTROS POKéMON de KANTO son\n"
	.string "iguales que los de HOENN.\p"
	.string "Bueno, el suelo es un poco distinto.$"

KantoViridianCity_PokemonCenter_1F_Text_Obj3:
	.string "He venido desde PUEBLO PALETA andando.\p"
	.string "¡Los POKéMON de la RUTA 1 me han dado\n"
	.string "un buen susto!$"

