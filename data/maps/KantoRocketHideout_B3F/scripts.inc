@ KantoRocketHideout_B3F: generado por tools/kanto/convert.py a partir de RocketHideout_B3F_Frlg. No editar a mano.
KantoRocketHideout_B3F_MapScripts::
	.byte 0

KantoRocketHideout_B3F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_HIDEOUT_GRUNT_7, KantoRocketHideout_B3F_Text_Obj0_Intro, KantoRocketHideout_B3F_Text_Obj0_Defeat
	msgbox KantoRocketHideout_B3F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRocketHideout_B3F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_HIDEOUT_GRUNT_8, KantoRocketHideout_B3F_Text_Obj1_Intro, KantoRocketHideout_B3F_Text_Obj1_Defeat
	msgbox KantoRocketHideout_B3F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoRocketHideout_B3F_EventScript_Obj2::
	finditem ITEM_RARE_CANDY
	end

KantoRocketHideout_B3F_EventScript_Obj3::
	finditem ITEM_TM_TAUNT
	end

KantoRocketHideout_B3F_EventScript_Obj4::
	finditem ITEM_BLACK_GLASSES
	end



KantoRocketHideout_B3F_Text_Obj0_Intro:
	.string "¡Nos dijeron desde arriba que venías!$"

KantoRocketHideout_B3F_Text_Obj0_Defeat:
	.string "¿Qué? ¿He perdido? ¡NO!$"

KantoRocketHideout_B3F_Text_Obj0_After:
	.string "¡Venga, adelante! ATLAS está en el\n"
	.string "último sótano.$"

KantoRocketHideout_B3F_Text_Obj1_Intro:
	.string "¡Deja de meterte en los asuntos del\n"
	.string "TEAM ROCKET!$"

KantoRocketHideout_B3F_Text_Obj1_Defeat:
	.string "¡Uff! ¡Me ha machacado!$"

KantoRocketHideout_B3F_Text_Obj1_After:
	.string "Robamos algo muy valioso del\n"
	.string "laboratorio de PUEBLO PALETA.\p"
	.string "ATLAS lo guarda en su despacho.$"

