@ KantoSilphCo_8F: generado por tools/kanto/convert.py a partir de SilphCo_8F_Frlg. No editar a mano.
KantoSilphCo_8F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSilphCo_8F_OnTransition
	.byte 0

KantoSilphCo_8F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_12, KantoSilphCo_8F_Text_Obj0_Intro, KantoSilphCo_8F_Text_Obj0_Defeat
	msgbox KantoSilphCo_8F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_8F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_13, KantoSilphCo_8F_Text_Obj1_Intro, KantoSilphCo_8F_Text_Obj1_Defeat
	msgbox KantoSilphCo_8F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_8F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_PARKER, KantoSilphCo_8F_Text_Obj2_Intro, KantoSilphCo_8F_Text_Obj2_Defeat
	msgbox KantoSilphCo_8F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_8F_EventScript_Obj3::
	msgbox KantoSilphCo_8F_Text_Obj3, MSGBOX_NPC
	end

KantoSilphCo_8F_EventScript_Obj4::
	finditem ITEM_IRON
	end

KantoSilphCo_8F_EventScript_Obj5::
	msgbox KantoSilphCo_8F_Text_Obj5, MSGBOX_NPC
	end

KantoSilphCo_8F_EventScript_Sign5::
	msgbox KantoSilphCo_8F_Text_Sign5, MSGBOX_SIGN
	end

KantoSilphCo_8F_OnTransition:
	setdynamicwarp MAP_KANTO_SILPH_CO_8F, 22, 3
	end


KantoSilphCo_8F_Text_Obj0_Intro:
	.string "¡No podrás ir más lejos!$"

KantoSilphCo_8F_Text_Obj0_Defeat:
	.string "¡No eres tan valiente!$"

KantoSilphCo_8F_Text_Obj0_After:
	.string "¡Si no retrocedes, pediré refuerzos!$"

KantoSilphCo_8F_Text_Obj1_Intro:
	.string "¡Soy uno de los 4 HERMANOS ROCKET!$"

KantoSilphCo_8F_Text_Obj1_Defeat:
	.string "¡Ahhhg! ¡Hermanos! ¡Tenéis que\n"
	.string "vengarme!$"

KantoSilphCo_8F_Text_Obj1_After:
	.string "¡Mis hermanos se encargarán de ti!$"

KantoSilphCo_8F_Text_Obj2_Intro:
	.string "¡Nos estás dando muchos problemas!$"

KantoSilphCo_8F_Text_Obj2_Defeat:
	.string "¿Qué? ¿He perdido?$"

KantoSilphCo_8F_Text_Obj2_After:
	.string "¿Qué opinas del laberinto del EDIFICIO\n"
	.string "SILPH?$"

KantoSilphCo_8F_Text_Obj3:
	.string "Me pregunto si SILPH estará acabada.$"

KantoSilphCo_8F_Text_Obj5:
	.string "Los ROCKET nos obligaban a trabajar\n"
	.string "para ellos.\p"
	.string "¡Ojalá alguien les dé su merecido!$"

KantoSilphCo_8F_Text_Sign5:
	.string "OFICINA CENTRAL DE SILPH S.A.\p"
	.string "P7$"

