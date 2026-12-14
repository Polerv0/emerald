@ Laboratorio del PROF. OAK (Kanto, postgame). Regala uno de los iniciales de Kanto.
KantoOaksLab_MapScripts::
	.byte 0

KantoOaksLab_EventScript_Oak::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_KANTO_STARTER, KantoOaksLab_EventScript_OakAfter
	msgbox KantoOaksLab_Text_OakWelcome, MSGBOX_DEFAULT
	release
	end

KantoOaksLab_EventScript_OakAfter::
	msgbox KantoOaksLab_Text_OakAfter, MSGBOX_DEFAULT
	release
	end

KantoOaksLab_EventScript_BulbasaurBall::
	lock
	goto_if_set FLAG_RECEIVED_KANTO_STARTER, KantoOaksLab_EventScript_EmptyBall
	setvar VAR_TEMP_2, SPECIES_BULBASAUR
	showmonpic SPECIES_BULBASAUR, 10, 3
	msgbox KantoOaksLab_Text_TakeBulbasaur, MSGBOX_YESNO
	hidemonpic
	goto_if_eq VAR_RESULT, NO, KantoOaksLab_EventScript_ThinkAgain
	givemon SPECIES_BULBASAUR, 50
	goto KantoOaksLab_EventScript_GiveStarter

KantoOaksLab_EventScript_SquirtleBall::
	lock
	goto_if_set FLAG_RECEIVED_KANTO_STARTER, KantoOaksLab_EventScript_EmptyBall
	setvar VAR_TEMP_2, SPECIES_SQUIRTLE
	showmonpic SPECIES_SQUIRTLE, 10, 3
	msgbox KantoOaksLab_Text_TakeSquirtle, MSGBOX_YESNO
	hidemonpic
	goto_if_eq VAR_RESULT, NO, KantoOaksLab_EventScript_ThinkAgain
	givemon SPECIES_SQUIRTLE, 50
	goto KantoOaksLab_EventScript_GiveStarter

KantoOaksLab_EventScript_CharmanderBall::
	lock
	goto_if_set FLAG_RECEIVED_KANTO_STARTER, KantoOaksLab_EventScript_EmptyBall
	setvar VAR_TEMP_2, SPECIES_CHARMANDER
	showmonpic SPECIES_CHARMANDER, 10, 3
	msgbox KantoOaksLab_Text_TakeCharmander, MSGBOX_YESNO
	hidemonpic
	goto_if_eq VAR_RESULT, NO, KantoOaksLab_EventScript_ThinkAgain
	givemon SPECIES_CHARMANDER, 50
	goto KantoOaksLab_EventScript_GiveStarter

KantoOaksLab_EventScript_EmptyBall::
	release
	end

KantoOaksLab_EventScript_ThinkAgain::
	msgbox KantoOaksLab_Text_ThinkAgain, MSGBOX_DEFAULT
	release
	end

KantoOaksLab_EventScript_GiveStarter::
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, KantoOaksLab_EventScript_StarterToParty
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, KantoOaksLab_EventScript_StarterToPC
	goto Common_EventScript_NoMoreRoomForPokemon
	end

KantoOaksLab_EventScript_StarterToParty::
	call KantoOaksLab_EventScript_StarterFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoOaksLab_EventScript_StarterDone
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto KantoOaksLab_EventScript_StarterDone

KantoOaksLab_EventScript_StarterToPC::
	call KantoOaksLab_EventScript_StarterFanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoOaksLab_EventScript_StarterTransferred
	call Common_EventScript_NameReceivedBoxMon
	goto KantoOaksLab_EventScript_StarterTransferred

KantoOaksLab_EventScript_StarterTransferred::
	call Common_EventScript_TransferredToPC
	goto KantoOaksLab_EventScript_StarterDone

KantoOaksLab_EventScript_StarterFanfare::
	setflag FLAG_RECEIVED_KANTO_STARTER
	removeobject LOCALID_KANTO_LAB_BALL_BULBASAUR
	removeobject LOCALID_KANTO_LAB_BALL_SQUIRTLE
	removeobject LOCALID_KANTO_LAB_BALL_CHARMANDER
	bufferspeciesname STR_VAR_1, VAR_TEMP_2
	playfanfare MUS_OBTAIN_ITEM
	message KantoOaksLab_Text_ReceivedStarter
	waitmessage
	waitfanfare
	return

KantoOaksLab_EventScript_StarterDone::
	msgbox KantoOaksLab_Text_OakAfterChoice, MSGBOX_DEFAULT
	release
	end

KantoOaksLab_EventScript_Aide::
	msgbox KantoOaksLab_Text_Aide, MSGBOX_NPC
	end

KantoOaksLab_EventScript_Computer::
	msgbox KantoOaksLab_Text_Computer, MSGBOX_SIGN
	end

KantoOaksLab_Text_OakWelcome:
	.string "OAK: ¡Vaya, vaya! Tú debes de ser\n"
	.string "{PLAYER}, el nuevo CAMPEÓN de HOENN.\p"
	.string "Mi amigo ABEDUL no para de hablar\n"
	.string "de ti.\p"
	.string "Bienvenido a KANTO. Para celebrarlo,\n"
	.string "te dejo elegir uno de los POKéMON\l"
	.string "de la mesa.\p"
	.string "Son los mismos que reciben los\n"
	.string "entrenadores novatos de aquí, pero\l"
	.string "estos ya están bien entrenados.$"

KantoOaksLab_Text_TakeBulbasaur:
	.string "¿Te quedas con BULBASAUR, el POKéMON\n"
	.string "de tipo planta?$"

KantoOaksLab_Text_TakeSquirtle:
	.string "¿Te quedas con SQUIRTLE, el POKéMON\n"
	.string "de tipo agua?$"

KantoOaksLab_Text_TakeCharmander:
	.string "¿Te quedas con CHARMANDER, el POKéMON\n"
	.string "de tipo fuego?$"

KantoOaksLab_Text_ThinkAgain:
	.string "OAK: Piénsatelo con calma.$"

KantoOaksLab_Text_ReceivedStarter:
	.string "¡{PLAYER} ha recibido a\n"
	.string "{STR_VAR_1}!$"

KantoOaksLab_Text_OakAfterChoice:
	.string "OAK: ¡Buena elección!\p"
	.string "Dicen que su línea evolutiva puede\n"
	.string "megaevolucionar con la piedra\l"
	.string "adecuada…\p"
	.string "Quizá la encuentres en algún lugar\n"
	.string "de KANTO.$"

KantoOaksLab_Text_OakAfter:
	.string "OAK: KANTO es más grande de lo que\n"
	.string "parece. ¡Explóralo a fondo!$"

KantoOaksLab_Text_Aide:
	.string "El profesor estudia cómo afectan\n"
	.string "las MEGAPIEDRAS a los POKéMON\l"
	.string "de KANTO.$"

KantoOaksLab_Text_Computer:
	.string "Hay un correo en la pantalla…\p"
	.string "Querido OAK: te envío a mi mejor\n"
	.string "entrenador. Firmado: ABEDUL.$"
