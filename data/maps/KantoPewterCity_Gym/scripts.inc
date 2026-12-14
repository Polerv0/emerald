@ KantoPewterCity_Gym: generado por tools/kanto/convert.py a partir de PewterCity_Gym_Frlg. No editar a mano.
KantoPewterCity_Gym_MapScripts::
	.byte 0

KantoPewterCity_Gym_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_LIAM, KantoPewterCity_Gym_Text_Obj1_Intro, KantoPewterCity_Gym_Text_Obj1_Defeat
	msgbox KantoPewterCity_Gym_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoPewterCity_Gym_EventScript_Obj2::
	msgbox KantoPewterCity_Gym_Text_Obj2, MSGBOX_NPC
	end

KantoPewterCity_Gym_EventScript_Sign0::
	msgbox KantoPewterCity_Gym_Text_Sign0, MSGBOX_SIGN
	end

KantoPewterCity_Gym_EventScript_Sign1::
	msgbox KantoPewterCity_Gym_Text_Sign1, MSGBOX_SIGN
	end

KantoPewterCity_Gym_EventScript_Brock::
	trainerbattle_single TRAINER_KANTO_BROCK, KantoPewterCity_Gym_Text_BrockIntro, KantoPewterCity_Gym_Text_BrockDefeat, KantoPewterCity_Gym_EventScript_BrockDefeated, NO_MUSIC
	goto_if_unset FLAG_KANTO_RECEIVED_AERODACTYLITE, KantoPewterCity_Gym_EventScript_GiveAerodactylite
	msgbox KantoPewterCity_Gym_Text_BrockPostBattle, MSGBOX_DEFAULT
	release
	end

KantoPewterCity_Gym_EventScript_BrockDefeated::
	message KantoPewterCity_Gym_Text_ReceivedBoulderBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_KANTO_BADGE01_GET
	msgbox KantoPewterCity_Gym_Text_BoulderBadgeInfo, MSGBOX_DEFAULT
	goto KantoPewterCity_Gym_EventScript_GiveAerodactylite
	end

KantoPewterCity_Gym_EventScript_GiveAerodactylite::
	giveitem ITEM_AERODACTYLITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_AERODACTYLITE
	msgbox KantoPewterCity_Gym_Text_ExplainAerodactylite, MSGBOX_DEFAULT
	release
	end


KantoPewterCity_Gym_Text_Obj1_Intro:
	.string "¡Alto! Aún no estás a la altura de BROCK.\p"
	.string "… ¿Cómo que eres CAMPEÓN de HOENN?$"

KantoPewterCity_Gym_Text_Obj1_Defeat:
	.string "¡Vaya! Eres de verdad muy fuerte.$"

KantoPewterCity_Gym_Text_Obj1_After:
	.string "BROCK te espera. Sus POKéMON son duros\n"
	.string "como diamantes.$"

KantoPewterCity_Gym_Text_Obj2:
	.string "¡Hola, aspirante! Este GIMNASIO es de\n"
	.string "tipo roca.\p"
	.string "Los movimientos de agua, planta, lucha,\n"
	.string "tierra y acero son tus mejores aliados.\p"
	.string "¡Y cuidado con el MEGA-AERODACTYL de\n"
	.string "BROCK!$"

KantoPewterCity_Gym_Text_Sign0:
	.string "GIMNASIO POKéMON de CIUDAD PLATEADA\p"
	.string "LÍDER: BROCK$"

KantoPewterCity_Gym_Text_Sign1:
	.string "GIMNASIO POKéMON de CIUDAD PLATEADA\p"
	.string "LÍDER: BROCK$"

KantoPewterCity_Gym_Text_BrockIntro:
	.string "BROCK: Así que tú eres el CAMPEÓN de\n"
	.string "HOENN del que habla todo KANTO.\p"
	.string "Soy BROCK, líder del GIMNASIO de CIUDAD\n"
	.string "PLATEADA.\p"
	.string "Mi voluntad es dura como la roca, y mis\n"
	.string "POKéMON también.\p"
	.string "¡Veamos si tu título es tan sólido como\n"
	.string "dicen!$"

KantoPewterCity_Gym_Text_BrockDefeat:
	.string "He subestimado a un CAMPEÓN…\p"
	.string "Está bien. Te has ganado la MEDALLA\n"
	.string "ROCA.$"

KantoPewterCity_Gym_Text_ReceivedBoulderBadge:
	.string "¡{PLAYER} ha recibido la MEDALLA ROCA de\n"
	.string "manos de BROCK!$"

KantoPewterCity_Gym_Text_BoulderBadgeInfo:
	.string "BROCK: Esa MEDALLA demuestra que has\n"
	.string "superado el primer GIMNASIO de KANTO.\p"
	.string "Y toma esto también. Me lo regaló un\n"
	.string "investigador del MUSEO.$"

KantoPewterCity_Gym_Text_ExplainAerodactylite:
	.string "BROCK: Es una AERODACTILITA, la\n"
	.string "MEGAPIEDRA de AERODACTYL.\p"
	.string "Cuando el MUSEO vuelva a abrir, quizá\n"
	.string "puedas revivir un AERODACTYL a partir\l"
	.string "de un fósil.\p"
	.string "Sigue hacia el este. Te esperan siete\n"
	.string "GIMNASIOS más.$"

KantoPewterCity_Gym_Text_BrockPostBattle:
	.string "BROCK: Hay entrenadores fuertes en\n"
	.string "todas las regiones.\p"
	.string "Me alegra ver que HOENN cuida tan bien a\n"
	.string "los suyos.$"

