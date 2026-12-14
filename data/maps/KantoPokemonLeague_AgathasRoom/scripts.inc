@ KantoPokemonLeague_AgathasRoom: generado por tools/kanto/convert.py a partir de PokemonLeague_AgathasRoom_Frlg. No editar a mano.
KantoPokemonLeague_AgathasRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoPokemonLeague_AgathasRoom_OnLoad
	.byte 0


KantoPokemonLeague_AgathasRoom_SetDoorOpen:
	setmetatile 6, 1, METATILE_PokemonLeague_Door_Top_Open, 1
	setmetatile 6, 2, METATILE_PokemonLeague_Door_Mid_Open, 0
	return

KantoPokemonLeague_AgathasRoom_OpenDoor:
	applymovement LOCALID_PLAYER, Common_Movement_Delay32
	waitmovement 0
	playse SE_DOOR
	call KantoPokemonLeague_AgathasRoom_SetDoorOpen
	special DrawWholeMapView
	return

KantoPokemonLeague_AgathasRoom_OnLoad:
	call_if_set FLAG_KANTO_DEFEATED_AGATHA, KantoPokemonLeague_AgathasRoom_SetDoorOpen
	end

KantoPokemonLeague_AgathasRoom_EventScript_Member::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_DEFEATED_AGATHA, KantoPokemonLeague_AgathasRoom_EventScript_MemberPost
	msgbox KantoPokemonLeague_AgathasRoom_Text_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_KANTO_AGATHA, KantoPokemonLeague_AgathasRoom_Text_Defeat
	setflag FLAG_KANTO_DEFEATED_AGATHA
	call KantoPokemonLeague_AgathasRoom_OpenDoor
	msgbox KantoPokemonLeague_AgathasRoom_Text_Post, MSGBOX_DEFAULT
	release
	end

KantoPokemonLeague_AgathasRoom_EventScript_MemberPost::
	msgbox KantoPokemonLeague_AgathasRoom_Text_Post, MSGBOX_DEFAULT
	release
	end


KantoPokemonLeague_AgathasRoom_Text_Intro:
	.string "Soy AGATHA, del ALTO MANDO.\p"
	.string "Ese viejo de OAK dice que los POKéMON\n"
	.string "son para quererlos…\p"
	.string "¡Bah! Los POKéMON son para combatir.\n"
	.string "¡Te enseñaré cómo combate una\l"
	.string "entrenadora de verdad!$"

KantoPokemonLeague_AgathasRoom_Text_Defeat:
	.string "¡Oh, cielos! Eres especial, muchacho.$"

KantoPokemonLeague_AgathasRoom_Text_Post:
	.string "Has ganado. Ahora entiendo por qué eres\n"
	.string "CAMPEÓN en HOENN.\p"
	.string "Sigue adelante. LANCE te está\n"
	.string "esperando.$"

