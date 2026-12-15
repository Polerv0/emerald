@ KantoPokemonLeague_BrunosRoom: generado por tools/kanto/convert.py a partir de PokemonLeague_BrunosRoom_Frlg. No editar a mano.
KantoPokemonLeague_BrunosRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoPokemonLeague_BrunosRoom_OnLoad
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, KantoPokemonLeague_BrunosRoom_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, KantoPokemonLeague_BrunosRoom_OnFrame
	.byte 0


KantoPokemonLeague_BrunosRoom_SetDoorOpen:
	setmetatile 6, 1, METATILE_PokemonLeague_Door_Top_Open, 1
	setmetatile 6, 2, METATILE_PokemonLeague_Door_Mid_Open, 0
	return

KantoPokemonLeague_BrunosRoom_OpenDoor:
	applymovement LOCALID_PLAYER, Common_Movement_Delay32
	waitmovement 0
	playse SE_DOOR
	call KantoPokemonLeague_BrunosRoom_SetDoorOpen
	special DrawWholeMapView
	return

KantoPokemonLeague_BrunosRoom_OnLoad:
	call_if_set FLAG_KANTO_DEFEATED_BRUNO, KantoPokemonLeague_BrunosRoom_SetDoorOpen
	call_if_eq VAR_TEMP_1, 1, KantoPokemonLeague_BrunosRoom_CloseEntry
	end

KantoPokemonLeague_BrunosRoom_OnWarp:
	map_script_2 VAR_TEMP_1, 0, KantoPokemonLeague_BrunosRoom_TurnNorth
	.2byte 0

KantoPokemonLeague_BrunosRoom_TurnNorth:
	turnobject LOCALID_PLAYER, DIR_NORTH
	end

KantoPokemonLeague_BrunosRoom_OnFrame:
	map_script_2 VAR_TEMP_1, 0, KantoPokemonLeague_BrunosRoom_EnterRoom
	.2byte 0

KantoPokemonLeague_BrunosRoom_EnterRoom:
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkUp5
	waitmovement 0
	setvar VAR_TEMP_1, 1
	playse SE_UNLOCK
	call KantoPokemonLeague_BrunosRoom_CloseEntry
	special DrawWholeMapView
	releaseall
	end

KantoPokemonLeague_BrunosRoom_CloseEntry:
	setmetatile 5, 11, METATILE_PokemonLeague_Entry_TopLeft_Closed, 1
	setmetatile 6, 11, METATILE_PokemonLeague_Entry_TopMid_Closed, 1
	setmetatile 7, 11, METATILE_PokemonLeague_Entry_TopRight_Closed, 1
	setmetatile 5, 12, METATILE_PokemonLeague_Entry_BottomLeft_Closed, 1
	setmetatile 6, 12, METATILE_PokemonLeague_Entry_BottomMid_Closed, 1
	setmetatile 7, 12, METATILE_PokemonLeague_Entry_BottomRight_Closed, 1
	return

KantoPokemonLeague_BrunosRoom_EventScript_Member::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_DEFEATED_BRUNO, KantoPokemonLeague_BrunosRoom_EventScript_MemberPost
	msgbox KantoPokemonLeague_BrunosRoom_Text_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_KANTO_BRUNO, KantoPokemonLeague_BrunosRoom_Text_Defeat
	setflag FLAG_KANTO_DEFEATED_BRUNO
	call KantoPokemonLeague_BrunosRoom_OpenDoor
	msgbox KantoPokemonLeague_BrunosRoom_Text_Post, MSGBOX_DEFAULT
	release
	end

KantoPokemonLeague_BrunosRoom_EventScript_MemberPost::
	msgbox KantoPokemonLeague_BrunosRoom_Text_Post, MSGBOX_DEFAULT
	release
	end


KantoPokemonLeague_BrunosRoom_Text_Intro:
	.string "Soy BRUNO, del ALTO MANDO.\p"
	.string "Mis POKéMON y yo entrenamos los\n"
	.string "músculos hasta el límite.\p"
	.string "¡Prepárate para sentir nuestra fuerza!\n"
	.string "¡Hu-ah!$"

KantoPokemonLeague_BrunosRoom_Text_Defeat:
	.string "¿Cómo? ¿He perdido?$"

KantoPokemonLeague_BrunosRoom_Text_Post:
	.string "Mi trabajo ha terminado. Ve a\n"
	.string "enfrentarte al siguiente desafío.$"

