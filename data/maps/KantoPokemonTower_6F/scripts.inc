@ KantoPokemonTower_6F: generado por tools/kanto/convert.py a partir de PokemonTower_6F_Frlg. No editar a mano.
KantoPokemonTower_6F_MapScripts::
	.byte 0

KantoPokemonTower_6F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_ANGELICA, KantoPokemonTower_6F_Text_Obj0_Intro, KantoPokemonTower_6F_Text_Obj0_Defeat
	msgbox KantoPokemonTower_6F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_6F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_JENNIFER, KantoPokemonTower_6F_Text_Obj1_Intro, KantoPokemonTower_6F_Text_Obj1_Defeat
	msgbox KantoPokemonTower_6F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_6F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_EMILIA, KantoPokemonTower_6F_Text_Obj2_Intro, KantoPokemonTower_6F_Text_Obj2_Defeat
	msgbox KantoPokemonTower_6F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoPokemonTower_6F_EventScript_Obj3::
	finditem ITEM_RARE_CANDY
	end

KantoPokemonTower_6F_EventScript_Obj4::
	finditem ITEM_PP_UP
	end

KantoPokemonTower_6F_EventScript_MarowakGhost::
	goto_if_set FLAG_KANTO_MAROWAK_GHOST, KantoPokemonTower_6F_EventScript_MarowakGhostEnd
	lockall
	msgbox KantoPokemonTower_6F_Text_BeGoneIntruders, MSGBOX_DEFAULT
	closemessage
	setwildbattle SPECIES_MAROWAK_ALOLA, 66
	waitse
	playmoncry SPECIES_MAROWAK_ALOLA, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	setvar VAR_TEMP_1, 1
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, KantoPokemonTower_6F_EventScript_MarowakGhostRan
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, KantoPokemonTower_6F_EventScript_MarowakGhostRan
	setflag FLAG_KANTO_MAROWAK_GHOST
	msgbox KantoPokemonTower_6F_Text_GhostCalm, MSGBOX_DEFAULT
	releaseall
	end

KantoPokemonTower_6F_EventScript_MarowakGhostRan::
	msgbox KantoPokemonTower_6F_Text_GhostStill, MSGBOX_DEFAULT
	releaseall
	end

KantoPokemonTower_6F_EventScript_MarowakGhostEnd::
	end


KantoPokemonTower_6F_Text_Obj0_Intro:
	.string "Da… me… tu… ser…$"

KantoPokemonTower_6F_Text_Obj0_Defeat:
	.string "¡Grrr!$"

KantoPokemonTower_6F_Text_Obj0_After:
	.string "Me siento anémica y débil…$"

KantoPokemonTower_6F_Text_Obj1_Intro:
	.string "¡¡¡Ki… ki… ki… ki… ki!!!$"

KantoPokemonTower_6F_Text_Obj1_Defeat:
	.string "¡Kiii!$"

KantoPokemonTower_6F_Text_Obj1_After:
	.string "¿Qué está pasando aquí?$"

KantoPokemonTower_6F_Text_Obj2_Intro:
	.string "Uuff… ¡Guaa!$"

KantoPokemonTower_6F_Text_Obj2_Defeat:
	.string "¡Algo se ha caído!$"

KantoPokemonTower_6F_Text_Obj2_After:
	.string "¡No me lo creo! ¡Era un malvado espíritu!$"

KantoPokemonTower_6F_Text_BeGoneIntruders:
	.string "¡Vete… ya…! ¡Fueeera…!$"

KantoPokemonTower_6F_Text_GhostCalm:
	.string "El espíritu de MAROWAK por fin descansa\n"
	.string "en paz…$"

KantoPokemonTower_6F_Text_GhostStill:
	.string "El espíritu sigue sin encontrar la paz…$"

