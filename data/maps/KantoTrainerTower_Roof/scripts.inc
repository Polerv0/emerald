@ KantoTrainerTower_Roof: generado por tools/kanto/convert.py a partir de TrainerTower_Roof_Frlg. No editar a mano.
KantoTrainerTower_Roof_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoTrainerTower_Roof_OnTransition
	.byte 0


KantoTrainerTower_Roof_EventScript_Owner::
	lock
	faceplayer
	msgbox KantoTrainerTower_Roof_Text_Owner, MSGBOX_DEFAULT
	goto_if_set FLAG_KANTO_TRAINER_TOWER_PRIZE, KantoTrainerTower_Roof_EventScript_OwnerDone
	msgbox KantoTrainerTower_Roof_Text_ThisIsForYou, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_PATCH
	goto_if_eq VAR_RESULT, FALSE, KantoTrainerTower_Roof_EventScript_OwnerFull
	setflag FLAG_KANTO_TRAINER_TOWER_PRIZE
KantoTrainerTower_Roof_EventScript_OwnerDone::
	msgbox KantoTrainerTower_Roof_Text_SeeYou, MSGBOX_DEFAULT
	release
	end

KantoTrainerTower_Roof_EventScript_OwnerFull::
	msgbox gText_TooBadBagIsFull, MSGBOX_DEFAULT
	release
	end
KantoTrainerTower_Roof_OnTransition::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_RIVAL_MAY_NORMAL
	checkplayergender
	goto_if_eq VAR_RESULT, MALE, KantoTrainerTower_Roof_OnTransitionEnd
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_RIVAL_BRENDAN_NORMAL
KantoTrainerTower_Roof_OnTransitionEnd::
	end

KantoTrainerTower_Roof_EventScript_Duo::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_TT_DUO_DEFEATED, KantoTrainerTower_Roof_EventScript_DuoAfter
	playbgm MUS_ENCOUNTER_ADRIAN, TRUE
	goto_if_set FLAG_TEMP_1, KantoTrainerTower_Roof_EventScript_DuoAsk
	msgbox KantoTrainerTower_Roof_Text_DuoIntro, MSGBOX_DEFAULT
	setflag FLAG_TEMP_1
KantoTrainerTower_Roof_EventScript_DuoAsk::
	msgbox KantoTrainerTower_Roof_Text_DuoAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoTrainerTower_Roof_EventScript_DuoLater
	msgbox KantoTrainerTower_Roof_Text_DuoChoose, MSGBOX_DEFAULT
	closemessage
	special SavePlayerParty
	fadescreen FADE_TO_BLACK
	choosepartyforbattle 3
	goto_if_eq VAR_RESULT, 0, KantoTrainerTower_Roof_EventScript_DuoCancel
	checkplayergender
	goto_if_eq VAR_RESULT, FEMALE, KantoTrainerTower_Roof_EventScript_DuoWithBrendan
	multi_2_vs_2 TRAINER_KANTO_POLER_TORRE, KantoTrainerTower_Roof_Text_PolerDefeat, TRAINER_KANTO_ADRIAN_TORRE, KantoTrainerTower_Roof_Text_AdrianDefeat, PARTNER_MAY
	goto KantoTrainerTower_Roof_EventScript_DuoResult
	end

KantoTrainerTower_Roof_EventScript_DuoWithBrendan::
	multi_2_vs_2 TRAINER_KANTO_POLER_TORRE, KantoTrainerTower_Roof_Text_PolerDefeat, TRAINER_KANTO_ADRIAN_TORRE, KantoTrainerTower_Roof_Text_AdrianDefeat, PARTNER_BRENDAN
KantoTrainerTower_Roof_EventScript_DuoResult::
	switch VAR_RESULT
	case 1, KantoTrainerTower_Roof_EventScript_DuoWon
	fadescreen FADE_TO_BLACK
	special SetCB2WhiteOut
	waitstate
	end

KantoTrainerTower_Roof_EventScript_DuoWon::
	setflag FLAG_KANTO_TT_DUO_DEFEATED
	msgbox KantoTrainerTower_Roof_Text_DuoWon, MSGBOX_DEFAULT
	fadedefaultbgm
	release
	end

KantoTrainerTower_Roof_EventScript_DuoCancel::
	special LoadPlayerParty
KantoTrainerTower_Roof_EventScript_DuoLater::
	msgbox KantoTrainerTower_Roof_Text_DuoLater, MSGBOX_DEFAULT
	fadedefaultbgm
	release
	end

KantoTrainerTower_Roof_EventScript_DuoAfter::
	msgbox KantoTrainerTower_Roof_Text_DuoAfter, MSGBOX_DEFAULT
	msgbox KantoTrainerTower_Roof_Text_DuoRematch, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoTrainerTower_Roof_EventScript_DuoBye
	playbgm MUS_ENCOUNTER_ADRIAN, TRUE
	goto KantoTrainerTower_Roof_EventScript_DuoAsk
	end

