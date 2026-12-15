@ KantoRocketHideout_B2F: generado por tools/kanto/convert.py a partir de RocketHideout_B2F_Frlg. No editar a mano.
KantoRocketHideout_B2F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoRocketHideout_B2F_OnTransition
	.byte 0

KantoRocketHideout_B2F_EventScript_Obj0::
	trainerbattle_single TRAINER_KANTO_HIDEOUT_GRUNT_6, KantoRocketHideout_B2F_Text_Obj0_Intro, KantoRocketHideout_B2F_Text_Obj0_Defeat
	msgbox KantoRocketHideout_B2F_Text_Obj0_After, MSGBOX_AUTOCLOSE
	end

KantoRocketHideout_B2F_EventScript_Obj1::
	finditem ITEM_FULL_RESTORE
	end

KantoRocketHideout_B2F_EventScript_Obj2::
	finditem ITEM_MOON_STONE
	end

KantoRocketHideout_B2F_EventScript_Obj3::
	finditem ITEM_PP_UP
	end

KantoRocketHideout_B2F_EventScript_Obj4::
	finditem ITEM_MAX_POTION
	end

KantoRocketHideout_B2F_OnTransition:
	setdynamicwarp MAP_KANTO_ROCKET_HIDEOUT_B2F, 28, 16
	end


KantoRocketHideout_B2F_Text_Obj0_Intro:
	.string "¡ATLAS dice que el TEAM ROCKET volverá\n"
	.string "a dominar KANTO!$"

KantoRocketHideout_B2F_Text_Obj0_Defeat:
	.string "¡Me rindo!$"

KantoRocketHideout_B2F_Text_Obj0_After:
	.string "La GUARIDA tiene 4 sótanos.\p"
	.string "¿Podrás llegar hasta ATLAS?$"

