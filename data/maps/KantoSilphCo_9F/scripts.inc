@ KantoSilphCo_9F: generado por tools/kanto/convert.py a partir de SilphCo_9F_Frlg. No editar a mano.
KantoSilphCo_9F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSilphCo_9F_OnTransition
	.byte 0

KantoSilphCo_9F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_ED, KantoSilphCo_9F_Text_Obj0_Intro, KantoSilphCo_9F_Text_Obj0_Defeat
	msgbox KantoSilphCo_9F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_9F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_14, KantoSilphCo_9F_Text_Obj1_Intro, KantoSilphCo_9F_Text_Obj1_Defeat
	msgbox KantoSilphCo_9F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_9F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_15, KantoSilphCo_9F_Text_Obj3_Intro, KantoSilphCo_9F_Text_Obj3_Defeat
	msgbox KantoSilphCo_9F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_9F_EventScript_Sign18::
	msgbox KantoSilphCo_9F_Text_Sign18, MSGBOX_SIGN
	end

KantoSilphCo_9F_EventScript_HealWoman::
	lock
	faceplayer
	msgbox KantoSilphCo_9F_Text_Rest, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox KantoSilphCo_9F_Text_DontGiveUp, MSGBOX_DEFAULT
	release
	end
KantoSilphCo_9F_OnTransition:
	setdynamicwarp MAP_KANTO_SILPH_CO_9F, 24, 3
	end


KantoSilphCo_9F_Text_Obj0_Intro:
	.string "¡Tus POKéMON tienen puntos débiles! ¡Yo\n"
	.string "puedo verlos!$"

KantoSilphCo_9F_Text_Obj0_Defeat:
	.string "¡Me has machacado!$"

KantoSilphCo_9F_Text_Obj0_After:
	.string "¡Aprovechar sus puntos débiles\n"
	.string "funciona! ¡Piensa en los tipos!$"

KantoSilphCo_9F_Text_Obj1_Intro:
	.string "¡Soy uno de los 4 HERMANOS ROCKET!$"

KantoSilphCo_9F_Text_Obj1_Defeat:
	.string "¡Hermanos! ¡He perdido!$"

KantoSilphCo_9F_Text_Obj1_After:
	.string "¡Mis hermanos me vengarán!$"

KantoSilphCo_9F_Text_Obj3_Intro:
	.string "¡Tus POKéMON parecen adorarte!$"

KantoSilphCo_9F_Text_Obj3_Defeat:
	.string "¡Buaah!$"

KantoSilphCo_9F_Text_Obj3_After:
	.string "Si yo hubiera empezado como ENTRENADOR\n"
	.string "a tu edad…$"

KantoSilphCo_9F_Text_Sign18:
	.string "OFICINA CENTRAL DE SILPH S.A.\p"
	.string "P8$"

KantoSilphCo_9F_Text_Rest:
	.string "¡Tienes cara de cansancio! ¡Deberías\n"
	.string "echarte una siestecita!$"

KantoSilphCo_9F_Text_DontGiveUp:
	.string "¡No te rindas!$"