KantoTrainerTower_Roof_EventScript_DuoBye::
	msgbox KantoTrainerTower_Roof_Text_DuoBye, MSGBOX_DEFAULT
	release
	end

KantoTrainerTower_Roof_EventScript_Rival::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_TT_DUO_DEFEATED, KantoTrainerTower_Roof_EventScript_RivalAfter
	msgbox KantoTrainerTower_Roof_Text_Rival, MSGBOX_DEFAULT
	release
	end

KantoTrainerTower_Roof_EventScript_RivalAfter::
	msgbox KantoTrainerTower_Roof_Text_RivalAfter, MSGBOX_DEFAULT
	release
	end


KantoTrainerTower_Roof_Text_Owner:
	.string "Hola.\p"
	.string "Soy el dueño de esta TORRE.\p"
	.string "La forma en que el cielo se extiende por\n"
	.string "encima de nosotros...\p"
	.string "La manera en que nos acaricia el\n"
	.string "viento...\p"
	.string "¡Es una maravilla!...\p"
	.string "Y la forma en que has luchado... es\n"
	.string "también espectacular...$"

KantoTrainerTower_Roof_Text_ThisIsForYou:
	.string "Esto es para ti...$"

KantoTrainerTower_Roof_Text_SeeYou:
	.string "Los ENTRENADORES de la TORRE vuelven a\n"
	.string "estar en forma cada día.\p"
	.string "Espero que no me defraudes.\p"
	.string "Nos vemos.$"

KantoTrainerTower_Roof_Text_DuoIntro:
	.string "POLER: ¡Por fin! Te estábamos\n"
	.string "esperando, {PLAYER}.\p"
	.string "ADRIAN: Nos contaron que alguien de\n"
	.string "HOENN estaba arrasando en la TORRE\l"
	.string "DESAFÍO.\p"
	.string "POLER: ¡Y sabía que tenías que ser tú!\p"
	.string "ADRIAN: Esta vez no habrá exhibición.\n"
	.string "POLER y yo lucharemos juntos, codo con\l"
	.string "codo.\p"
	.string "{RIVAL}: ¡Eh, eh! ¡Dos contra uno no vale!\p"
	.string "{RIVAL}: {PLAYER}, he preparado un equipo para\n"
	.string "este combate. ¡Lucho contigo!$"

KantoTrainerTower_Roof_Text_DuoAsk:
	.string "ADRIAN: Combate doble. Tres POKéMON\n"
	.string "cada uno. ¿Estáis listos?$"

KantoTrainerTower_Roof_Text_DuoChoose:
	.string "POLER: ¡Elige a tus tres mejores! ¡Ni se\n"
	.string "te ocurra contenerte!$"

KantoTrainerTower_Roof_Text_DuoLater:
	.string "POLER: ¿Cómo que no? ¡Vale, prepárate\n"
	.string "bien y vuelve!\p"
	.string "ADRIAN: Aquí estaremos.$"

KantoTrainerTower_Roof_Text_PolerDefeat:
	.string "¡No puede ser! ¡Con ADRIAN a mi lado!$"

KantoTrainerTower_Roof_Text_AdrianDefeat:
	.string "Un equipo perfecto. Lo reconozco.$"

KantoTrainerTower_Roof_Text_DuoWon:
	.string "POLER: Uf... Ni con ADRIAN he podido...\p"
	.string "ADRIAN: No te lamentes, POLER. Hoy\n"
	.string "hemos luchado contra los mejores de\l"
	.string "HOENN.\p"
	.string "{RIVAL}: ¡Lo hemos conseguido, {PLAYER}! ¡Somos\n"
	.string "imparables!\p"
	.string "POLER: La próxima vez seré yo quien\n"
	.string "gane. ¡Te lo juro!$"

KantoTrainerTower_Roof_Text_DuoRematch:
	.string "POLER: ¿Qué? ¿Vienes a por otra? ¡Esta\n"
	.string "vez no pienso perder!$"

KantoTrainerTower_Roof_Text_DuoBye:
	.string "ADRIAN: Cuando quieras la revancha,\n"
	.string "sube a la azotea.$"

KantoTrainerTower_Roof_Text_DuoAfter:
	.string "POLER: Este viento me despeja la\n"
	.string "cabeza... Seguiré entrenando hasta\l"
	.string "superarte.\p"
	.string "ADRIAN: Y yo estaré con él para verlo.$"

KantoTrainerTower_Roof_Text_Rival:
	.string "{RIVAL}: ¡{PLAYER}! Me enteré de que POLER y\n"
	.string "ADRIAN estaban aquí arriba.\p"
	.string "No te voy a dejar luchar sin mí. ¡Mi\n"
	.string "equipo está listo para ellos!$"

KantoTrainerTower_Roof_Text_RivalAfter:
	.string "{RIVAL}: ¡Qué combate! Mi padre no se lo va a\n"
	.string "creer.\p"
	.string "Si quieres la revancha contra POLER y\n"
	.string "ADRIAN, aquí estoy. ¡Volvemos a formar\l"
	.string "equipo!$"

