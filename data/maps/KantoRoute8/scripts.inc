@ KantoRoute8: generado por tools/kanto/convert.py a partir de Route8_Frlg. No editar a mano.
KantoRoute8_MapScripts::
	.byte 0

KantoRoute8_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_JULIA, KantoRoute8_Text_Obj0_Intro, KantoRoute8_Text_Obj0_Defeat
	msgbox KantoRoute8_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRoute8_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_GLENN, KantoRoute8_Text_Obj2_Intro, KantoRoute8_Text_Obj2_Defeat
	msgbox KantoRoute8_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoRoute8_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_PAIGE, KantoRoute8_Text_Obj3_Intro, KantoRoute8_Text_Obj3_Defeat
	msgbox KantoRoute8_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoRoute8_EventScript_Obj6::
	trainerbattle_single TRAINER_KANTO_MEGAN, KantoRoute8_Text_Obj6_Intro, KantoRoute8_Text_Obj6_Defeat
	msgbox KantoRoute8_Text_Obj6_After, MSGBOX_AUTOCLOSE
	end

KantoRoute8_EventScript_Obj13::
	trainerbattle_single TRAINER_KANTO_RICARDO, KantoRoute8_Text_Obj13_Intro, KantoRoute8_Text_Obj13_Defeat
	msgbox KantoRoute8_Text_Obj13_After, MSGBOX_AUTOCLOSE
	end

KantoRoute8_EventScript_Obj14::
	trainerbattle_single TRAINER_KANTO_JAREN, KantoRoute8_Text_Obj14_Intro, KantoRoute8_Text_Obj14_Defeat
	msgbox KantoRoute8_Text_Obj14_After, MSGBOX_AUTOCLOSE
	end



KantoRoute8_Text_Obj0_Intro:
	.string "¡Me encantan los POKéMON monos y\n"
	.string "fuertes!$"

KantoRoute8_Text_Obj0_Defeat:
	.string "¡Mis monadas!$"

KantoRoute8_Text_Obj0_After:
	.string "PUEBLO LAVANDA está al este.$"

KantoRoute8_Text_Obj2_Intro:
	.string "Estudio los POKéMON de KANTO. ¡Y tú\n"
	.string "eres un buen ejemplar de entrenador!$"

KantoRoute8_Text_Obj2_Defeat:
	.string "¡Datos insuficientes!$"

KantoRoute8_Text_Obj2_After:
	.string "Tengo que reescribir mi tesis.$"

KantoRoute8_Text_Obj3_Intro:
	.string "¡Las tres amigas siempre combatimos\n"
	.string "juntas! ¡Tú contra mí primero!$"

KantoRoute8_Text_Obj3_Defeat:
	.string "¡Ay, me ha tocado a mí!$"

KantoRoute8_Text_Obj3_After:
	.string "Mis amigas son más fuertes, ya verás.$"

KantoRoute8_Text_Obj6_Intro:
	.string "¡Vengo de AZULONA a buscar POKéMON\n"
	.string "raros!$"

KantoRoute8_Text_Obj6_Defeat:
	.string "¡Me has ganado!$"

KantoRoute8_Text_Obj6_After:
	.string "Por aquí hay VULPIX y GROWLITHE.$"

KantoRoute8_Text_Obj13_Intro:
	.string "¡Eh, tú! ¡Esta ruta es de los MOTEROS!$"

KantoRoute8_Text_Obj13_Defeat:
	.string "¡Me he quedado sin gasolina!$"

KantoRoute8_Text_Obj13_After:
	.string "Bah, puedes pasar.$"

KantoRoute8_Text_Obj14_Intro:
	.string "¡Brum, brum! ¡Mis POKéMON son pura\n"
	.string "toxina!$"

KantoRoute8_Text_Obj14_Defeat:
	.string "¡Pinchazo!$"

KantoRoute8_Text_Obj14_After:
	.string "La próxima vez traigo la moto grande.$"

