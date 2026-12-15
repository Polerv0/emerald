@ KantoSilphCo_4F: generado por tools/kanto/convert.py a partir de SilphCo_4F_Frlg. No editar a mano.
KantoSilphCo_4F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSilphCo_4F_OnTransition
	.byte 0

KantoSilphCo_4F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_4, KantoSilphCo_4F_Text_Obj0_Intro, KantoSilphCo_4F_Text_Obj0_Defeat
	msgbox KantoSilphCo_4F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_4F_EventScript_Obj1::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_5, KantoSilphCo_4F_Text_Obj1_Intro, KantoSilphCo_4F_Text_Obj1_Defeat
	msgbox KantoSilphCo_4F_Text_Obj1_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_4F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_RODNEY, KantoSilphCo_4F_Text_Obj2_Intro, KantoSilphCo_4F_Text_Obj2_Defeat
	msgbox KantoSilphCo_4F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_4F_EventScript_Obj3::
	msgbox KantoSilphCo_4F_Text_Obj3, MSGBOX_NPC
	end

KantoSilphCo_4F_EventScript_Obj4::
	finditem ITEM_MAX_REVIVE
	end

KantoSilphCo_4F_EventScript_Obj5::
	finditem ITEM_ESCAPE_ROPE
	end

KantoSilphCo_4F_EventScript_Obj6::
	finditem ITEM_FULL_HEAL
	end

KantoSilphCo_4F_EventScript_Obj7::
	finditem ITEM_TM_FLAMETHROWER
	end

KantoSilphCo_4F_EventScript_Sign9::
	msgbox KantoSilphCo_4F_Text_Sign9, MSGBOX_SIGN
	end

KantoSilphCo_4F_OnTransition:
	setdynamicwarp MAP_KANTO_SILPH_CO_4F, 22, 3
	end


KantoSilphCo_4F_Text_Obj0_Intro:
	.string "¡Nos invaden!$"

KantoSilphCo_4F_Text_Obj0_Defeat:
	.string "¿Quién eres tú?$"

KantoSilphCo_4F_Text_Obj0_After:
	.string "¡Será mejor que se lo diga a ATENEA!$"

KantoSilphCo_4F_Text_Obj1_Intro:
	.string "¡El TEAM ROCKET se ha apoderado de\n"
	.string "SILPH S.A.!$"

KantoSilphCo_4F_Text_Obj1_Defeat:
	.string "¡Arrgh!$"

KantoSilphCo_4F_Text_Obj1_After:
	.string "¡Ja, ja, ja! ¡ATENEA quería este\n"
	.string "edificio!$"

KantoSilphCo_4F_Text_Obj2_Intro:
	.string "¡Mi POKéMON es mi fiel defensor!$"

KantoSilphCo_4F_Text_Obj2_Defeat:
	.string "¡Has debilitado a mi POKéMON!$"

KantoSilphCo_4F_Text_Obj2_After:
	.string "Las puertas están abiertas, pero el\n"
	.string "edificio sigue siendo un laberinto.$"

KantoSilphCo_4F_Text_Obj3:
	.string "¡Sssh! ¿Acaso no ves que me estoy\n"
	.string "escondiendo?$"

KantoSilphCo_4F_Text_Sign9:
	.string "OFICINA CENTRAL DE SILPH S.A.\p"
	.string "P3$"

