@ KantoSilphCo_5F: generado por tools/kanto/convert.py a partir de SilphCo_5F_Frlg. No editar a mano.
KantoSilphCo_5F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSilphCo_5F_OnTransition
	.byte 0

KantoSilphCo_5F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_6, KantoSilphCo_5F_Text_Obj0_Intro, KantoSilphCo_5F_Text_Obj0_Defeat
	msgbox KantoSilphCo_5F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_5F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_DALTON, KantoSilphCo_5F_Text_Obj1_Intro, KantoSilphCo_5F_Text_Obj1_Defeat
	msgbox KantoSilphCo_5F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_5F_EventScript_Obj2::
	msgbox KantoSilphCo_5F_Text_Obj2, MSGBOX_NPC
	end

KantoSilphCo_5F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_BEAU, KantoSilphCo_5F_Text_Obj3_Intro, KantoSilphCo_5F_Text_Obj3_Defeat
	msgbox KantoSilphCo_5F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_5F_EventScript_Obj4::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_7, KantoSilphCo_5F_Text_Obj4_Intro, KantoSilphCo_5F_Text_Obj4_Defeat
	msgbox KantoSilphCo_5F_Text_Obj4_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_5F_EventScript_Obj5::
	finditem ITEM_PROTEIN
	end

KantoSilphCo_5F_EventScript_Obj6::
	finditem ITEM_TM_FOCUS_PUNCH
	end

KantoSilphCo_5F_EventScript_Obj8::
	msgbox KantoSilphCo_5F_Text_Obj8, MSGBOX_NPC
	end

KantoSilphCo_5F_EventScript_Sign13::
	msgbox KantoSilphCo_5F_Text_Sign13, MSGBOX_SIGN
	end

KantoSilphCo_5F_EventScript_Sign14::
	msgbox KantoSilphCo_5F_Text_Sign14, MSGBOX_SIGN
	end

KantoSilphCo_5F_EventScript_Sign15::
	msgbox KantoSilphCo_5F_Text_Sign15, MSGBOX_SIGN
	end

KantoSilphCo_5F_EventScript_Sign17::
	msgbox KantoSilphCo_5F_Text_Sign17, MSGBOX_SIGN
	end

KantoSilphCo_5F_OnTransition:
	setdynamicwarp MAP_KANTO_SILPH_CO_5F, 22, 3
	end


KantoSilphCo_5F_Text_Obj0_Intro:
	.string "¡Respeta un poco al TEAM ROCKET!$"

KantoSilphCo_5F_Text_Obj0_Defeat:
	.string "(Tos)… (Tos)…$"

KantoSilphCo_5F_Text_Obj0_After:
	.string "Eso me recuerda que…\p"
	.string "¡KOFFING evoluciona y se transforma en\n"
	.string "WEEZING!$"

KantoSilphCo_5F_Text_Obj1_Intro:
	.string "¿Qué?\p"
	.string "¡Aquí no debería haber niños!$"

KantoSilphCo_5F_Text_Obj1_Defeat:
	.string "¿Cómo me pasa esto a mí?$"

KantoSilphCo_5F_Text_Obj1_After:
	.string "¡Sólo has llegado al P4! ¡ATENEA aún\n"
	.string "está muy lejos!$"

KantoSilphCo_5F_Text_Obj2:
	.string "El TEAM ROCKET está buscando a un\n"
	.string "intruso.\p"
	.string "Te buscan a ti, ¿no?$"

KantoSilphCo_5F_Text_Obj3_Intro:
	.string "¡En este piso estudiamos la tecnología\n"
	.string "de las POKé BALL!$"

KantoSilphCo_5F_Text_Obj3_Defeat:
	.string "¡Uff! ¡Vaya!$"

KantoSilphCo_5F_Text_Obj3_After:
	.string "¡Los ROCKET quieren fabricar MASTER\n"
	.string "BALLS en serie!$"

KantoSilphCo_5F_Text_Obj4_Intro:
	.string "Dicen que se ha colado alguien…$"

KantoSilphCo_5F_Text_Obj4_Defeat:
	.string "¡Boooom!$"

KantoSilphCo_5F_Text_Obj4_After:
	.string "¡No es que sea muy inteligente provocar\n"
	.string "al TEAM ROCKET!$"

KantoSilphCo_5F_Text_Obj8:
	.string "Los ROCKET quieren nuestros planos de\n"
	.string "la MASTER BALL.\p"
	.string "¡Por suerte, solo el PRESIDENTE sabe\n"
	.string "dónde están!$"

KantoSilphCo_5F_Text_Sign13:
	.string "¡Un INFORME sobre los POKéMON!\p"
	.string "Se ha confirmado que algunos POKéMON\n"
	.string "evolucionan cuando se realiza un\l"
	.string "intercambio.$"

KantoSilphCo_5F_Text_Sign14:
	.string "¡Un INFORME sobre los POKéMON!\p"
	.string "¡Confirmadas más de 900 técnicas\n"
	.string "POKéMON!$"

KantoSilphCo_5F_Text_Sign15:
	.string "¡Un INFORME sobre los POKéMON!\p"
	.string "PORYGON, el primer POKéMON virtual, se\n"
	.string "creó en SILPH S.A.$"

KantoSilphCo_5F_Text_Sign17:
	.string "OFICINA CENTRAL DE SILPH S.A.\p"
	.string "P4$"

