@ KantoPokemonLeague_LoreleisRoom: generado por tools/kanto/convert.py a partir de PokemonLeague_LoreleisRoom_Frlg. No editar a mano.
KantoPokemonLeague_LoreleisRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoPokemonLeague_LoreleisRoom_OnLoad
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, KantoPokemonLeague_LoreleisRoom_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, KantoPokemonLeague_LoreleisRoom_OnFrame
	.byte 0


KantoPokemonLeague_LoreleisRoom_SetDoorOpen:
	setmetatile 6, 1, METATILE_PokemonLeague_Door_Top_Open, 1
	setmetatile 6, 2, METATILE_PokemonLeague_Door_Mid_Open, 0
	return

KantoPokemonLeague_LoreleisRoom_OpenDoor:
	applymovement LOCALID_PLAYER, Common_Movement_Delay32
	waitmovement 0
	playse SE_DOOR
	call KantoPokemonLeague_LoreleisRoom_SetDoorOpen
	special DrawWholeMapView
	return

KantoPokemonLeague_LoreleisRoom_OnLoad:
	call_if_set FLAG_KANTO_DEFEATED_LORELEI, KantoPokemonLeague_LoreleisRoom_SetDoorOpen
	call_if_eq VAR_TEMP_1, 1, KantoPokemonLeague_LoreleisRoom_CloseEntry
	end

KantoPokemonLeague_LoreleisRoom_OnWarp:
	map_script_2 VAR_TEMP_1, 0, KantoPokemonLeague_LoreleisRoom_TurnNorth
	.2byte 0

KantoPokemonLeague_LoreleisRoom_TurnNorth:
	turnobject LOCALID_PLAYER, DIR_NORTH
	end

KantoPokemonLeague_LoreleisRoom_OnFrame:
	map_script_2 VAR_TEMP_1, 0, KantoPokemonLeague_LoreleisRoom_EnterRoom
	.2byte 0

KantoPokemonLeague_LoreleisRoom_EnterRoom:
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkUp5
	waitmovement 0
	setvar VAR_TEMP_1, 1
	playse SE_UNLOCK
	call KantoPokemonLeague_LoreleisRoom_CloseEntry
	special DrawWholeMapView
	releaseall
	end

KantoPokemonLeague_LoreleisRoom_CloseEntry:
	setmetatile 5, 11, METATILE_PokemonLeague_Entry_TopLeft_Closed, 1
	setmetatile 6, 11, METATILE_PokemonLeague_Entry_TopMid_Closed, 1
	setmetatile 7, 11, METATILE_PokemonLeague_Entry_TopRight_Closed, 1
	setmetatile 5, 12, METATILE_PokemonLeague_Entry_BottomLeft_Closed, 1
	setmetatile 6, 12, METATILE_PokemonLeague_Entry_BottomMid_Closed, 1
	setmetatile 7, 12, METATILE_PokemonLeague_Entry_BottomRight_Closed, 1
	return

KantoPokemonLeague_LoreleisRoom_EventScript_Member::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_DEFEATED_LORELEI, KantoPokemonLeague_LoreleisRoom_EventScript_MemberPost
	msgbox KantoPokemonLeague_LoreleisRoom_Text_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_KANTO_LORELEI, KantoPokemonLeague_LoreleisRoom_Text_Defeat
	setflag FLAG_KANTO_DEFEATED_LORELEI
	call KantoPokemonLeague_LoreleisRoom_OpenDoor
	msgbox KantoPokemonLeague_LoreleisRoom_Text_Post, MSGBOX_DEFAULT
	release
	end

KantoPokemonLeague_LoreleisRoom_EventScript_MemberPost::
	msgbox KantoPokemonLeague_LoreleisRoom_Text_Post, MSGBOX_DEFAULT
	release
	end


KantoPokemonLeague_LoreleisRoom_Text_Intro:
	.string "Bienvenido a la LIGA POKéMON de KANTO.\p"
	.string "Soy LORELEI, del ALTO MANDO.\p"
	.string "Nadie me supera con los POKéMON de tipo\n"
	.string "hielo.\p"
	.string "Tus POKéMON quedarán congelados a mi\n"
	.string "merced. ¿Preparado?$"

KantoPokemonLeague_LoreleisRoom_Text_Defeat:
	.string "… ¡Esto no debería pasar!$"

KantoPokemonLeague_LoreleisRoom_Text_Post:
	.string "Eres mejor de lo que pensaba. Sigue\n"
	.string "adelante.\p"
	.string "Solo has probado una pequeña parte del\n"
	.string "poder de la LIGA.$"

