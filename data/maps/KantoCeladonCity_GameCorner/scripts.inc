@ KantoCeladonCity_GameCorner: generado por tools/kanto/convert.py a partir de CeladonCity_GameCorner_Frlg. No editar a mano.
KantoCeladonCity_GameCorner_MapScripts::
	.byte 0

KantoCeladonCity_GameCorner_EventScript_Obj0::
	msgbox KantoCeladonCity_GameCorner_Text_Obj0, MSGBOX_NPC
	end

KantoCeladonCity_GameCorner_EventScript_Obj2::
	msgbox KantoCeladonCity_GameCorner_Text_Obj2, MSGBOX_NPC
	end

KantoCeladonCity_GameCorner_EventScript_Obj7::
	msgbox KantoCeladonCity_GameCorner_Text_Obj7, MSGBOX_NPC
	end

KantoCeladonCity_GameCorner_EventScript_Obj10::
	trainerbattle_single TRAINER_KANTO_GAMECORNER_GRUNT, KantoCeladonCity_GameCorner_Text_Obj10_Intro, KantoCeladonCity_GameCorner_Text_Obj10_Defeat
	msgbox KantoCeladonCity_GameCorner_Text_Obj10_After, MSGBOX_AUTOCLOSE
	end

KantoCeladonCity_GameCorner_EventScript_Sign34::
	msgbox KantoCeladonCity_GameCorner_Text_Sign34, MSGBOX_SIGN
	end



KantoCeladonCity_GameCorner_Text_Obj0:
	.string "El CASINO está cerrado. Yo solo vengo a\n"
	.string "limpiar.\p"
	.string "Pero últimamente oigo ruidos detrás de\n"
	.string "ese cartel del fondo…$"

KantoCeladonCity_GameCorner_Text_Obj2:
	.string "Escucha y calla.\p"
	.string "Dicen que el TEAM ROCKET ha vuelto a\n"
	.string "esconderse aquí.$"

KantoCeladonCity_GameCorner_Text_Obj7:
	.string "¡Los juegos dan miedo! ¡Es tan fácil\n"
	.string "enviciarse!\p"
	.string "Menos mal que cerraron el CASINO.$"

KantoCeladonCity_GameCorner_Text_Obj10_Intro:
	.string "¡Yo protejo este cartel! ¡Lárgate de\n"
	.string "aquí!$"

KantoCeladonCity_GameCorner_Text_Obj10_Defeat:
	.string "¡Auuu!$"

KantoCeladonCity_GameCorner_Text_Obj10_After:
	.string "¡Nuestra GUARIDA ha sido descubierta!\p"
	.string "¡Voy a decírselo a ATLAS!$"

KantoCeladonCity_GameCorner_Text_Sign34:
	.string "¡Oye!\p"
	.string "Detrás del cartel hay un botón. Ya está\n"
	.string "pulsado y la escalera, abierta.$"

