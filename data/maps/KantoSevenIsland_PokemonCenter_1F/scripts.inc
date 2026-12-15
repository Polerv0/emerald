@ KantoSevenIsland_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de SevenIsland_PokemonCenter_1F_Frlg. No editar a mano.
KantoSevenIsland_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSevenIsland_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoSevenIsland_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_SEVEN_ISLAND_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoSevenIsland_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoSevenIsland_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoSevenIsland_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoSevenIsland_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoSevenIsland_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoSevenIsland_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoSevenIsland_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_SEVEN_ISLAND
	end


KantoSevenIsland_PokemonCenter_1F_Text_Obj1:
	.string "En la isla, ocurren distintas cosas\n"
	.string "según las conexiones.\p"
	.string "¿Que qué son las conexiones?\p"
	.string "Eso tendrás que descubrirlo sin ayuda\n"
	.string "de nadie.$"

KantoSevenIsland_PokemonCenter_1F_Text_Obj2:
	.string "¿Has venido a bordo del SURCAMAR?\p"
	.string "Creo que en total hay diez barcos\n"
	.string "rápidos de esos.\p"
	.string "Pero no sé las rutas que cubren.$"

KantoSevenIsland_PokemonCenter_1F_Text_Obj3:
	.string "La TORRE DESAFÍO está cerrada por\n"
	.string "obras.\p"
	.string "¡Qué rabia! Con lo que me apetecía ir...$"

