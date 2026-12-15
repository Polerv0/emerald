@ KantoFourIsland_PokemonCenter_1F: generado por tools/kanto/convert.py a partir de FourIsland_PokemonCenter_1F_Frlg. No editar a mano.
KantoFourIsland_PokemonCenter_1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoFourIsland_PokemonCenter_1F_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, CableClub_OnResume
	.byte 0

KantoFourIsland_PokemonCenter_1F_EventScript_Obj0::
	setvar VAR_0x800B, LOCALID_KANTO_FOUR_ISLAND_POKEMON_CENTER_1F_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KantoFourIsland_PokemonCenter_1F_EventScript_Obj1::
	msgbox KantoFourIsland_PokemonCenter_1F_Text_Obj1, MSGBOX_NPC
	end

KantoFourIsland_PokemonCenter_1F_EventScript_Obj2::
	msgbox KantoFourIsland_PokemonCenter_1F_Text_Obj2, MSGBOX_NPC
	end

KantoFourIsland_PokemonCenter_1F_EventScript_Obj3::
	msgbox KantoFourIsland_PokemonCenter_1F_Text_Obj3, MSGBOX_NPC
	end

KantoFourIsland_PokemonCenter_1F_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_FOUR_ISLAND
	end


KantoFourIsland_PokemonCenter_1F_Text_Obj1:
	.string "En la CUEVA GLACIADA hay un POKéMON\n"
	.string "raro del tipo HIELO.\p"
	.string "Aquí viene mucha gente para verlo.$"

KantoFourIsland_PokemonCenter_1F_Text_Obj2:
	.string "¿Cómo? ¿Un HUEVO POKéMON? Ni idea...\p"
	.string "Eh..., sí, espera, los ENCARGADOS de la\n"
	.string "GUARDERÍA comentaron algo sobre eso.\p"
	.string "Dijeron que habían encontrado HUEVOS\n"
	.string "en la propia GUARDERÍA.$"

KantoFourIsland_PokemonCenter_1F_Text_Obj3:
	.string "¡Pero bueno!\p"
	.string "¿Que aún no ha llegado el nuevo DIARIO\n"
	.string "POKéMON a esta isla?$"

