@ KantoSilphCo_2F: generado por tools/kanto/convert.py a partir de SilphCo_2F_Frlg. No editar a mano.
KantoSilphCo_2F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSilphCo_2F_OnTransition
	.byte 0

KantoSilphCo_2F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_1, KantoSilphCo_2F_Text_Obj0_Intro, KantoSilphCo_2F_Text_Obj0_Defeat
	msgbox KantoSilphCo_2F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_2F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_JERRY, KantoSilphCo_2F_Text_Obj1_Intro, KantoSilphCo_2F_Text_Obj1_Defeat
	msgbox KantoSilphCo_2F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_2F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_2, KantoSilphCo_2F_Text_Obj2_Intro, KantoSilphCo_2F_Text_Obj2_Defeat
	msgbox KantoSilphCo_2F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_2F_EventScript_Obj3::
	trainerbattle_single TRAINER_KANTO_CONNOR, KantoSilphCo_2F_Text_Obj3_Intro, KantoSilphCo_2F_Text_Obj3_Defeat
	msgbox KantoSilphCo_2F_Text_Obj3_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_2F_EventScript_Obj4::
	msgbox KantoSilphCo_2F_Text_Obj4, MSGBOX_NPC
	end

KantoSilphCo_2F_EventScript_Sign9::
	msgbox KantoSilphCo_2F_Text_Sign9, MSGBOX_SIGN
	end

KantoSilphCo_2F_OnTransition:
	setdynamicwarp MAP_KANTO_SILPH_CO_2F, 22, 3
	end


KantoSilphCo_2F_Text_Obj0_Intro:
	.string "¡Oye, tú! ¿Qué haces aquí?$"

KantoSilphCo_2F_Text_Obj0_Defeat:
	.string "¡He metido la pata!$"

KantoSilphCo_2F_Text_Obj0_After:
	.string "¡SILPH S.A. va a trabajar para el TEAM\n"
	.string "ROCKET!$"

KantoSilphCo_2F_Text_Obj1_Intro:
	.string "¡Estás en zona prohibida! ¡Vuelve a\n"
	.string "casa!$"

KantoSilphCo_2F_Text_Obj1_Defeat:
	.string "¡Eres genial!$"

KantoSilphCo_2F_Text_Obj1_After:
	.string "¿Puedes resolver este laberinto?$"

KantoSilphCo_2F_Text_Obj2_Intro:
	.string "¡Aquí no pueden entrar los niños!$"

KantoSilphCo_2F_Text_Obj2_Defeat:
	.string "¡Muy fuerte!$"

KantoSilphCo_2F_Text_Obj2_After:
	.string "¡Las baldosas con forma de diamante\n"
	.string "son puntos de teletransporte!\p"
	.string "¡Son medios de transporte de alta\n"
	.string "tecnología!$"

KantoSilphCo_2F_Text_Obj3_Intro:
	.string "¡Socorro! ¡Soy un empleado de SILPH\n"
	.string "S.A.!$"

KantoSilphCo_2F_Text_Obj3_Defeat:
	.string "¿Cómo sabías que yo era un ROCKET?$"

KantoSilphCo_2F_Text_Obj3_After:
	.string "¡Trabajo para SILPH S.A. y para el TEAM\n"
	.string "ROCKET!$"

KantoSilphCo_2F_Text_Obj4:
	.string "Los ROCKET han abierto todas las\n"
	.string "puertas con LLAVE MAGNÉTICA.\p"
	.string "Al menos ahora se puede ir de un sitio a\n"
	.string "otro…$"

KantoSilphCo_2F_Text_Sign9:
	.string "OFICINA CENTRAL DE SILPH S.A.\p"
	.string "P1$"

