@ KantoRoute21_North: generado por tools/kanto/convert.py a partir de Route21_North_Frlg. No editar a mano.
KantoRoute21_North_MapScripts::
	.byte 0

KantoRoute21_North_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_RONALD, KantoRoute21_North_Text_Obj0_Intro, KantoRoute21_North_Text_Obj0_Defeat
	msgbox KantoRoute21_North_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute21_North_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_SPENCER, KantoRoute21_North_Text_Obj2_Intro, KantoRoute21_North_Text_Obj2_Defeat
	msgbox KantoRoute21_North_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute21_North_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_LIL, KantoRoute21_North_Text_Obj3_Intro, KantoRoute21_North_Text_Obj3_Defeat
	msgbox KantoRoute21_North_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end



KantoRoute21_North_Text_Obj0_Intro:
	.string "¡Desde PUEBLO PALETA se pesca de\n"
	.string "maravilla!$"

KantoRoute21_North_Text_Obj0_Defeat:
	.string "¡Se me ha roto el sedal!$"

KantoRoute21_North_Text_Obj0_After:
	.string "Al sur está ISLA CANELA.$"

KantoRoute21_North_Text_Obj2_Intro:
	.string "¡Nado de PALETA a CANELA sin parar!$"

KantoRoute21_North_Text_Obj2_Defeat:
	.string "¡Necesito parar!$"

KantoRoute21_North_Text_Obj2_After:
	.string "Me quedan muchas brazadas.$"

KantoRoute21_North_Text_Obj3_Intro:
	.string "¡El agua está buenísima! ¡Y mis POKéMON,\n"
	.string "también!$"

KantoRoute21_North_Text_Obj3_Defeat:
	.string "¡Ay, qué fría!$"

KantoRoute21_North_Text_Obj3_After:
	.string "Los entrenadores de HOENN nadáis muy\n"
	.string "bien.$"

