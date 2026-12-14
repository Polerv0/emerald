@ KantoCeruleanCity_Gym: generado por tools/kanto/convert.py a partir de CeruleanCity_Gym_Frlg. No editar a mano.
KantoCeruleanCity_Gym_MapScripts::
	.byte 0

KantoCeruleanCity_Gym_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_LUIS, KantoCeruleanCity_Gym_Text_Obj0_Intro, KantoCeruleanCity_Gym_Text_Obj0_Defeat
	msgbox KantoCeruleanCity_Gym_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoCeruleanCity_Gym_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_DIANA, KantoCeruleanCity_Gym_Text_Obj1_Intro, KantoCeruleanCity_Gym_Text_Obj1_Defeat
	msgbox KantoCeruleanCity_Gym_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoCeruleanCity_Gym_EventScript_Obj3::
	msgbox KantoCeruleanCity_Gym_Text_Obj3, MSGBOX_NPC
	end

KantoCeruleanCity_Gym_EventScript_Sign0::
	msgbox KantoCeruleanCity_Gym_Text_Sign0, MSGBOX_SIGN
	end

KantoCeruleanCity_Gym_EventScript_Sign1::
	msgbox KantoCeruleanCity_Gym_Text_Sign1, MSGBOX_SIGN
	end

KantoCeruleanCity_Gym_EventScript_Leader::
	trainerbattle_single TRAINER_KANTO_MISTY, KantoCeruleanCity_Gym_Text_LeaderIntro, KantoCeruleanCity_Gym_Text_LeaderDefeat, KantoCeruleanCity_Gym_EventScript_LeaderDefeated, NO_MUSIC
	goto_if_unset FLAG_KANTO_RECEIVED_SLOWBRONITE, KantoCeruleanCity_Gym_EventScript_LeaderGiveStone
	msgbox KantoCeruleanCity_Gym_Text_LeaderPostBattle, MSGBOX_DEFAULT
	release
	end

KantoCeruleanCity_Gym_EventScript_LeaderDefeated::
	message KantoCeruleanCity_Gym_Text_LeaderReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_KANTO_BADGE02_GET
	msgbox KantoCeruleanCity_Gym_Text_LeaderBadgeInfo, MSGBOX_DEFAULT
	goto KantoCeruleanCity_Gym_EventScript_LeaderGiveStone
	end

KantoCeruleanCity_Gym_EventScript_LeaderGiveStone::
	giveitem ITEM_SLOWBRONITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_SLOWBRONITE
	msgbox KantoCeruleanCity_Gym_Text_LeaderStoneInfo, MSGBOX_DEFAULT
	release
	end


KantoCeruleanCity_Gym_Text_Obj0_Intro:
	.string "¡Splash! ¡Te reto a un combate\n"
	.string "acuático!$"

KantoCeruleanCity_Gym_Text_Obj0_Defeat:
	.string "¡Glu, glu! ¡Me hundo!$"

KantoCeruleanCity_Gym_Text_Obj0_After:
	.string "MISTY nada mejor que nadie. Y combate\n"
	.string "aún mejor.$"

KantoCeruleanCity_Gym_Text_Obj1_Intro:
	.string "¡No te acerques a MISTY sin pasar por\n"
	.string "mí!$"

KantoCeruleanCity_Gym_Text_Obj1_Defeat:
	.string "¡Ay! Tú sí que mereces verla.$"

KantoCeruleanCity_Gym_Text_Obj1_After:
	.string "MISTY tiene un SLOWBRO muy especial…$"

KantoCeruleanCity_Gym_Text_Obj3:
	.string "¡Hola, aspirante! Este GIMNASIO es de\n"
	.string "tipo agua.\p"
	.string "Los movimientos de tipo planta y\n"
	.string "eléctrico son tu mejor baza.\p"
	.string "¡Ojo con el MEGA-SLOWBRO de MISTY! Es\n"
	.string "duro como un muro.$"

KantoCeruleanCity_Gym_Text_Sign0:
	.string "GIMNASIO POKéMON de CIUDAD CELESTE\p"
	.string "LÍDER: MISTY$"

KantoCeruleanCity_Gym_Text_Sign1:
	.string "GIMNASIO POKéMON de CIUDAD CELESTE\p"
	.string "LÍDER: MISTY$"

KantoCeruleanCity_Gym_Text_LeaderIntro:
	.string "MISTY: ¡Hola! Así que tú eres el famoso\n"
	.string "CAMPEÓN de HOENN.\p"
	.string "Ya me han contado que le ganaste a\n"
	.string "BROCK.\p"
	.string "Pero el agua erosiona hasta la roca más\n"
	.string "dura.\p"
	.string "¡Mi estrategia es el ataque total con\n"
	.string "POKéMON de agua!$"

KantoCeruleanCity_Gym_Text_LeaderDefeat:
	.string "¡Uf! Eres tan bueno como decían…\p"
	.string "Toma, te has ganado la MEDALLA CASCADA.$"

KantoCeruleanCity_Gym_Text_LeaderReceivedBadge:
	.string "¡{PLAYER} ha recibido la MEDALLA\n"
	.string "CASCADA de manos de MISTY!$"

KantoCeruleanCity_Gym_Text_LeaderBadgeInfo:
	.string "MISTY: Con la MEDALLA CASCADA\n"
	.string "demuestras que dominas el agua tanto\l"
	.string "como yo.\p"
	.string "Y llévate esto. Lo encontré en la orilla\n"
	.string "de la RUTA 25.$"

KantoCeruleanCity_Gym_Text_LeaderStoneInfo:
	.string "MISTY: Es una SLOWBRONITA. Con ella,\n"
	.string "SLOWBRO megaevoluciona y se vuelve\l"
	.string "casi indestructible.\p"
	.string "El siguiente GIMNASIO está en CIUDAD\n"
	.string "CARMÍN, al sur.$"

KantoCeruleanCity_Gym_Text_LeaderPostBattle:
	.string "MISTY: Algún día iré a HOENN a retar a\n"
	.string "su GIMNASIO de agua.\p"
	.string "¿Me dejarás nadar en tu playa?$"

