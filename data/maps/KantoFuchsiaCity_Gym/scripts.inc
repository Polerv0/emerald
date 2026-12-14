@ KantoFuchsiaCity_Gym: generado por tools/kanto/convert.py a partir de FuchsiaCity_Gym_Frlg. No editar a mano.
KantoFuchsiaCity_Gym_MapScripts::
	.byte 0

KantoFuchsiaCity_Gym_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_KAYDEN, KantoFuchsiaCity_Gym_Text_Obj0_Intro, KantoFuchsiaCity_Gym_Text_Obj0_Defeat
	msgbox KantoFuchsiaCity_Gym_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoFuchsiaCity_Gym_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_KIRK, KantoFuchsiaCity_Gym_Text_Obj2_Intro, KantoFuchsiaCity_Gym_Text_Obj2_Defeat
	msgbox KantoFuchsiaCity_Gym_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoFuchsiaCity_Gym_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_EDGAR, KantoFuchsiaCity_Gym_Text_Obj3_Intro, KantoFuchsiaCity_Gym_Text_Obj3_Defeat
	msgbox KantoFuchsiaCity_Gym_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoFuchsiaCity_Gym_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_PHIL, KantoFuchsiaCity_Gym_Text_Obj4_Intro, KantoFuchsiaCity_Gym_Text_Obj4_Defeat
	msgbox KantoFuchsiaCity_Gym_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoFuchsiaCity_Gym_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_NATE, KantoFuchsiaCity_Gym_Text_Obj5_Intro, KantoFuchsiaCity_Gym_Text_Obj5_Defeat
	msgbox KantoFuchsiaCity_Gym_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoFuchsiaCity_Gym_EventScript_Obj7::
	msgbox KantoFuchsiaCity_Gym_Text_Obj7, MSGBOX_NPC
	end

KantoFuchsiaCity_Gym_EventScript_Sign0::
	msgbox KantoFuchsiaCity_Gym_Text_Sign0, MSGBOX_SIGN
	end

KantoFuchsiaCity_Gym_EventScript_Sign1::
	msgbox KantoFuchsiaCity_Gym_Text_Sign1, MSGBOX_SIGN
	end

KantoFuchsiaCity_Gym_EventScript_Leader::
	trainerbattle_single TRAINER_KANTO_KOGA, KantoFuchsiaCity_Gym_Text_LeaderIntro, KantoFuchsiaCity_Gym_Text_LeaderDefeat, KantoFuchsiaCity_Gym_EventScript_LeaderDefeated, NO_MUSIC
	goto_if_unset FLAG_KANTO_RECEIVED_GLIMMORANITE, KantoFuchsiaCity_Gym_EventScript_LeaderGiveStone
	msgbox KantoFuchsiaCity_Gym_Text_LeaderPostBattle, MSGBOX_DEFAULT
	release
	end

KantoFuchsiaCity_Gym_EventScript_LeaderDefeated::
	message KantoFuchsiaCity_Gym_Text_LeaderReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_KANTO_BADGE05_GET
	msgbox KantoFuchsiaCity_Gym_Text_LeaderBadgeInfo, MSGBOX_DEFAULT
	goto KantoFuchsiaCity_Gym_EventScript_LeaderGiveStone
	end

KantoFuchsiaCity_Gym_EventScript_LeaderGiveStone::
	giveitem ITEM_GLIMMORANITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_GLIMMORANITE
	msgbox KantoFuchsiaCity_Gym_Text_LeaderStoneInfo, MSGBOX_DEFAULT
	release
	end


KantoFuchsiaCity_Gym_Text_Obj0_Intro:
	.string "¡Mis malabares hipnotizan a cualquiera!$"

KantoFuchsiaCity_Gym_Text_Obj0_Defeat:
	.string "¡Se me han caído las bolas!$"

KantoFuchsiaCity_Gym_Text_Obj0_After:
	.string "Hay paredes que no se ven. ¡Tantea\n"
	.string "bien!$"

KantoFuchsiaCity_Gym_Text_Obj2_Intro:
	.string "¡Ja! ¡Te has chocado con un muro\n"
	.string "invisible!$"

