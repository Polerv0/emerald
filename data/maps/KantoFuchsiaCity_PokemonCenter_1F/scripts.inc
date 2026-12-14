@ KantoFuchsiaCity_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de FuchsiaCity_PokemonCenter_1F_Frlg. No editar a mano.
KantoFuchsiaCity_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoFuchsiaCity_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoFuchsiaCity_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_FUCHSIA_CITY_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoFuchsiaCity_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoFuchsiaCity_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoFuchsiaCity_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoFuchsiaCity_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoFuchsiaCity_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoFuchsiaCity_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoFuchsiaCity_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_FUCHSIA_CITY
	end


KantoFuchsiaCity_PokemonCenter_1F_Text_Obj1:
	.string "Al sur de FUCSIA está el mar. Con SURF\n"
	.string "llegarías a ISLA CANELA.\p"
	.string "Pero ahora el paso está cerrado.$"

KantoFuchsiaCity_PokemonCenter_1F_Text_Obj2:
	.string "Contra KOGA usa POKéMON de tipo tierra\n"
	.string "o psíquico.$"

KantoFuchsiaCity_PokemonCenter_1F_Text_Obj3:
	.string "¡He venido en bici por la RUTA 18! … ¿Que\n"
	.string "está cerrada? Pues no me había dado\l"
	.string "cuenta.$"

