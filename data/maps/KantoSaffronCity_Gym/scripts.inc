@ KantoSaffronCity_Gym: generado por tools/kanto/convert.py a partir de SaffronCity_Gym_Frlg. No editar a mano.
KantoSaffronCity_Gym_MapScripts::
	.byte 0

KantoSaffronCity_Gym_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_CAMERON, KantoSaffronCity_Gym_Text_Obj0_Intro, KantoSaffronCity_Gym_Text_Obj0_Defeat
	msgbox KantoSaffronCity_Gym_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSaffronCity_Gym_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_JOHAN, KantoSaffronCity_Gym_Text_Obj1_Intro, KantoSaffronCity_Gym_Text_Obj1_Defeat
	msgbox KantoSaffronCity_Gym_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSaffronCity_Gym_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_AMANDA, KantoSaffronCity_Gym_Text_Obj3_Intro, KantoSaffronCity_Gym_Text_Obj3_Defeat
	msgbox KantoSaffronCity_Gym_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSaffronCity_Gym_EventScript_Obj7::
	trainerbattle_single TRAINER_KANTO_TYRON, KantoSaffronCity_Gym_Text_Obj7_Intro, KantoSaffronCity_Gym_Text_Obj7_Defeat
	msgbox KantoSaffronCity_Gym_Text_Obj7_After, MSGBOX_AUTOCLOSE
	end

KantoSaffronCity_Gym_EventScript_Obj8::
	msgbox KantoSaffronCity_Gym_Text_Obj8, MSGBOX_NPC
	end

KantoSaffronCity_Gym_EventScript_Sign0::
	msgbox KantoSaffronCity_Gym_Text_Sign0, MSGBOX_SIGN
	end

KantoSaffronCity_Gym_EventScript_Sign1::
	msgbox KantoSaffronCity_Gym_Text_Sign1, MSGBOX_SIGN
	end

KantoSaffronCity_Gym_EventScript_Leader::
	trainerbattle_single TRAINER_KANTO_SABRINA, KantoSaffronCity_Gym_Text_LeaderIntro, KantoSaffronCity_Gym_Text_LeaderDefeat, KantoSaffronCity_Gym_EventScript_LeaderDefeated, NO_MUSIC
	goto_if_unset FLAG_KANTO_RECEIVED_MEOWSTICITE, KantoSaffronCity_Gym_EventScript_LeaderGiveStone
	msgbox KantoSaffronCity_Gym_Text_LeaderPostBattle, MSGBOX_DEFAULT
	release
	end

KantoSaffronCity_Gym_EventScript_LeaderDefeated::
	message KantoSaffronCity_Gym_Text_LeaderReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_KANTO_BADGE06_GET
	msgbox KantoSaffronCity_Gym_Text_LeaderBadgeInfo, MSGBOX_DEFAULT
	goto KantoSaffronCity_Gym_EventScript_LeaderGiveStone
	end

KantoSaffronCity_Gym_EventScript_LeaderGiveStone::
	giveitem ITEM_MEOWSTICITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_MEOWSTICITE
	msgbox KantoSaffronCity_Gym_Text_LeaderStoneInfo, MSGBOX_DEFAULT
	release
	end


KantoSaffronCity_Gym_Text_Obj0_Intro:
	.string "Siento tu presencia… Eres poderoso.$"

KantoSaffronCity_Gym_Text_Obj0_Defeat:
	.string "Mi mente se ha nublado…$"

KantoSaffronCity_Gym_Text_Obj0_After:
	.string "Las baldosas te llevan de sala en sala.\n"
	.string "Concéntrate.$"

KantoSaffronCity_Gym_Text_Obj1_Intro:
	.string "SABRINA nos enseñó a leer la mente. Ya\n"
	.string "sé qué vas a hacer.$"

KantoSaffronCity_Gym_Text_Obj1_Defeat:
	.string "¡No lo había leído!$"

KantoSaffronCity_Gym_Text_Obj1_After:
	.string "Tu mente es demasiado fuerte para mí.$"

KantoSaffronCity_Gym_Text_Obj3_Intro:
	.string "Los espíritus me avisaron de tu\n"
	.string "llegada…$"

KantoSaffronCity_Gym_Text_Obj3_Defeat:
	.string "¡Los espíritus se han ido!$"

KantoSaffronCity_Gym_Text_Obj3_After:
	.string "Hasta los fantasmas te respetan.$"

KantoSaffronCity_Gym_Text_Obj7_Intro:
	.string "Con la mente puedo mover objetos. ¡Y\n"
	.string "vencerte!$"

KantoSaffronCity_Gym_Text_Obj7_Defeat:
	.string "¡Mi concentración!$"

KantoSaffronCity_Gym_Text_Obj7_After:
	.string "SABRINA está en la sala central.$"

KantoSaffronCity_Gym_Text_Obj8:
	.string "¡Hola, aspirante! Este GIMNASIO es de\n"
	.string "tipo psíquico.\p"
	.string "Las baldosas teletransportan de una\n"
	.string "sala a otra.\p"
	.string "Usa POKéMON de tipo bicho, fantasma o\n"
	.string "siniestro. ¡Y cuidado con el\l"
	.string "MEGA-MEOWSTIC de SABRINA!$"

KantoSaffronCity_Gym_Text_Sign0:
	.string "GIMNASIO POKéMON de CIUDAD AZAFRÁN\p"
	.string "LÍDER: SABRINA$"

KantoSaffronCity_Gym_Text_Sign1:
	.string "GIMNASIO POKéMON de CIUDAD AZAFRÁN\p"
	.string "LÍDER: SABRINA$"

KantoSaffronCity_Gym_Text_LeaderIntro:
	.string "SABRINA: Sabía que vendrías.\p"
	.string "Hace tres días tuve una visión: un\n"
	.string "CAMPEÓN llegado del sur entraba por esa\l"
	.string "puerta.\p"
	.string "No me gusta combatir, pero si es tu\n"
	.string "deseo… te enseñaré mis poderes.$"

KantoSaffronCity_Gym_Text_LeaderDefeat:
	.string "Esto… no lo había previsto.\p"
	.string "Tu poder supera lo que vi. Te has ganado\n"
	.string "la MEDALLA PANTANO.$"

KantoSaffronCity_Gym_Text_LeaderReceivedBadge:
	.string "¡{PLAYER} ha recibido la MEDALLA\n"
	.string "PANTANO de manos de SABRINA!$"

KantoSaffronCity_Gym_Text_LeaderBadgeInfo:
	.string "SABRINA: Con esa MEDALLA, ningún\n"
	.string "POKéMON dudará de tus órdenes.\p"
	.string "Acepta también esto. Lo vi en tus manos\n"
	.string "en mi visión.$"

KantoSaffronCity_Gym_Text_LeaderStoneInfo:
	.string "SABRINA: Es una MEOWSTICITA. MEOWSTIC\n"
	.string "megaevoluciona y su mente se vuelve\l"
	.string "imparable.\p"
	.string "Tu destino te espera en la MESETA AÑIL.$"

KantoSaffronCity_Gym_Text_LeaderPostBattle:
	.string "SABRINA: El futuro no está escrito…\p"
	.string "Hoy lo he aprendido gracias a ti.$"