KantoFuchsiaCity_Gym_Text_Obj2_Defeat:
	.string "¡Me he chocado yo!$"

KantoFuchsiaCity_Gym_Text_Obj2_After:
	.string "KOGA está en el centro.$"

KantoFuchsiaCity_Gym_Text_Obj3_Intro:
	.string "¡Mis POKéMON venenosos están bien\n"
	.string "domados!$"

KantoFuchsiaCity_Gym_Text_Obj3_Defeat:
	.string "¡Se me han escapado!$"

KantoFuchsiaCity_Gym_Text_Obj3_After:
	.string "Cuidado con el veneno de KOGA.$"

KantoFuchsiaCity_Gym_Text_Obj4_Intro:
	.string "¡Domar POKéMON venenosos es un arte!$"

KantoFuchsiaCity_Gym_Text_Obj4_Defeat:
	.string "¡Qué mordedura!$"

KantoFuchsiaCity_Gym_Text_Obj4_After:
	.string "KOGA es el mejor domador de todos.$"

KantoFuchsiaCity_Gym_Text_Obj5_Intro:
	.string "¡Mírame bien… y piérdete!$"

KantoFuchsiaCity_Gym_Text_Obj5_Defeat:
	.string "¡Me he perdido yo!$"

KantoFuchsiaCity_Gym_Text_Obj5_After:
	.string "Los muros invisibles cambian tu forma\n"
	.string "de pensar.$"

KantoFuchsiaCity_Gym_Text_Obj7:
	.string "¡Hola, aspirante! Este GIMNASIO es de\n"
	.string "tipo veneno.\p"
	.string "Hay muros invisibles por todas partes.\n"
	.string "¡Tantea el camino!\p"
	.string "Usa POKéMON de tipo tierra o psíquico.\n"
	.string "¡Y ojo con la MEGA-GLIMMORA de KOGA:\l"
	.string "sus ataques de roca y veneno pegan\l"
	.string "durísimo!$"

KantoFuchsiaCity_Gym_Text_Sign0:
	.string "GIMNASIO POKéMON de CIUDAD FUCSIA\p"
	.string "LÍDER: KOGA$"

KantoFuchsiaCity_Gym_Text_Sign1:
	.string "GIMNASIO POKéMON de CIUDAD FUCSIA\p"
	.string "LÍDER: KOGA$"

KantoFuchsiaCity_Gym_Text_LeaderIntro:
	.string "KOGA: ¡Fu, fu, fu! ¿Has encontrado el\n"
	.string "camino entre mis muros invisibles?\p"
	.string "Un ninja nunca se deja ver… pero hoy\n"
	.string "haré una excepción por el CAMPEÓN de\l"
	.string "HOENN.\p"
	.string "¡Contempla el arte del veneno y la\n"
	.string "confusión!$"

KantoFuchsiaCity_Gym_Text_LeaderDefeat:
	.string "¡Mm! Has superado mis técnicas ninja.\p"
	.string "Te has ganado la MEDALLA ALMA.$"

KantoFuchsiaCity_Gym_Text_LeaderReceivedBadge:
	.string "¡{PLAYER} ha recibido la MEDALLA ALMA de\n"
	.string "manos de KOGA!$"

KantoFuchsiaCity_Gym_Text_LeaderBadgeInfo:
	.string "KOGA: La MEDALLA ALMA es prueba de que\n"
	.string "tu espíritu no se envenena con\l"
	.string "facilidad.\p"
	.string "Toma también esto. Lo encontré en una\n"
	.string "cueva de PALDEA durante mi\l"
	.string "entrenamiento.$"

KantoFuchsiaCity_Gym_Text_LeaderStoneInfo:
	.string "KOGA: Es una GLIMMORANITA. GLIMMORA\n"
	.string "megaevoluciona y su veneno cristalino\l"
	.string "lo atraviesa todo.\p"
	.string "¡Fu, fu, fu! Te queda poco para la\n"
	.string "MESETA AÑIL.$"

KantoFuchsiaCity_Gym_Text_LeaderPostBattle:
	.string "KOGA: Mi hija JANINE algún día ocupará\n"
	.string "mi lugar.\p"
	.string "Me gustaría que combatiera contigo.$"

