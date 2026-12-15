@ KantoSilphCo_10F: generado por tools/kanto/convert.py a partir de SilphCo_10F_Frlg. No editar a mano.
KantoSilphCo_10F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoSilphCo_10F_OnTransition
	.byte 0

KantoSilphCo_10F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_TRAVIS, KantoSilphCo_10F_Text_Obj0_Intro, KantoSilphCo_10F_Text_Obj0_Defeat
	msgbox KantoSilphCo_10F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_10F_EventScript_Obj1::
	msgbox KantoSilphCo_10F_Text_Obj1, MSGBOX_NPC
	end

KantoSilphCo_10F_EventScript_Obj2::
	trainerbattle_single TRAINER_KANTO_SILPH_GRUNT_16, KantoSilphCo_10F_Text_Obj2_Intro, KantoSilphCo_10F_Text_Obj2_Defeat
	msgbox KantoSilphCo_10F_Text_Obj2_After, MSGBOX_AUTOCLOSE
	end

KantoSilphCo_10F_EventScript_Obj3::
	finditem ITEM_CARBOS
	end

KantoSilphCo_10F_EventScript_Obj4::
	finditem ITEM_ULTRA_BALL
	end

KantoSilphCo_10F_EventScript_Obj5::
	finditem ITEM_RARE_CANDY
	end

KantoSilphCo_10F_EventScript_Sign5::
	msgbox KantoSilphCo_10F_Text_Sign5, MSGBOX_SIGN
	end

KantoSilphCo_10F_OnTransition:
	setdynamicwarp MAP_KANTO_SILPH_CO_10F, 13, 3
	end


KantoSilphCo_10F_Text_Obj0_Intro:
	.string "¡Ya está bien de tonterías!$"

KantoSilphCo_10F_Text_Obj0_Defeat:
	.string "¡Se acabó lo que se daba!$"

KantoSilphCo_10F_Text_Obj0_After:
	.string "¿Te alegra haberme ganado? ¡Pues vete\n"
	.string "a casa!$"

KantoSilphCo_10F_Text_Obj1:
	.string "¡Buaaaa! ¡Tengo miedo!$"

KantoSilphCo_10F_Text_Obj2_Intro:
	.string "¡Hola, éste es el P9! ¡Me alegra que\n"
	.string "hayas venido!$"

KantoSilphCo_10F_Text_Obj2_Defeat:
	.string "¡Estoy aturdido!$"

KantoSilphCo_10F_Text_Obj2_After:
	.string "¡Bien hecho, pero la sala del consejo\n"
	.string "está un piso más arriba!$"

KantoSilphCo_10F_Text_Sign5:
	.string "OFICINA CENTRAL DE SILPH S.A.\p"
	.string "P9$"

