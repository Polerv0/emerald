@ KantoSevenIsland_SevaultCanyon_Entrance: generado por tools/kanto/convert.py a partir de SevenIsland_SevaultCanyon_Entrance_Frlg. No editar a mano.
KantoSevenIsland_SevaultCanyon_Entrance_MapScripts::
	.byte 0

KantoSevenIsland_SevaultCanyon_Entrance_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_MIAH, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj0_Intro, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj0_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_Entrance_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_EVE, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj1_Intro, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj1_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_Entrance_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_JON, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj2_Intro, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj2_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_Entrance_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_NICOLAS, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj3_Intro, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj3_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_Entrance_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_MADELINE, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj4_Intro, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj4_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_Entrance_EventScript_Obj5::
	trainerbattle_single TRAINER_KANTO_MASON, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj5_Intro, KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj5_Defeat
	msgbox KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj5_After, MSGBOX_AUTOCLOSE
	end

KantoSevenIsland_SevaultCanyon_Entrance_EventScript_Sign1::
	msgbox KantoSevenIsland_SevaultCanyon_Entrance_Text_Sign1, MSGBOX_SIGN
	end



KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj0_Intro:
	.string "¡Voy a acabar contigo en un abrir y\n"
	.string "cerrar de ojos!$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj0_Defeat:
	.string "¡Ufff... demasiado para mí!$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj0_After:
	.string "¿Cómo? ¿Que las apariencias engañan?\p"
	.string "¡Eh, es parte de mi estrategia!$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj1_Intro:
	.string "ELE: Yo formo equipo con RUS para\n"
	.string "luchar.$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj1_Defeat:
	.string "ELE: Pues hemos perdido RUS y yo, je.$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj1_After:
	.string "ELE: Tengo que entrenarme más con RUS.$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj2_Intro:
	.string "RUS: Cuando estoy con ELE, creo que no\n"
	.string "voy a perder nunca.$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj2_Defeat:
	.string "RUS: Cuando estoy con ELE, no tengo\n"
	.string "sensación de derrota.$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj2_After:
	.string "RUS: Cuando estoy con ELE, me da igual\n"
	.string "ganar o perder.\p"
	.string "¡Es una sensación inexplicable!$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj3_Intro:
	.string "Esta isla tiene una extensión muy\n"
	.string "particular, no es fácil patrullar.$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj3_Defeat:
	.string "Vaya...$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj3_After:
	.string "Los ENTRENADORES de ciudad, como tú,\n"
	.string "deben de ser fuertes.$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj4_Intro:
	.string "¡La gente que se pasa con los POKéMON\n"
	.string "se las ve conmigo!$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj4_Defeat:
	.string "¡Tú te portas como debe ser!$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj4_After:
	.string "Si tratas a los POKéMON con amabilidad,\n"
	.string "reaccionarán bien.$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj5_Intro:
	.string "¡Hola, cara de bola! ¿Eres de mi club de\n"
	.string "fans?$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj5_Defeat:
	.string "O sea, que de fan nada...\p"
	.string "Pues ¿qué le vamos a hacer? ¿Y si te\n"
	.string "canto un poco?$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Obj5_After:
	.string "Oye el boom, boom...\p"
	.string "Oye el boom, boom, boom, de mis POKéMON,\n"
	.string "ven y dime tú, no me digas no...$"

KantoSevenIsland_SevaultCanyon_Entrance_Text_Sign1:
	.string "ENTRADA AL CAÑÓN SÉTANO\p"
	.string "Se ruega a los ENTRENADORES respetar\n"
	.string "la vegetación del CAÑÓN.$"

