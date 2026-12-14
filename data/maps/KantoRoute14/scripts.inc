@ KantoRoute14: generado por tools/kanto/convert.py a partir de Route14_Frlg. No editar a mano.
KantoRoute14_MapScripts::
	.byte 0

KantoRoute14_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_GERALD, KantoRoute14_Text_Obj0_Intro, KantoRoute14_Text_Obj0_Defeat
	msgbox KantoRoute14_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute14_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_BECK, KantoRoute14_Text_Obj2_Intro, KantoRoute14_Text_Obj2_Defeat
	msgbox KantoRoute14_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute14_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_ISAAC, KantoRoute14_Text_Obj4_Intro, KantoRoute14_Text_Obj4_Defeat
	msgbox KantoRoute14_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoRoute14_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_MITCH, KantoRoute14_Text_Obj6_Intro, KantoRoute14_Text_Obj6_Defeat
	msgbox KantoRoute14_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRoute14_EventScript_Obj9::
	trainerbattle_single TRAINER_KANTO_BENNY, KantoRoute14_Text_Obj9_Intro, KantoRoute14_Text_Obj9_Defeat
	msgbox KantoRoute14_Text_Obj9_After, MSGBOX_AUTOCLOSE
	end

KantoRoute14_EventScript_Sign0::
	msgbox KantoRoute14_Text_Sign0, MSGBOX_SIGN
	end



KantoRoute14_Text_Obj0_Intro:
	.string "¡Brum! ¡Fuera de mi carretera!$"

KantoRoute14_Text_Obj0_Defeat:
	.string "¡He derrapado!$"

KantoRoute14_Text_Obj0_After:
	.string "Vale, vale, la carretera es de todos.$"

KantoRoute14_Text_Obj2_Intro:
	.string "¡Toco en una banda de rock! ¡Escucha\n"
	.string "esto!$"

KantoRoute14_Text_Obj2_Defeat:
	.string "¡Abucheos!$"

KantoRoute14_Text_Obj2_After:
	.string "Mis fans me van a abandonar.$"

KantoRoute14_Text_Obj4_Intro:
	.string "¡Mis POKéMON huelen a gasolina!$"

KantoRoute14_Text_Obj4_Defeat:
	.string "¡Me he quedado tirado!$"

KantoRoute14_Text_Obj4_After:
	.string "CIUDAD FUCSIA está al oeste por la RUTA\n"
	.string "15.$"

KantoRoute14_Text_Obj6_Intro:
	.string "¡Un solo más y me retiro! ¡Combate!$"

KantoRoute14_Text_Obj6_Defeat:
	.string "¡Retirado!$"

KantoRoute14_Text_Obj6_After:
	.string "Era broma, sigo tocando.$"

KantoRoute14_Text_Obj9_Intro:
	.string "¡Llevo toda la vida en la carretera!$"

KantoRoute14_Text_Obj9_Defeat:
	.string "¡Parada obligatoria!$"

KantoRoute14_Text_Obj9_After:
	.string "Ten cuidado con KOGA, es un ninja de\n"
	.string "verdad.$"

KantoRoute14_Text_Sign0:
	.string "RUTA 14\p"
	.string "Al oeste, CIUDAD FUCSIA.$"

