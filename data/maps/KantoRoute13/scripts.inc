@ KantoRoute13: generado por tools/kanto/convert.py a partir de Route13_Frlg. No editar a mano.
KantoRoute13_MapScripts::
	.byte 0

KantoRoute13_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_SEBASTIAN, KantoRoute13_Text_Obj1_Intro, KantoRoute13_Text_Obj1_Defeat
	msgbox KantoRoute13_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRoute13_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_SHEILA, KantoRoute13_Text_Obj3_Intro, KantoRoute13_Text_Obj3_Defeat
	msgbox KantoRoute13_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoRoute13_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_VALERIE, KantoRoute13_Text_Obj5_Intro, KantoRoute13_Text_Obj5_Defeat
	msgbox KantoRoute13_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoRoute13_EventScript_Obj7::
	trainerbattle_single TRAINER_KANTO_ROBERT, KantoRoute13_Text_Obj7_Intro, KantoRoute13_Text_Obj7_Defeat
	msgbox KantoRoute13_Text_Obj7_After, MSGBOX_AUTOCLOSE
	end

KantoRoute13_EventScript_Obj9::
	trainerbattle_single TRAINER_KANTO_JARED, KantoRoute13_Text_Obj9_Intro, KantoRoute13_Text_Obj9_Defeat
	msgbox KantoRoute13_Text_Obj9_After, MSGBOX_AUTOCLOSE
	end

KantoRoute13_EventScript_Sign0::
	msgbox KantoRoute13_Text_Sign0, MSGBOX_SIGN
	end

KantoRoute13_EventScript_Sign1::
	msgbox KantoRoute13_Text_Sign1, MSGBOX_SIGN
	end

KantoRoute13_EventScript_Sign2::
	msgbox KantoRoute13_Text_Sign2, MSGBOX_SIGN
	end



KantoRoute13_Text_Obj1_Intro:
	.string "¡Mi guitarra y mis POKéMON hacen mucho\n"
	.string "ruido!$"

KantoRoute13_Text_Obj1_Defeat:
	.string "¡Se me ha roto una cuerda!$"

KantoRoute13_Text_Obj1_After:
	.string "Voy a componer una canción sobre ti.$"

KantoRoute13_Text_Obj3_Intro:
	.string "¡Mis POKéMON son tan bonitos como yo!$"

KantoRoute13_Text_Obj3_Defeat:
	.string "¡Qué feo perder!$"

KantoRoute13_Text_Obj3_After:
	.string "El laberinto de vallas confunde a todo\n"
	.string "el mundo.$"

KantoRoute13_Text_Obj5_Intro:
	.string "¡Estas vallas son un laberinto!\n"
	.string "¡Combate para despejarme!$"

KantoRoute13_Text_Obj5_Defeat:
	.string "¡Más perdida que antes!$"

KantoRoute13_Text_Obj5_After:
	.string "Creo que la salida está al oeste.$"

KantoRoute13_Text_Obj7_Intro:
	.string "¡Rock and roll, CAMPEÓN!$"

KantoRoute13_Text_Obj7_Defeat:
	.string "¡Fin del concierto!$"

KantoRoute13_Text_Obj7_After:
	.string "Hasta la próxima gira.$"

KantoRoute13_Text_Obj9_Intro:
	.string "¡Los MOTEROS mandamos en esta costa!$"

KantoRoute13_Text_Obj9_Defeat:
	.string "¡Me has adelantado!$"

KantoRoute13_Text_Obj9_After:
	.string "Hay más MOTEROS en la RUTA 14.$"

KantoRoute13_Text_Sign0:
	.string "RUTA 13\p"
	.string "Al norte, RUTA 12.$"

KantoRoute13_Text_Sign1:
	.string "TRUCOS DEL ENTRENADOR\p"
	.string "Mira bien el suelo: a veces hay objetos\n"
	.string "escondidos.$"

KantoRoute13_Text_Sign2:
	.string "TRUCOS DEL ENTRENADOR\p"
	.string "En un combate, cambiar de POKéMON a\n"
	.string "tiempo es media victoria.$"

