@ KantoRoute22_NorthEntrance: generado por tools/kanto/convert.py a partir de Route22_NorthEntrance_Frlg. No editar a mano.
KantoRoute22_NorthEntrance_MapScripts::
	.byte 0

KantoRoute22_NorthEntrance_EventScript_Obj0::
	msgbox KantoRoute22_NorthEntrance_Text_Obj0, MSGBOX_NPC
	end

KantoRoute22_NorthEntrance_EventScript_BadgeCheck::
	lockall
	goto_if_unset FLAG_KANTO_BADGE01_GET, KantoRoute22_NorthEntrance_EventScript_BadgeCheckFail
	goto_if_unset FLAG_KANTO_BADGE02_GET, KantoRoute22_NorthEntrance_EventScript_BadgeCheckFail
	goto_if_unset FLAG_KANTO_BADGE03_GET, KantoRoute22_NorthEntrance_EventScript_BadgeCheckFail
	goto_if_unset FLAG_KANTO_BADGE04_GET, KantoRoute22_NorthEntrance_EventScript_BadgeCheckFail
	goto_if_unset FLAG_KANTO_BADGE05_GET, KantoRoute22_NorthEntrance_EventScript_BadgeCheckFail
	goto_if_unset FLAG_KANTO_BADGE06_GET, KantoRoute22_NorthEntrance_EventScript_BadgeCheckFail
	goto_if_unset FLAG_KANTO_BADGE07_GET, KantoRoute22_NorthEntrance_EventScript_BadgeCheckFail
	goto_if_unset FLAG_KANTO_BADGE08_GET, KantoRoute22_NorthEntrance_EventScript_BadgeCheckFail
	msgbox KantoRoute22_NorthEntrance_Text_Pass, MSGBOX_DEFAULT
	setvar VAR_TEMP_1, 1
	releaseall
	end

KantoRoute22_NorthEntrance_EventScript_BadgeCheckFail::
	msgbox KantoRoute22_NorthEntrance_Text_Fail, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, KantoCommon_Movement_StepDown
	waitmovement 0
	releaseall
	end


KantoRoute22_NorthEntrance_Text_Obj0:
	.string "Solo los entrenadores con las ocho\n"
	.string "MEDALLAS de KANTO pueden pasar a la\l"
	.string "LIGA POKéMON.$"

KantoRoute22_NorthEntrance_Text_Fail:
	.string "Alto. Para llegar a la LIGA POKéMON\n"
	.string "necesitas las ocho MEDALLAS de KANTO.\p"
	.string "Vuelve cuando las tengas.$"

KantoRoute22_NorthEntrance_Text_Pass:
	.string "¡Las ocho MEDALLAS de KANTO! Adelante,\n"
	.string "puedes pasar.$"

