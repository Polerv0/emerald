@ KantoPokemonLeague_HallOfFame: generado por tools/kanto/convert.py a partir de PokemonLeague_HallOfFame_Frlg. No editar a mano.
KantoPokemonLeague_HallOfFame_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, KantoPokemonLeague_HallOfFame_OnFrame
	.byte 0

KantoPokemonLeague_HallOfFame_EventScript_Obj0::
	msgbox KantoPokemonLeague_HallOfFame_Text_Obj0, MSGBOX_NPC
	end

KantoPokemonLeague_HallOfFame_OnFrame:
	map_script_2 VAR_TEMP_1, 0, KantoPokemonLeague_HallOfFame_EventScript_Enter
	.2byte 0

KantoPokemonLeague_HallOfFame_EventScript_Enter::
	lockall
	turnobject LOCALID_PLAYER, DIR_NORTH
	msgbox KantoPokemonLeague_HallOfFame_Text_Oak, MSGBOX_DEFAULT
	closemessage
	setvar VAR_TEMP_1, 1
	fadescreenspeed FADE_TO_BLACK, 24
	special GameClear
	releaseall
	end


KantoPokemonLeague_HallOfFame_Text_Obj0:
	.string "¡Enhorabuena, CAMPEÓN!$"

KantoPokemonLeague_HallOfFame_Text_Oak:
	.string "PROF. OAK: ¡Enhorabuena! ¡Has\n"
	.string "conquistado la LIGA POKéMON de KANTO!\p"
	.string "Aquí quedan registrados para siempre\n"
	.string "los entrenadores que la superan, junto\l"
	.string "a sus POKéMON.\p"
	.string "¡Registremos tu nombre y el de tus\n"
	.string "compañeros!$"

