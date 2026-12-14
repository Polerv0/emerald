@ KantoCeladonCity_Gym: generado por tools/kanto/convert.py a partir de CeladonCity_Gym_Frlg. No editar a mano.
KantoCeladonCity_Gym_MapScripts::
	.byte 0

KantoCeladonCity_Gym_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_KAY, KantoCeladonCity_Gym_Text_Obj0_Intro, KantoCeladonCity_Gym_Text_Obj0_Defeat
	msgbox KantoCeladonCity_Gym_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoCeladonCity_Gym_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_BRIDGET, KantoCeladonCity_Gym_Text_Obj1_Intro, KantoCeladonCity_Gym_Text_Obj1_Defeat
	msgbox KantoCeladonCity_Gym_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoCeladonCity_Gym_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_TINA, KantoCeladonCity_Gym_Text_Obj2_Intro, KantoCeladonCity_Gym_Text_Obj2_Defeat
	msgbox KantoCeladonCity_Gym_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoCeladonCity_Gym_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_LORI, KantoCeladonCity_Gym_Text_Obj4_Intro, KantoCeladonCity_Gym_Text_Obj4_Defeat
	msgbox KantoCeladonCity_Gym_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoCeladonCity_Gym_EventScript_Obj7::
	trainerbattle_single TRAINER_KANTO_MARY, KantoCeladonCity_Gym_Text_Obj7_Intro, KantoCeladonCity_Gym_Text_Obj7_Defeat
	msgbox KantoCeladonCity_Gym_Text_Obj7_After, MSGBOX_AUTOCLOSE
	end

KantoCeladonCity_Gym_EventScript_Sign0::
	msgbox KantoCeladonCity_Gym_Text_Sign0, MSGBOX_SIGN
	end

KantoCeladonCity_Gym_EventScript_Sign1::
	msgbox KantoCeladonCity_Gym_Text_Sign1, MSGBOX_SIGN
	end

KantoCeladonCity_Gym_EventScript_Leader::
	trainerbattle_single TRAINER_KANTO_ERIKA, KantoCeladonCity_Gym_Text_LeaderIntro, KantoCeladonCity_Gym_Text_LeaderDefeat, KantoCeladonCity_Gym_EventScript_LeaderDefeated, NO_MUSIC
	goto_if_unset FLAG_KANTO_RECEIVED_VICTREEBELITE, KantoCeladonCity_Gym_EventScript_LeaderGiveStone
	msgbox KantoCeladonCity_Gym_Text_LeaderPostBattle, MSGBOX_DEFAULT
	release
	end

KantoCeladonCity_Gym_EventScript_LeaderDefeated::
	message KantoCeladonCity_Gym_Text_LeaderReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_KANTO_BADGE04_GET
	msgbox KantoCeladonCity_Gym_Text_LeaderBadgeInfo, MSGBOX_DEFAULT
	goto KantoCeladonCity_Gym_EventScript_LeaderGiveStone
	end

KantoCeladonCity_Gym_EventScript_LeaderGiveStone::
	giveitem ITEM_VICTREEBELITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_VICTREEBELITE
	msgbox KantoCeladonCity_Gym_Text_LeaderStoneInfo, MSGBOX_DEFAULT
	release
	end


KantoCeladonCity_Gym_Text_Obj0_Intro:
	.string "¡El perfume de mis flores te dejará\n"
	.string "aturdido!$"

KantoCeladonCity_Gym_Text_Obj0_Defeat:
	.string "¡Qué olor tan amargo a derrota!$"

KantoCeladonCity_Gym_Text_Obj0_After:
	.string "ERIKA está al fondo, entre las flores.$"

KantoCeladonCity_Gym_Text_Obj1_Intro:
	.string "¡Este GIMNASIO es solo para chicas! …\n"
	.string "Bueno, por un CAMPEÓN haremos una\l"
	.string "excepción.$"

KantoCeladonCity_Gym_Text_Obj1_Defeat:
	.string "¡Ay, qué fuerte!$"

KantoCeladonCity_Gym_Text_Obj1_After:
	.string "Ten cuidado con la MEGA-VICTREEBEL de\n"
	.string "ERIKA.$"

KantoCeladonCity_Gym_Text_Obj2_Intro:
	.string "¡Mis POKéMON planta son preciosos y\n"
	.string "peligrosos!$"

KantoCeladonCity_Gym_Text_Obj2_Defeat:
	.string "¡Marchitos!$"

KantoCeladonCity_Gym_Text_Obj2_After:
	.string "Usa POKéMON de fuego o de hielo. ¡Shh,\n"
	.string "no digas que te lo he dicho yo!$"

KantoCeladonCity_Gym_Text_Obj4_Intro:
	.string "Riego mis plantas todos los días.\n"
	.string "¡Están fortísimas!$"

KantoCeladonCity_Gym_Text_Obj4_Defeat:
	.string "¡Me he quedado sin agua!$"

KantoCeladonCity_Gym_Text_Obj4_After:
	.string "ERIKA nos enseña arreglo floral entre\n"
	.string "combate y combate.$"

KantoCeladonCity_Gym_Text_Obj7_Intro:
	.string "¡Soy la primera aprendiz de ERIKA! ¡No\n"
	.string "pasarás!$"

KantoCeladonCity_Gym_Text_Obj7_Defeat:
	.string "¡Lo siento, maestra!$"

KantoCeladonCity_Gym_Text_Obj7_After:
	.string "ERIKA es mucho más fuerte que yo, ya\n"
	.string "verás.$"

KantoCeladonCity_Gym_Text_Sign0:
	.string "GIMNASIO POKéMON de CIUDAD AZULONA\p"
	.string "LÍDER: ERIKA$"

KantoCeladonCity_Gym_Text_Sign1:
	.string "GIMNASIO POKéMON de CIUDAD AZULONA\p"
	.string "LÍDER: ERIKA$"

KantoCeladonCity_Gym_Text_LeaderIntro:
	.string "ERIKA: Hola… Hace un tiempo precioso,\n"
	.string "¿verdad?\p"
	.string "Me había quedado dormida entre las\n"
	.string "flores…\p"
	.string "¿El CAMPEÓN de HOENN? Qué honor.\p"
	.string "Me dedico al arreglo floral y a los\n"
	.string "POKéMON de tipo planta. No pienso\l"
	.string "perder.$"

KantoCeladonCity_Gym_Text_LeaderDefeat:
	.string "Oh… Me rindo.\p"
	.string "Eres extraordinario. Toma la MEDALLA\n"
	.string "ARCOÍRIS.$"

KantoCeladonCity_Gym_Text_LeaderReceivedBadge:
	.string "¡{PLAYER} ha recibido la MEDALLA\n"
	.string "ARCOÍRIS de manos de ERIKA!$"

KantoCeladonCity_Gym_Text_LeaderBadgeInfo:
	.string "ERIKA: La MEDALLA ARCOÍRIS brilla con\n"
	.string "los siete colores de mi jardín.\p"
	.string "Y acepta también esto, por favor.$"

KantoCeladonCity_Gym_Text_LeaderStoneInfo:
	.string "ERIKA: Es una VICTREEBELITA.\n"
	.string "VICTREEBEL megaevoluciona y su trampa\l"
	.string "se vuelve mortal.\p"
	.string "Cuida bien de tus POKéMON de tipo\n"
	.string "planta.$"

KantoCeladonCity_Gym_Text_LeaderPostBattle:
	.string "ERIKA: Perder también tiene algo de\n"
	.string "bonito…\p"
	.string "Me recuerda que las flores vuelven a\n"
	.string "brotar.$"

