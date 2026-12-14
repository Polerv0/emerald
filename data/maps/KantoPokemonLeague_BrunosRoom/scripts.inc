@ KantoPokemonLeague_BrunosRoom: generado por tools/kanto/convert.py a partir de PokemonLeague_BrunosRoom_Frlg. No editar a mano.
KantoPokemonLeague_BrunosRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoPokemonLeague_BrunosRoom_OnLoad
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
	end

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

