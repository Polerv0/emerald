@ KantoPokemonLeague_LoreleisRoom: generado por tools/kanto/convert.py a partir de PokemonLeague_LoreleisRoom_Frlg. No editar a mano.
KantoPokemonLeague_LoreleisRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoPokemonLeague_LoreleisRoom_OnLoad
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
	end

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

