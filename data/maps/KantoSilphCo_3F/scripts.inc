@ KantoSilphCo_3F: generado por tools/kanto/convert.py a partir de SilphCo_3F_Frlg. No editar a mano.
KantoSilphCo_3F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSilphCo_3F_OnTransition
	.byte 0

KantoSilphCo_3F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_3, KantoSilphCo_3F_Text_Obj0_Intro, KantoSilphCo_3F_Text_Obj0_Defeat
	msgbox KantoSilphCo_3F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_3F_EventScript_Obj1::
	msgbox KantoSilphCo_3F_Text_Obj1, MSGBOX_NPC
	end

KantoSilphCo_3F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_JOSE, KantoSilphCo_3F_Text_Obj2_Intro, KantoSilphCo_3F_Text_Obj2_Defeat
	msgbox KantoSilphCo_3F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_3F_EventScript_Obj3::
	finditem ITEM_HYPER_POTION
	end

KantoSilphCo_3F_EventScript_Sign9::
	msgbox KantoSilphCo_3F_Text_Sign9, MSGBOX_SIGN
	end

KantoSilphCo_3F_OnTransition:
	setdynamicwarp MAP_KANTO_SILPH_CO_3F, 22, 3
	end


KantoSilphCo_3F_Text_Obj0_Intro:
	.string "¡Eh, no nos molestes más!$"

KantoSilphCo_3F_Text_Obj0_Defeat:
	.string "¡Me rindo!$"

KantoSilphCo_3F_Text_Obj0_After:
	.string "¿Una pista? Las baldosas te llevan a\n"
	.string "otras plantas.$"

KantoSilphCo_3F_Text_Obj1:
	.string "Trabajo para SILPH S.A. ¿Qué debería\n"
	.string "hacer?$"

KantoSilphCo_3F_Text_Obj2_Intro:
	.string "¡¡¡Apoyo más al TEAM ROCKET que a SILPH\n"
	.string "S.A.!!!$"

KantoSilphCo_3F_Text_Obj2_Defeat:
	.string "¡Me has derrotado!$"

KantoSilphCo_3F_Text_Obj2_After:
	.string "Mmmm…\p"
	.string "¡El TEAM ROCKET me dijo que si les\n"
	.string "ayudaba, me dejarían estudiar a los\l"
	.string "POKéMON!$"

KantoSilphCo_3F_Text_Sign9:
	.string "OFICINA CENTRAL DE SILPH S.A.\p"
	.string "P2$"

