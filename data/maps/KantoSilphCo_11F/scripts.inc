@ KantoSilphCo_11F: generado por tools/kanto/convert.py a partir de SilphCo_11F_Frlg. No editar a mano.
KantoSilphCo_11F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSilphCo_11F_OnTransition
	.byte 0

KantoSilphCo_11F_EventScript_Obj1::
	msgbox KantoSilphCo_11F_Text_Obj1, MSGBOX_NPC
	end

KantoSilphCo_11F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_17, KantoSilphCo_11F_Text_Obj3_Intro, KantoSilphCo_11F_Text_Obj3_Defeat
	msgbox KantoSilphCo_11F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_11F_EventScript_Obj4::
	finditem ITEM_ZINC
	end

KantoSilphCo_11F_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_18, KantoSilphCo_11F_Text_Obj5_Intro, KantoSilphCo_11F_Text_Obj5_Defeat
	msgbox KantoSilphCo_11F_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_11F_EventScript_Sign5::
	msgbox KantoSilphCo_11F_Text_Sign5, MSGBOX_SIGN
	end

KantoSilphCo_11F_EventScript_Boss::
	trainerbattle_single TRAINER_KANTO_ATENEA, KantoSilphCo_11F_Text_BossIntro, KantoSilphCo_11F_Text_BossDefeat, KantoSilphCo_11F_EventScript_BossDefeated
	goto_if_unset FLAG_KANTO_DEFEATED_ATENEA_REWARD, KantoSilphCo_11F_EventScript_BossGive
	msgbox KantoSilphCo_11F_Text_BossPost, MSGBOX_DEFAULT
	release
	end

KantoSilphCo_11F_EventScript_BossDefeated::
	msgbox KantoSilphCo_11F_Text_BossReward, MSGBOX_DEFAULT
	goto KantoSilphCo_11F_EventScript_BossGive
	end

KantoSilphCo_11F_EventScript_BossGive::
	giveitem ITEM_ULTRA_BALL
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_DEFEATED_ATENEA_REWARD
	msgbox KantoSilphCo_11F_Text_BossPost, MSGBOX_DEFAULT
	release
	end
KantoSilphCo_11F_EventScript_President::
	lock
	faceplayer
	goto_if_set FLAG_KANTO_RECEIVED_CHARIZARDITES, KantoSilphCo_11F_EventScript_PresidentDone
	goto_if_not_defeated TRAINER_KANTO_ATENEA, KantoSilphCo_11F_EventScript_PresidentHelp
	msgbox KantoSilphCo_11F_Text_PresidentThanks, MSGBOX_DEFAULT
	giveitem ITEM_CHARIZARDITE_X
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	giveitem ITEM_CHARIZARDITE_Y
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_RECEIVED_CHARIZARDITES
	msgbox KantoSilphCo_11F_Text_PresidentStones, MSGBOX_DEFAULT
	release
	end

KantoSilphCo_11F_EventScript_PresidentHelp::
	msgbox KantoSilphCo_11F_Text_PresidentHelp, MSGBOX_DEFAULT
	release
	end

KantoSilphCo_11F_EventScript_PresidentDone::
	msgbox KantoSilphCo_11F_Text_PresidentDone, MSGBOX_DEFAULT
	release
	end
KantoSilphCo_11F_OnTransition:
	setdynamicwarp MAP_KANTO_SILPH_CO_11F, 13, 3
	end


KantoSilphCo_11F_Text_Obj1:
	.string "SECRETARIA: ¡Gracias por venir!\p"
	.string "Todos los que trabajamos para el\n"
	.string "PRESIDENTE admiramos tu valor.$"

KantoSilphCo_11F_Text_Obj3_Intro:
	.string "¡Alto! ¿Tienes una cita con ATENEA?$"

KantoSilphCo_11F_Text_Obj3_Defeat:
	.string "¡Auch! ¡Me han derribado!$"

KantoSilphCo_11F_Text_Obj3_After:
	.string "Ten cuidado, ¡Los POKéMON de ATENEA\n"
	.string "son terribles!$"

KantoSilphCo_11F_Text_Obj5_Intro:
	.string "¡Alto ahí! ¡No te muevas!$"

KantoSilphCo_11F_Text_Obj5_Defeat:
	.string "No… ¡Por favor!$"

KantoSilphCo_11F_Text_Obj5_After:
	.string "¿¡Qué!? ¿Quieres ver a ATENEA?$"

KantoSilphCo_11F_Text_Sign5:
	.string "OFICINA CENTRAL DE SILPH S.A.\p"
	.string "P10$"

KantoSilphCo_11F_Text_BossIntro:
	.string "ATENEA: ¿Tú eres quien ha echado a\n"
	.string "ATLAS de la GUARIDA?\p"
	.string "Con la tecnología de SILPH S.A., el TEAM\n"
	.string "ROCKET volverá a ser temido.\p"
	.string "¡No pienso dejar que lo estropees!$"

KantoSilphCo_11F_Text_BossDefeat:
	.string "¡No…! ¡Mis POKéMON…!$"

KantoSilphCo_11F_Text_BossReward:
	.string "ATENEA: Está bien, tú ganas.\p"
	.string "El TEAM ROCKET se disuelve… al menos\n"
	.string "por ahora.\p"
	.string "Toma, quédate con esto y déjanos\n"
	.string "marchar.$"

KantoSilphCo_11F_Text_BossPost:
	.string "ATENEA: Ve a hablar con el PRESIDENTE.\p"
	.string "Estará deseando darte las gracias…$"

KantoSilphCo_11F_Text_PresidentHelp:
	.string "PRESIDENTE: ¡Por favor, ayúdanos! ¡Esa\n"
	.string "mujer quiere los planos de la MASTER\l"
	.string "BALL!$"

KantoSilphCo_11F_Text_PresidentThanks:
	.string "PRESIDENTE: ¡Gracias! ¡Has salvado a\n"
	.string "SILPH S.A.!\p"
	.string "No sé cómo agradecértelo… Ya tienes\n"
	.string "una MASTER BALL, ¿verdad?\p"
	.string "Entonces acepta estas piedras. Las\n"
	.string "estudiábamos en nuestro laboratorio.$"

KantoSilphCo_11F_Text_PresidentStones:
	.string "PRESIDENTE: Son la CHARIZARDITA X y la\n"
	.string "CHARIZARDITA Y.\p"
	.string "Con una de ellas, CHARIZARD\n"
	.string "megaevoluciona. ¡Cada una de una forma\l"
	.string "distinta!$"

KantoSilphCo_11F_Text_PresidentDone:
	.string "PRESIDENTE: SILPH S.A. siempre estará\n"
	.string "en deuda contigo.$"

