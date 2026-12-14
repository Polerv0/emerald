@ KantoPokemonLeague_LancesRoom: generado por tools/kanto/convert.py a partir de PokemonLeague_LancesRoom_Frlg. No editar a mano.
KantoPokemonLeague_LancesRoom_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KantoPokemonLeague_LancesRoom_OnLoad
	.byte 0


KantoPokemonLeague_LancesRoom_SetDoorOpen:
	setmetatile 6, 4, METATILE_PokemonLeague_Door_Top_Open, 1
	setmetatile 6, 5, METATILE_PokemonLeague_Door_Mid_Open, 0
	return

KantoPokemonLeague_LancesRoom_OpenDoor:
	applymovement LOCALID_PLAYER, Common_Movement_Delay32
	waitmovement 0
	playse SE_DOOR
	call KantoPokemonLeague_LancesRoom_SetDoorOpen
	special DrawWholeMapView
	return

KantoPokemonLeague_LancesRoom_OnLoad:
	call_if_set FLAG_KANTO_DEFEATED_LANCE, KantoPokemonLeague_LancesRoom_SetDoorOpen
	end

KantoPokemonLeague_LancesRoom_EventScript_Member::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_DEFEATED_LANCE, KantoPokemonLeague_LancesRoom_EventScript_MemberPost
	msgbox KantoPokemonLeague_LancesRoom_Text_Intro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_KANTO_LANCE, KantoPokemonLeague_LancesRoom_Text_Defeat
	setflag FLAG_KANTO_DEFEATED_LANCE
	call KantoPokemonLeague_LancesRoom_OpenDoor
	msgbox KantoPokemonLeague_LancesRoom_Text_Post, MSGBOX_DEFAULT
	release
	end

KantoPokemonLeague_LancesRoom_EventScript_MemberPost::
	msgbox KantoPokemonLeague_LancesRoom_Text_Post, MSGBOX_DEFAULT
	release
	end


KantoPokemonLeague_LancesRoom_Text_Intro:
	.string "¡Te estaba esperando!\p"
	.string "Soy LANCE, el líder del ALTO MANDO.\p"
	.string "Los dragones son POKéMON místicos,\n"
	.string "difíciles de capturar y de entrenar.\p"
	.string "¡Pero su poder es incomparable!\n"
	.string "¡Prepárate para perder!$"

KantoPokemonLeague_LancesRoom_Text_Defeat:
	.string "¡Increíble! Has derrotado a mis\n"
	.string "dragones.$"

KantoPokemonLeague_LancesRoom_Text_Post:
	.string "Aún queda un combate. El CAMPEÓN de\n"
	.string "KANTO, ADRIAN, te espera.\p"
	.string "Es el entrenador más fuerte que he\n"
	.string "conocido. ¡Suerte!$"

