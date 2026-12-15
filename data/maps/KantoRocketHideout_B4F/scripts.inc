@ KantoRocketHideout_B4F: generado por tools/kanto/convert.py a partir de RocketHideout_B4F_Frlg. No editar a mano.
KantoRocketHideout_B4F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoRocketHideout_B4F_OnTransition
	.byte 0

KantoRocketHideout_B4F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_HIDEOUT_GRUNT_9, KantoRocketHideout_B4F_Text_Obj2_Intro, KantoRocketHideout_B4F_Text_Obj2_Defeat
	msgbox KantoRocketHideout_B4F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRocketHideout_B4F_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_HIDEOUT_GRUNT_10, KantoRocketHideout_B4F_Text_Obj4_Intro, KantoRocketHideout_B4F_Text_Obj4_Defeat
	msgbox KantoRocketHideout_B4F_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRocketHideout_B4F_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_HIDEOUT_GRUNT_11, KantoRocketHideout_B4F_Text_Obj5_Intro, KantoRocketHideout_B4F_Text_Obj5_Defeat
	msgbox KantoRocketHideout_B4F_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoRocketHideout_B4F_EventScript_Obj6::
	finditem ITEM_TM_SLUDGE_BOMB
	end

KantoRocketHideout_B4F_EventScript_Obj7::
	finditem ITEM_MAX_ETHER
	end

KantoRocketHideout_B4F_EventScript_Obj8::
	finditem ITEM_CALCIUM
	end

KantoRocketHideout_B4F_EventScript_Boss::
	trainerbattle_single TRAINER_KANTO_ATLAS, KantoRocketHideout_B4F_Text_BossIntro, KantoRocketHideout_B4F_Text_BossDefeat, KantoRocketHideout_B4F_EventScript_BossDefeated
	goto_if_unset FLAG_KANTO_RECEIVED_VENUSAURITE, KantoRocketHideout_B4F_EventScript_BossGive
	msgbox KantoRocketHideout_B4F_Text_BossPost, MSGBOX_DEFAULT
	release
	end

KantoRocketHideout_B4F_EventScript_BossDefeated::
	msgbox KantoRocketHideout_B4F_Text_BossReward, MSGBOX_DEFAULT
	goto KantoRocketHideout_B4F_EventScript_BossGive
	end

KantoRocketHideout_B4F_EventScript_BossGive::
	giveitem ITEM_VENUSAURITE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_VENUSAURITE
	msgbox KantoRocketHideout_B4F_Text_BossPost, MSGBOX_DEFAULT
	release
	end
KantoRocketHideout_B4F_OnTransition:
	setdynamicwarp MAP_KANTO_ROCKET_HIDEOUT_B4F, 20, 23
	end


KantoRocketHideout_B4F_Text_Obj2_Intro:
	.string "¿Vienes a por ATLAS? ¡Primero tendrás\n"
	.string "que pasar por encima de mí!$"

KantoRocketHideout_B4F_Text_Obj2_Defeat:
	.string "¡No!$"

KantoRocketHideout_B4F_Text_Obj2_After:
	.string "¡Oh, no! ATLAS se va a enfadar…$"

KantoRocketHideout_B4F_Text_Obj4_Intro:
	.string "¿Acaso no ves la belleza de nuestros\n"
	.string "actos malvados?$"

KantoRocketHideout_B4F_Text_Obj4_Defeat:
	.string "¡Ayayay!$"

KantoRocketHideout_B4F_Text_Obj4_After:
	.string "¡ATLAS! ¡Siento haberle fallado!$"

KantoRocketHideout_B4F_Text_Obj5_Intro:
	.string "¡Te conozco! ¡Eres el CAMPEÓN de HOENN!$"

KantoRocketHideout_B4F_Text_Obj5_Defeat:
	.string "¡Me han vuelto a machacar!$"

KantoRocketHideout_B4F_Text_Obj5_After:
	.string "¿Tienes algo en contra del TEAM\n"
	.string "ROCKET?$"

KantoRocketHideout_B4F_Text_BossIntro:
	.string "ATLAS: Vaya, vaya. El famoso CAMPEÓN de\n"
	.string "HOENN en nuestra GUARIDA.\p"
	.string "GIOVANNI nos abandonó, pero el TEAM\n"
	.string "ROCKET no ha muerto.\p"
	.string "Yo, ATLAS, devolveré a la organización\n"
	.string "su antigua gloria.\p"
	.string "¡Y empezaré quitándote de en medio!$"

KantoRocketHideout_B4F_Text_BossDefeat:
	.string "¡Imposible! ¿Cómo puede un crío…?$"

KantoRocketHideout_B4F_Text_BossReward:
	.string "ATLAS: Ya veo… Contra alguien como tú,\n"
	.string "no tenemos nada que hacer.\p"
	.string "Llévate esto. Lo robamos del\n"
	.string "laboratorio de un tal OAK.$"

KantoRocketHideout_B4F_Text_BossPost:
	.string "ATLAS: Hemos perdido la GUARIDA…\p"
	.string "Pero ATENEA sigue en SILPH S.A. ¡Ella no\n"
	.string "será tan blanda!$"

